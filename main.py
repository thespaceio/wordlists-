#!/usr/bin/env python3
"""
Password wordlist expander - hardcoded file paths version.
Reads words from a file, appends numeric suffixes (e.g., "01", "2001"),
and writes original words + variations to a new output file.
"""


def generate_suffixes():
    """
    Returns a list of numeric suffixes to append to each word.
    Modify this list to change which suffixes are added.
    """
    # Just the two suffixes you mentioned in the example
    suffixes = ["01", "2001"]

    # If you want more common suffixes, uncomment the lines below:
    suffixes.extend([f"{i:02d}" for i in range(10, 100)])  # 10-99
    suffixes.extend([str(year) for year in range(1990, 2026)])  # years 1990-2025

    return suffixes


def expand_wordlist(input_file, output_file):
    """
    Read words from input_file, generate variations by appending each suffix,
    and write all words (originals + variations) to output_file.
    """
    suffixes = generate_suffixes()

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            # Read each line, strip whitespace, ignore empty lines
            words = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        return
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    if not words:
        print("Warning: No words found in the input file.")
        return

    output_lines = []
    for word in words:
        output_lines.append(word)  # keep original
        for suffix in suffixes:
            output_lines.append(f"{word}{suffix}")

    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("\n".join(output_lines))
        print(f"Done! Expanded from {len(words)} words to {len(output_lines)} passwords.")
        print(f"Saved to: {output_file}")
    except Exception as e:
        print(f"Error writing output file: {e}")


# ========== EDIT THESE TWO PATHS ==========
INPUT_FILE = r"C:\Users\USER\Desktop\nigerian_wordlist_500k.txt"  # Change to your input file path
OUTPUT_FILE = "expanded.txt"  # Change to your desired output file path
# =========================================

if __name__ == "__main__":
    expand_wordlist(INPUT_FILE, OUTPUT_FILE)