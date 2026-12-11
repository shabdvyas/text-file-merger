# Text File Merger

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Automation](https://img.shields.io/badge/Type-Automation-orange)

Merge every `.txt` file in a folder into a single file — perfect for combining notes, chapters, or log snippets.

## Features

- Merges all `.txt` files in alphabetical order
- Adds a `===== filename =====` header above each file's content
- `--recursive` mode includes files from subfolders
- `--no-header` mode merges plain content only
- Never merges the output file into itself

## How to Run

```bash
python3 text_file_merger.py ./notes combined.txt
python3 text_file_merger.py ./notes combined.txt --recursive --no-header
```

## Example output

```
Added: ./notes/chapter1.txt
Added: ./notes/chapter2.txt

Merged 2 file(s) -> combined.txt
```

## Author

Shabd Vyas
