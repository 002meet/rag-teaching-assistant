# Download .webm from Youtube playlist...

import yt_dlp

download_path = r"C:\Users\patel\Data Science Course\RAG-BASED-AI\Videos"
playlist_url = "https://www.youtube.com/watch?v=tVzUXW6siu0&list=PLu0W_9lII9agq5TrH9XLIKQvv0iaF2X3w&index=1"

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': f'{download_path}/%(title)s.%(ext)s',
    'extractaudio': True,
    'audioformat': 'mp3',
    'noplaylist': False,  # change to True if you only want one video
    'quiet': False
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([playlist_url])

print("✅ All audios downloaded as MP3!")
