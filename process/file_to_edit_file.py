import sys
sys.path.insert(0, '/home/karan/Desktop/dualipa/unipro')

from . import sentence_editor
from concurrent.futures import ThreadPoolExecutor
from tqdm import tqdm

def process_line(line_level):
    """
    Processes a single line from the SRT file.
    Skips timestamps and empty lines; edits actual text content.
    """
    line, level = line_level  # Unpack tuple from map
    
    # Skip timestamp lines (e.g., 00:00:20,000 --> 00:00:24,400) or empty lines
    if line[0].isdigit() or line.startswith("\n"):
        return line
    
    # Handle HTML-style font tags often found in subtitles
    if line.startswith("<font"):
        index1st = line.find(">")
        indexlast = line.rfind("</font>")
        first = line[:index1st + 1]
        last = line[indexlast:]
        sentence = line[index1st + 1:indexlast]
        
        # Edit only the text inside the font tags
        newsentence = sentence_editor.edit_sentence(sentence, level)
        return first + "<b>" + newsentence + "</b>" + last
    else:
        # Standard text line
        sentence = line
        return sentence_editor.edit_sentence(sentence, level) + "\n"

def taker(oldpath, level):
    """
    Reads the SRT file and uses multiple threads to process its content.
    """
    newpath = "edited_subtitle.srt"
    print("Reading the file...")

    # Load entire file into memory for faster access
    with open(oldpath, "r") as f1:
        lines = f1.readlines()

    print(f"Processing {len(lines)} lines in parallel...\n")

    # Use ThreadPoolExecutor for I/O bound tasks (fetching meanings via API)
    # This allows processing multiple words simultaneously.
    with ThreadPoolExecutor() as executor:
        processed_lines = list(
            tqdm(
                executor.map(process_line, [(line, level) for line in lines]),
                total=len(lines),
                desc="Editing subtitles",
                unit="line"
            )
        )

    print("\nWriting to output file...")

    # Write the modified content back to the new file
    with open(newpath, "w") as f2:
        f2.writelines(processed_lines)

    print("✅ Subtitle editing completed.")

if __name__ == "__main__":
    # Test call with level 4 (e.g., B2 in CEFR)
    taker("subtitle.srt", 4)
