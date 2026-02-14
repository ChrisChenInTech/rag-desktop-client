"""
Build script for AI Knowledge Base Assistant.
Uses PyInstaller to create a single executable.
"""

import subprocess
import sys


def main():
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconsole",
        "--onefile",
        "--name=AI_Assistant_v0.1.0",
        "main.py",
    ]

    print("Running PyInstaller...")
    result = subprocess.run(cmd)

    if result.returncode == 0:
        print("Build completed successfully.")
        print("Output path: dist/AI_Assistant_v0.1.0.exe")
    else:
        print("Build failed.")
        sys.exit(1)


if __name__ == "__main__":
    main()
