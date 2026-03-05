import subprocess

def extract_subtitle_simple(input_file, output_file="subtitle.srt"):
    """
    Extracts the first subtitle stream from a video file using ffmpeg.
    
    Args:
        input_file (str): Path to the video file.
        output_file (str): Path where the extracted .srt file will be saved.
    """
    cmd = [
        "ffmpeg",
        "-i", input_file,
        "-map", "0:s:0",  # Selects the first subtitle stream from the first input file
        output_file
    ]

    # Run the command and wait for it to complete
    subprocess.run(cmd)

if __name__ == "__main__":
    # Test extraction with a hardcoded path (update this for local testing)
    extract_subtitle_simple("/home/shake-it-off/Downloads/0d7ad621b64c465d87f87d1afa86639d.mkv")
