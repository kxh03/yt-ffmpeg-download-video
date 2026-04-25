# YouTube Video Downloader

A Flask web application that allows you to search for YouTube videos and download them as MP3 files.

## Features

- 🔍 Search YouTube videos using the YouTube Data API
- ⬇️ Download video audio as MP3 files
- 📊 Real-time download progress tracking
- 🎵 Automatic conversion to MP3 format using FFmpeg

## Prerequisites

Before running this project, ensure you have the following installed on your system:

- **Python 3.7 or higher**
- **FFmpeg** - Required for audio conversion
- **pip** - Python package manager

### Install FFmpeg

#### Windows
1. Download FFmpeg from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract the downloaded archive
3. Add the `bin` folder to your system PATH, or place it in a known location (you can specify the path in the code)

Alternatively, use a package manager:
```bash
# Using Chocolatey
choco install ffmpeg

# Using Windows Package Manager
winget install ffmpeg
```

#### macOS
```bash
# Using Homebrew
brew install ffmpeg
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

## Setup Instructions

### 1. Clone or Download the Project
```bash
cd path/to/car_bt
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Set Up Environment Variables

Create a `.env` file in the project root directory:

```bash
YOUTUBE_API_KEY=your_youtube_api_key_here
```

#### How to Get a YouTube API Key:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable the **YouTube Data API v3**
4. Create an **API key** credential
5. Copy the API key and paste it in your `.env` file

### 6. Update FFmpeg Path (if needed)

If FFmpeg is not in your system PATH, update the path in `app.py`:

```python
'ffmpeg-location': 'C:/path/to/ffmpeg/bin/ffmpeg.exe',  # Windows
# or
'ffmpeg-location': '/usr/bin/ffmpeg',  # macOS/Linux
```

## Running the Application

1. Activate the virtual environment (if not already activated)
2. Run the Flask app:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

4. Search for YouTube videos and download them as MP3 files

## Project Structure

```
car_bt/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create this file)
├── README.md             # This file
├── downloads/            # Folder where MP3 files are saved
├── templates/
│   └── index.html        # Web interface
└── static/
    └── style.css         # Styling
```

## Dependencies

- **Flask** - Web framework
- **yt-dlp** - YouTube video downloader
- **requests** - HTTP library for API calls
- **python-dotenv** - Load environment variables from .env file

See `requirements.txt` for the complete list with versions.

## Usage

### Searching and Downloading

1. Enter a search query in the search box
2. Browse through the search results
3. Click the download button on a video
4. Monitor the download progress in real-time
5. Once complete, your MP3 file will be ready to download

### File Management

Downloaded MP3 files are stored in the `downloads/` folder. You can:
- Download them directly from the browser
- Manually manage files in the `downloads/` folder
- Delete old files to free up space

## Troubleshooting

### "FFmpeg not found" Error
- Ensure FFmpeg is installed on your system
- Verify the FFmpeg path is correct in `app.py`
- Add FFmpeg to your system PATH

### "API key not found" Error
- Ensure the `.env` file exists in the project root
- Verify `YOUTUBE_API_KEY` is correctly set in the `.env` file
- Restart the Flask application after updating the `.env` file

### Download Fails
- Check your internet connection
- Verify the YouTube API key is valid and hasn't exceeded quota
- Ensure the `downloads/` folder has write permissions

### FFmpeg Conversion Issues
- Ensure FFmpeg is properly installed
- Check that FFmpeg supports MP3 codec
- Try updating FFmpeg to the latest version

## Security Notes

⚠️ **Important:**
- Never commit the `.env` file to version control
- Keep your YouTube API key private
- Use the provided `.gitignore` to exclude sensitive files

## License

This project is provided as-is for personal use.

## Support

For issues or questions, refer to:
- [Flask Documentation](https://flask.palletsprojects.com/)
- [yt-dlp GitHub](https://github.com/yt-dlp/yt-dlp)
- [YouTube Data API Documentation](https://developers.google.com/youtube/v3)
