#!/usr/bin/env python3
import sys
import os
import re

def clean_file(filepath):
    with open(filepath, 'r') as f:
        lines = f.readlines()
    new_lines = []
    for line in lines:
        if line.startswith('#'):
            # Check for sensitive patterns
            if any(p in line for p in ['jferreir', '/home/users/', 'Working dir', 'Executable', 'Data prefix', 'Command line']):
                continue
        new_lines.append(line)
    # Write back
    with open(filepath, 'w') as f:
        f.writelines(new_lines)
    print(f"Cleaned {filepath}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python clean_xvg.py <file_or_directory>")
        sys.exit(1)
    target = sys.argv[1]
    if os.path.isfile(target) and target.endswith('.xvg'):
        clean_file(target)
    elif os.path.isdir(target):
        for root, dirs, files in os.walk(target):
            for f in files:
                if f.endswith('.xvg'):
                    clean_file(os.path.join(root, f))
    else:
        print("Invalid target")

if __name__ == '__main__':
    main()