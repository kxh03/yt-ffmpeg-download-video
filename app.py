from flask import Flask, render_template, request, Response, send_from_directory
from yt_dlp import YoutubeDL
import requests
import os
import uuid
import re
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')

if not YOUTUBE_API_KEY:
    raise ValueError("YOUTUBE_API_KEY not found in environment variables. Please check your .env file.")

TMP_FOLDER = os.path.join(os.path.dirname(__file__), 'downloads')
os.makedirs(TMP_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    if request.method == "POST":
        query = request.form.get("query")
        url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={query}&type=video&key={YOUTUBE_API_KEY}&maxResults=10"
        resp = requests.get(url)
        data = resp.json()

        for item in data.get("items", []):
            results.append({
                "title": item["snippet"]["title"],
                "video_id": item["id"]["videoId"],
                "thumbnail": item["snippet"]["thumbnails"]["high"]["url"]
            })

    return render_template("index.html", results=results)

def sanitize_filename(name):
    # Remove or replace chars not allowed in filenames
    return re.sub(r'[\\/*?:"<>|]', "", name)

@app.route("/download_stream/<video_id>")
def download_stream(video_id):
    def generate():
        url = f"https://www.youtube.com/watch?v={video_id}"
        filename = f"{uuid.uuid4()}"
        output_path = os.path.join(TMP_FOLDER, filename)

        class HookWrapper:
            def __init__(self):
                self.buffer = []
            def hook(self, d):
                if d['status'] == 'downloading':
                    percent = d.get('_percent_str', '').strip()
                    self.buffer.append(f"data: 🔽 Downloading... {percent}\n\n")
                elif d['status'] == 'finished':
                    self.buffer.append("data: 📦 Download finished. Converting to MP3...\n\n")
            def flush(self):
                while self.buffer:
                    yield self.buffer.pop(0)

        wrapper = HookWrapper()

        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_path,
            'quiet': True,
            'ffmpeg-location': 'C:/ffmpeg/bin/ffmpeg.exe',
            'progress_hooks': [wrapper.hook],
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
            yield from wrapper.flush()
            # IMPORTANT: Only send the filename here, NOT the folder path
            yield f"data: DONE|{filename}\n\n"

    return Response(generate(), mimetype='text/event-stream')

@app.route("/downloads/<filename>")
def serve_file(filename):
    return send_from_directory(TMP_FOLDER, filename+".mp3", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
