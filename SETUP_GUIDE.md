# Setup Guide - Digital Forensics Tool

This guide will walk you through setting up and running the Digital Forensics Tool on your system.

## System Requirements

- **Operating System**: Windows, macOS, or Linux
- **Python Version**: 3.7 or higher
- **RAM**: Minimum 512MB (1GB recommended)
- **Disk Space**: ~50MB for installation

## Step-by-Step Installation

### Step 1: Verify Python Installation

First, check if Python is installed on your system:

**Windows:**
```bash
python --version
```

**macOS/Linux:**
```bash
python3 --version
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/).

**Important**: During installation on Windows, check "Add Python to PATH" option.

### Step 2: Download the Project

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd "Digital Forensics Tool"
   ```

   Or download and extract the ZIP file to your desired location.

### Step 3: Navigate to Project Directory

Open a terminal/command prompt and navigate to the project directory:

**Windows:**
```bash
cd "D:\PROJECTS\Digital Forensics Tool"
```

**macOS/Linux:**
```bash
cd "/path/to/Digital Forensics Tool"
```

### Step 4: Create Virtual Environment (Recommended)

Creating a virtual environment is recommended to avoid conflicts with other Python projects:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt, indicating the virtual environment is active.

### Step 5: Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

This will install:
- Pillow (for image processing)
- ExifRead (for EXIF data extraction)

### Step 6: Run the Application

Start the application:

**Windows:**
```bash
python main.py
```

**macOS/Linux:**
```bash
python3 main.py
```

The GUI window should open, and you're ready to use the tool!

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'tkinter'"

**Solution**: 
- On Linux, install tkinter: `sudo apt-get install python3-tk` (Ubuntu/Debian) or `sudo yum install python3-tkinter` (CentOS/RHEL)
- On macOS, tkinter should be included with Python
- On Windows, tkinter is included by default

### Issue: "pip is not recognized"

**Solution**: 
- Ensure Python is added to your PATH
- Try using `python -m pip` instead of `pip`
- Reinstall Python with "Add to PATH" option checked

### Issue: "Permission denied" errors

**Solution**: 
- On Linux/macOS, you may need to use `sudo` for system-wide installation (not recommended)
- Better: Use a virtual environment (see Step 4)

### Issue: Application window doesn't open

**Solution**: 
- Check if Python is running: `python --version`
- Verify all dependencies are installed: `pip list`
- Check for error messages in the terminal

### Issue: Metadata extraction not working for images

**Solution**: 
- Ensure Pillow is installed: `pip install Pillow`
- Verify image file is not corrupted
- Check file permissions

## Running Without Virtual Environment

If you prefer not to use a virtual environment:

1. Install dependencies globally:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python main.py
   ```

**Note**: Installing packages globally may cause conflicts with other Python projects.

## Updating the Tool

To update the tool with the latest changes:

1. Pull latest changes from repository:
   ```bash
   git pull
   ```

2. Update dependencies:
   ```bash
   pip install -r requirements.txt --upgrade
   ```

## Uninstallation

To remove the tool:

1. Deactivate virtual environment (if used):
   ```bash
   deactivate
   ```

2. Delete the project directory

3. (Optional) Uninstall packages:
   ```bash
   pip uninstall Pillow ExifRead
   ```

## Additional Configuration

### Changing Default Settings

You can modify default settings in `main.py`:
- Window size: Change `geometry("900x700")`
- Default hash algorithm: Change `value="SHA256"` in hash algorithm selection

### Adding Custom File Types

To add support for additional file types, modify `modules/metadata_extractor.py` and add new file extensions to the extraction logic.

## Getting Help

If you encounter issues:

1. Check the [README.md](README.md) for common solutions
2. Review [CODE_EXPLANATION.md](CODE_EXPLANATION.md) for code details
3. Open an issue on GitHub
4. Contact the developer

## Next Steps

After setup:
1. Read the [README.md](README.md) for usage instructions
2. Try calculating a hash for a test file
3. Extract metadata from an image
4. Generate a timeline for a directory

Enjoy using the Digital Forensics Tool!

