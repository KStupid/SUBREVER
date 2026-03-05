import sys
sys.path.insert(0, '/home/karan/Desktop/dualipa/unipro')

from process import file_to_edit_file, creating_the_subtitle_file, playing
from common_f import file_ops

def print_usage():
    """Prints instructions on how to use the script from the command line."""
    print("""
Usage:
    python main.py <video_file> <level>
    python main.py <video_file> --srt <subtitle_file> <level>
    Add 'd' at the end to delete generated subtitle files after playback.

Examples:
    python main.py movie.mp4 2
    python main.py movie.mp4 --srt existing_subs.srt 3
    python main.py movie.mp4 --srt existing_subs.srt 3 d
""")

def main():
    """Main entry point for the subtitle editor and video player."""
    args = sys.argv
    if len(args) < 3:
        print("❌ Error: Not enough arguments.")
        print_usage()
        return

    # video_file is the first argument
    file_path_of_movie = args[1]
    # Check if 'd' is present anywhere in arguments to trigger cleanup
    delete_after = 'd' in args

    # Option 1: Use an existing SRT file
    if args[2] == "--srt":
        if len(args) < 5:
            print("❌ Error: Not enough arguments for '--srt' option.")
            print_usage()
            return

        srt_path = args[3]

        try:
            level = int(args[4])
        except ValueError:
            print("❌ Error: Level must be an integer.")
            return

        print(f"➡ Editing existing subtitle file: {srt_path} with level {level}")
        file_to_edit_file.taker(srt_path, level)
        print("✅ Subtitle editing completed.")

    # Option 2: Extract subtitles from the video file automatically
    else:
        try:
            level = int(args[2])
        except ValueError:
            print("❌ Error: Level must be an integer.")
            return

        print(f"➡ Extracting subtitles from: {file_path_of_movie}")
        creating_the_subtitle_file.extract_subtitle_simple(file_path_of_movie, "subtitle.srt")
        print("✅ Subtitle extraction completed.")

        print(f"➡ Editing extracted subtitles with level {level}")
        file_to_edit_file.taker("subtitle.srt", level)
        print("✅ Subtitle editing completed.")

    # Play the video using the newly created edited_subtitle.srt
    print("🎬 Playing video with edited subtitles...")
    playing.play_with_subtitles(file_path_of_movie, "edited_subtitle.srt")

    # Clean up files if 'd' flag was provided
    if delete_after:
        print("🧹 Deleting temporary subtitle files...")
        file_ops.delete_file("edited_subtitle.srt")
        file_ops.delete_file("subtitle.srt")
        print("✅ Temporary files deleted.")

if __name__ == "__main__":
    main()
