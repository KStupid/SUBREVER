# Subtitle Editor & Video Player

A Python-based tool that extracts, edits, and filters subtitles based on CEFR language proficiency levels.

## Overview

This application helps learners of English (or other languages) by:
- Extracting subtitles from video files automatically
- Filtering subtitle vocabulary based on CEFR (Common European Framework of Reference) proficiency levels
- Playing videos with edited subtitles
- Supporting pre-existing SRT subtitle files

## Features

- **Automatic subtitle extraction** from MP4, MKV, and other video formats
- **CEFR-based filtering** to match language proficiency levels (1-6)
- **Existing subtitle support** with `--srt` option
- **Video playback** with filtered subtitles
- **Automatic cleanup** of temporary files with `d` flag

## Requirements

- Python 3.x
- ffmpeg (for subtitle extraction)
- Required Python packages (see imports)

## Installation

```bash
# Install required dependencies
pip install -r requirements.txt

# Create virtual environment (optional)
python3 -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

## Usage

### Basic Syntax

```bash
python main.py <video_file> <level> [d]
python main.py <video_file> --srt <subtitle_file> <level> [d]
```

### Arguments

| Argument | Description | Example |
|----------|-------------|---------|
| `<video_file>` | Path to the video file | `movie.mp4` |
| `<level>` | CEFR level (1-6) for filtering subtitles | `2` |
| `--srt` | Optional flag to use existing subtitle file | `--srt` |
| `<subtitle_file>` | Path to existing SRT subtitle file | `subtitles.srt` |
| `d` | Optional flag to delete temporary files after playback | `d` |

### CEFR Levels

- **Level 1**: A1 (Beginner) - Most basic vocabulary
- **Level 2**: A2 (Elementary) - Simple phrases and common words
- **Level 3**: B1 (Intermediate) - Everyday language and common expressions
- **Level 4**: B2 (Upper Intermediate) - Complex sentences and varied topics
- **Level 5**: C1 (Advanced) - Sophisticated language and nuanced meaning
- **Level 6**: C2 (Mastery) - Native-level proficiency

## Examples

### Extract and Filter Subtitles from Video

```bash
# Extract subtitles from movie.mp4 and filter for level 2 (beginner)
python main.py movie.mp4 2

# Same as above, but delete temporary files after playback
python main.py movie.mp4 2 d
```

### Edit Existing Subtitle File

```bash
# Filter existing_subs.srt for level 3 (intermediate)
python main.py movie.mp4 --srt existing_subs.srt 3

# Filter existing subtitles and clean up temporary files
python main.py movie.mp4 --srt existing_subs.srt 3 d
```

## Output Files

The script generates the following files:

| File | Description |
|------|-------------|
| `subtitle.srt` | Extracted subtitles from video (temporary) |
| `edited_subtitle.srt` | Filtered subtitles based on CEFR level |

**Note**: These files are only deleted if the `d` flag is provided at the end of the command.

## Workflow

```
1. Parse command-line arguments
                    ↓
2. Load CEFR analyzer → checks proficiency levels
                    ↓
3. Extract/Load Subtitles
                    ↓
4. Filter subtitles based on level
                    ↓
5. Play video with edited subtitles
                    ↓
6. Clean up temporary files (optional)
```

## Troubleshooting

### Error: "Not enough arguments"
Make sure you provide all required arguments:
```bash
# ❌ Wrong
python main.py movie.mp4

# ✅ Correct
python main.py movie.mp4 2
```

### Error: "Level must be an integer"
The level must be a number between 1-6:
```bash
# ❌ Wrong
python main.py movie.mp4 intermediate

# ✅ Correct
python main.py movie.mp4 3
```

### Error: "Video file not found"
Verify the video file path is correct:
```bash
# ❌ Wrong
python main.py /wrong/path/movie.mp4 2

# ✅ Correct
python main.py ./movie.mp4 2
```

### Subtitles not extracted
Ensure ffmpeg is installed and the video file contains subtitle streams:
```bash
# Check ffmpeg installation
ffmpeg -version

# Verify video has subtitles
ffprobe movie.mp4
```

## Module Structure

- `main.py` - Entry point and argument parsing
- `common_f/load.py` - CEFR analyzer loader
- `file_to_edit_file.py` - Subtitle editing and filtering
- `creating_the_subtitle_file.py` - Subtitle extraction from video
- `playing.py` - Video playback with subtitles
- `filed.py` - File cleanup utilities

## Advanced Options

### Modify CEFR Filtering Levels

Edit the `common_f/load.py` module to customize vocabulary lists for each level.

### Support Additional Video Formats

The extraction supports any format ffmpeg can handle (MP4, MKV, AVI, etc.).

## Contributing

To improve the script:
1. Test with different video formats
2. Expand CEFR vocabulary lists
3. Add support for multiple languages
4. Improve subtitle timing accuracy

## License

[Add your license here]

## Support

For issues or questions, please check:
- Verify all arguments are provided correctly
- Ensure video file exists and is accessible
- Confirm ffmpeg is installed on your system
