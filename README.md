# Digital Forensics Tool

A comprehensive Python-based digital forensics tool that automates basic digital forensic tasks including file hash calculation, metadata extraction, and timeline generation.
## Screenshots
![Description]
<img width="1920" height="1080" alt="Screenshot 2025-11-10 221434" src="https://github.com/user-attachments/assets/138193a4-7f35-435e-93a0-0b47c3387ee6" />

<img width="1920" height="1080" alt="Screenshot 2025-11-10 221455" src="https://github.com/user-attachments/assets/5698698d-b294-4611-8fec-0ed3f4b82f01" />

<img width="1920" height="1080" alt="Screenshot 2025-11-10 221702" src="https://github.com/user-attachments/assets/01b874ac-6cc3-4108-a4a7-7ee28dc2b5da" />


<img width="1920" height="1080" alt="Screenshot 2025-11-10 221410" src="https://github.com/user-attachments/assets/d8e70936-d711-40e2-b483-7ca45a26c0c5" />

## Features

### 🔐 Hash Calculator
- Calculate file hashes using multiple algorithms:
  - MD5
  - SHA1
  - SHA256
  - SHA512
- Verify file integrity by comparing calculated hashes with expected values
- Support for large files with chunked reading

### 📋 Metadata Extractor
- Extract metadata from various file types:
  - **Images**: JPEG, PNG, GIF, BMP, TIFF (EXIF data)
  - **Documents**: PDF, DOC, DOCX, XLS, XLSX
  - **Executables**: EXE, DLL, SO, BIN
- Extract basic file information (size, timestamps, permissions)
- Export metadata reports to text files

### 📅 Timeline Generator
- Generate timelines of file access and modification events
- Support for directory scanning with optional subdirectory inclusion
- Sort by creation, modification, or access time
- Export timeline reports for analysis

## Screenshots

The tool features a clean, user-friendly GUI with three main tabs:
- **Hash Calculator**: Calculate and verify file hashes
- **Metadata Extractor**: Extract and view file metadata
- **Timeline Generator**: Generate file event timelines

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository** (or download the project):
   ```bash
   git clone <repository-url>
   cd "Digital Forensics Tool"
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

## Usage Guide

### Hash Calculator

1. Click on the "Hash Calculator" tab
2. Click "Browse" to select a file
3. Choose a hash algorithm (MD5, SHA1, SHA256, or SHA512)
4. Click "Calculate Hash" to compute the file hash
5. Use "Verify Hash" to compare against an expected hash value

**Example Use Cases:**
- Verify file integrity after download
- Detect file tampering
- Create checksums for evidence files

### Metadata Extractor

1. Click on the "Metadata Extractor" tab
2. Click "Browse" to select a file (images, documents, or executables)
3. Click "Extract Metadata" to view file metadata
4. Use "Export Report" to save metadata to a text file

**Example Use Cases:**
- Extract EXIF data from images (camera settings, GPS coordinates, timestamps)
- Analyze document properties
- Examine executable file information

### Timeline Generator

1. Click on the "Timeline Generator" tab
2. Click "Browse" to select a directory
3. Choose options:
   - Include/Exclude subdirectories
   - Sort by: Modified, Accessed, or Created time
4. Click "Generate Timeline" to create the timeline
5. Use "Export Timeline" to save the report

**Example Use Cases:**
- Investigate file access patterns
- Identify recently modified files
- Create chronological evidence reports

## Project Structure

```
Digital Forensics Tool/
│
├── main.py                      # Main GUI application
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── SETUP_GUIDE.md              # Detailed setup instructions
├── CODE_EXPLANATION.md         # Code documentation
│
└── modules/
    ├── __init__.py
    ├── hash_calculator.py       # Hash calculation module
    ├── metadata_extractor.py    # Metadata extraction module
    └── timeline_generator.py    # Timeline generation module
```

## Code Explanation

For detailed code explanations, see [CODE_EXPLANATION.md](CODE_EXPLANATION.md).

## Sample Reports

The tool generates reports in text format that can be exported and saved. Sample report formats:

### Hash Report
```
File: example.txt
Path: C:\Users\Documents\example.txt
Algorithm: SHA256
Hash: a3b5c7d9e1f2...
```

### Metadata Report
```
METADATA EXTRACTION REPORT
============================================================
File: photo.jpg
Path: C:\Users\Pictures\photo.jpg
Size: 2048576 bytes
Image Format: JPEG
Image Size: 1920 x 1080
EXIF Data: {...}
```

### Timeline Report
```
FILE TIMELINE REPORT
================================================================================
Directory: C:\Users\Documents
Include Subdirectories: True
Sort By: modified
--------------------------------------------------------------------------------

2024-01-15 14:30:00 | Created: 2024-01-10 10:00:00 | Modified: 2024-01-15 14:30:00 | ...
```

## Technical Details

### Hash Calculation
- Uses Python's built-in `hashlib` library
- Implements chunked reading for memory efficiency with large files
- Supports multiple hash algorithms

### Metadata Extraction
- Uses `Pillow` (PIL) for image metadata extraction
- Uses `ExifRead` as a fallback for EXIF data
- Extracts basic file system metadata (timestamps, size, permissions)

### Timeline Generation
- Recursively scans directories
- Collects file system timestamps (created, modified, accessed)
- Sorts and formats timeline entries chronologically

## Limitations

- Document metadata extraction is basic (advanced extraction requires additional libraries)
- Executable metadata extraction is basic (PE file analysis requires specialized tools)
- Large directory scans may take time
- Some files may be inaccessible due to permissions

## Future Enhancements

- Support for additional hash algorithms
- Advanced document metadata extraction (PDF, Office files)
- PE file analysis for Windows executables
- Database storage for timeline data
- Graphical timeline visualization
- Batch processing capabilities
- Command-line interface (CLI) option

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

This project is open-source and available for educational and professional use.

## Author

**Himanshu Kumar**

- TryHackMe: [smartdevil.in.ac](https://tryhackme.com/p/smartdevil.in.ac)
- LinkedIn: [himanshu-kumar-777a50292](https://www.linkedin.com/in/himanshu-kumar-777a50292/)
- GitHub: [devil136-star](https://github.com/devil136-star)
- Instagram: [devil.ac.in](https://www.instagram.com/devil.ac.in/)

## Acknowledgments

Built with Python and tkinter for the GUI. Uses various open-source libraries for enhanced functionality.

---

**Note**: This tool is designed for legitimate digital forensics and security analysis purposes. Always ensure you have proper authorization before analyzing files or systems.


