import subprocess

def play_with_subtitles(video_path, subtitle_path):
    """
    Launches mpv to play the video with the specified subtitle file.
    
    Args:
        video_path (str): Path to the video file.
        subtitle_path (str): Path to the edited .srt file.
    """
    try:
        # Construct the command for mpv
        subprocess.run([
            "mpv",
            video_path,
            f"--sub-file={subtitle_path}"  # Force load the edited subtitle file
        ])
    except FileNotFoundError:
        print("Error: mpv is not installed or not found in PATH.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Test paths
    video_file = "/data/shake-it-off/Downloads/0d7ad621b64c465d87f87d1afa86639d.mkv"
    subtitle_file = "/data/shake-it-off/Downloads/edited_subtitle.srt"

    play_with_subtitles(video_file, subtitle_file)
