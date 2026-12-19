import os
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from credentials.youtube_auth import authenticate_youtube

def upload_video(video_path, title, description, tags):
    credentials = authenticate_youtube()
    youtube = build("youtube", "v3", credentials=credentials)

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "tags": tags,
                "categoryId": "20"
            },
            "status": {
                "privacyStatus": "private",
                "selfDeclaredMadeForKids": False
            }
        },
        media_body=MediaFileUpload(
            video_path,
            mimetype="video/mp4",
            resumable=True
        )
    )

    response = request.execute()
    print("UPLOAD SUCCESSFUL!")
    print("VIDEO ID:", response["id"])
    print("VIDEO URL: https://www.youtube.com/watch?v=" + response["id"])

if __name__ == "__main__":
    upload_video(
        "output/gta6_long_video.mp4",
        "GTA 6: Vice City Then vs Now",
        "Explore the world of GTA 6 and Vice City.",
        ["GTA 6", "GTA VI", "Vice City", "Gaming"]
    )
