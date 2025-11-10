# Quick Start Guide

Get up and running with the Digital Forensics Tool in minutes!

## Installation (2 minutes)

1. **Install Python** (if not already installed)
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

That's it! The GUI should open.

## First Steps

### 1. Calculate a File Hash

1. Click the **"Hash Calculator"** tab
2. Click **"Browse"** and select any file
3. Choose a hash algorithm (SHA256 is recommended)
4. Click **"Calculate Hash"**
5. The hash will appear in the output area

### 2. Extract Image Metadata

1. Click the **"Metadata Extractor"** tab
2. Click **"Browse"** and select an image file (JPG, PNG, etc.)
3. Click **"Extract Metadata"**
4. View EXIF data, image dimensions, and file information

### 3. Generate a Timeline

1. Click the **"Timeline Generator"** tab
2. Click **"Browse"** and select a folder
3. Choose your options (include subdirectories, sort by time)
4. Click **"Generate Timeline"**
5. View the chronological list of file events

## Tips

- **Export Reports**: Use the "Export" buttons to save results to text files
- **Verify Hashes**: Use "Verify Hash" to check if a file matches an expected hash
- **Large Directories**: Timeline generation may take time for large directories
- **Permissions**: Some files may be inaccessible due to permissions

## Need Help?

- See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup instructions
- See [README.md](README.md) for full documentation
- See [CODE_EXPLANATION.md](CODE_EXPLANATION.md) for code details

## Common Issues

**"ModuleNotFoundError"**: Run `pip install -r requirements.txt`

**"tkinter not found"** (Linux): Run `sudo apt-get install python3-tk`

**Window doesn't open**: Check terminal for error messages

---

Happy forensics! 🔍

