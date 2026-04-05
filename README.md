```markdown
# Password Wordlist Expander

A Python script that takes a wordlist (one word per line) and generates password variations by appending numeric suffixes (e.g., `01`, `2001`). The result is a new, larger wordlist suitable for password cracking, security testing, or dictionary generation.

## Features

- Reads a plain text wordlist (one entry per line)
- Appends customizable numeric suffixes to each word
- Preserves original words in the output
- Outputs the expanded list in the same format (one password per line)
- Handles UTF-8 encoding for international words

## Example

**Input** (`wordlist.txt`):
```
Tunde
Adebayo
shade
emmamnuel
```

**Output** (`expanded.txt`):
```
Tunde
Tunde01
Tunde2001
Adebayo
Adebayo01
Adebayo2001
shade
shade01
shade2001
emmamnuel
emmamnuel01
emmamnuel2001
```

## Requirements

- Python 3.6 or higher
- No external libraries (uses only the standard library)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/password-wordlist-expander.git
   cd password-wordlist-expander
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

## Usage

1. **Edit the file paths** inside `expand_passwords.py`:
   ```python
   INPUT_FILE = "path/to/your/wordlist.txt"
   OUTPUT_FILE = "path/to/your/expanded.txt"
   ```

2. **Customize the suffixes** (optional) – modify the `generate_suffixes()` function:
   ```python
   def generate_suffixes():
       suffixes = ["01", "2001"]          # Change these
       # suffixes.extend(["123", "2024"]) # Add more
       return suffixes
   ```

3. **Run the script**:
   ```bash
   python expand_passwords.py
   ```

### Command-line version (alternative)

If you prefer to pass file paths as arguments, use the command-line version:
```bash
python expand_passwords_cli.py input.txt output.txt
```

## Customization Tips

- **Add years**: Uncomment the line `suffixes.extend([str(year) for year in range(1990, 2026)])`
- **Add two‑digit numbers**: Uncomment `suffixes.extend([f"{i:02d}" for i in range(10, 100)])`
- **Add special characters**: Append `"!"`, `"@"`, `"#"`, etc. to the suffixes list.

## Example Use Cases

- Creating custom dictionaries for password recovery audits
- Expanding common name lists with birth years or numbers
- Preparing wordlists for penetration testing (authorized environments only)

## Notes

- The original input file is never modified.
- Empty lines in the input are ignored.
- Output file is overwritten if it already exists.


## Disclaimer

⚠️ This tool is intended for educational purposes, authorized security testing, or personal use only. Do not use it for illegal activities.
```

This README clearly explains what the project does, how to set it up, and how to customize the suffixes. It also includes an example, installation steps, and a disclaimer. You can adjust the author name and GitHub URL as needed.
