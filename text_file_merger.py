#!/usr/bin/env python3
"""Text File Merger - merge all .txt files in a folder into one file.

Usage:
    python3 text_file_merger.py ./notes combined.txt
    python3 text_file_merger.py ./notes combined.txt --recursive --no-header
"""
import argparse
import os
import sys


def merge(folder, output, recursive=False, header=True, separator="\n\n"):
    if not os.path.isdir(folder):
        print(f"Error: folder not found: {folder}")
        return 1
    if recursive:
        paths = []
        for root, _, files in os.walk(folder):
            for name in sorted(files):
                if name.endswith(".txt"):
                    paths.append(os.path.join(root, name))
    else:
        paths = [os.path.join(folder, name) for name in sorted(os.listdir(folder))
                 if name.endswith(".txt") and os.path.isfile(os.path.join(folder, name))]
    # Never merge the output file into itself.
    output_abs = os.path.abspath(output)
    paths = [p for p in paths if os.path.abspath(p) != output_abs]
    if not paths:
        print("No .txt files found to merge.")
        return 1
    parts = []
    for path in paths:
        with open(path, encoding="utf-8", errors="replace") as f:
            content = f.read().rstrip()
        if header:
            parts.append(f"===== {os.path.basename(path)} =====\n{content}")
        else:
            parts.append(content)
        print(f"Added: {path}")
    with open(output, "w", encoding="utf-8") as f:
        f.write(separator.join(parts) + "\n")
    print(f"\nMerged {len(paths)} file(s) -> {output}")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Merge all .txt files in a folder into one file.")
    parser.add_argument("folder", help="Folder containing .txt files")
    parser.add_argument("output", help="Output file")
    parser.add_argument("--recursive", action="store_true", help="Include subfolders")
    parser.add_argument("--no-header", action="store_true", help="Don't add a filename header per file")
    args = parser.parse_args()
    return merge(args.folder, args.output, args.recursive, header=not args.no_header)


if __name__ == "__main__":
    sys.exit(main())
