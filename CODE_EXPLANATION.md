# Code Explanation - Digital Forensics Tool

This document provides a detailed explanation of the codebase structure and implementation.

## Architecture Overview

The Digital Forensics Tool follows a modular architecture with separation of concerns:

```
┌─────────────────┐
│   main.py       │  ← GUI Application (Presentation Layer)
└────────┬────────┘
         │
    ┌────┴────┬──────────────┬──────────────┐
    │         │              │              │
┌───▼───┐ ┌──▼────┐ ┌───────▼────┐ ┌───────▼────┐
│ Hash  │ │Meta-  │ │ Timeline   │ │  Modules   │
│Calc.  │ │data   │ │ Generator  │ │  Package   │
└───────┘ └───────┘ └────────────┘ └────────────┘
```

## File Structure

### main.py

The main application file containing the GUI implementation using tkinter.

#### Key Components:

1. **DigitalForensicsTool Class**
   - Main application class that initializes and manages the GUI
   - Methods:
     - `__init__()`: Initializes the application window and modules
     - `setup_ui()`: Creates the main UI structure
     - `setup_hash_tab()`: Creates the hash calculator interface
     - `setup_metadata_tab()`: Creates the metadata extractor interface
     - `setup_timeline_tab()`: Creates the timeline generator interface
     - `setup_footer()`: Adds author information and social links

2. **Hash Calculator Methods**
   - `browse_hash_file()`: Opens file dialog for hash calculation
   - `calculate_hash()`: Calculates and displays file hash
   - `verify_hash()`: Verifies file hash against expected value
   - `clear_hash_output()`: Clears the output text area

3. **Metadata Extractor Methods**
   - `browse_metadata_file()`: Opens file dialog for metadata extraction
   - `extract_metadata()`: Extracts and displays file metadata
   - `export_metadata_report()`: Saves metadata report to file
   - `clear_metadata_output()`: Clears the output text area

4. **Timeline Generator Methods**
   - `browse_timeline_directory()`: Opens directory dialog
   - `generate_timeline()`: Generates and displays file timeline
   - `export_timeline()`: Saves timeline report to file
   - `clear_timeline_output()`: Clears the output text area

#### GUI Components Used:

- **ttk.Notebook**: Tabbed interface for organizing features
- **ttk.Frame**: Container widgets for organizing UI elements
- **ttk.Label**: Text labels
- **ttk.Entry**: Text input fields
- **ttk.Button**: Action buttons
- **ttk.Radiobutton**: Option selection
- **ttk.Checkbutton**: Boolean options
- **scrolledtext.ScrolledText**: Multi-line text output with scrolling

### modules/hash_calculator.py

Handles file hash calculation using various algorithms.

#### HashCalculator Class:

```python
class HashCalculator:
    SUPPORTED_ALGORITHMS = {
        'MD5': hashlib.md5,
        'SHA1': hashlib.sha1,
        'SHA256': hashlib.sha256,
        'SHA512': hashlib.sha512
    }
```

**Key Methods:**

1. **`calculate(file_path, algorithm, chunk_size)`**
   - Calculates hash of a file
   - Uses chunked reading for memory efficiency
   - Returns hexadecimal hash string
   - **Algorithm**: Reads file in chunks, updates hash object incrementally

2. **`verify(file_path, expected_hash, algorithm)`**
   - Compares calculated hash with expected value
   - Returns boolean result
   - Case-insensitive comparison

**Technical Details:**
- Uses Python's `hashlib` library
- Chunk size default: 8192 bytes (8KB)
- Handles large files efficiently by reading in chunks
- Supports MD5, SHA1, SHA256, SHA512 algorithms

### modules/metadata_extractor.py

Extracts metadata from various file types.

#### MetadataExtractor Class:

**Key Methods:**

1. **`extract(file_path)`**
   - Main extraction method
   - Determines file type and calls appropriate extractor
   - Returns dictionary of metadata

2. **`_get_basic_info(file_path)`**
   - Extracts basic file system information:
     - File name, path, size
     - Creation, modification, access timestamps
     - File type information

3. **`_extract_image_metadata(file_path)`**
   - Extracts image-specific metadata
   - Uses Pillow (PIL) for EXIF data
   - Falls back to ExifRead if needed
   - Extracts: format, mode, dimensions, EXIF tags

4. **`_extract_document_metadata(file_path)`**
   - Placeholder for document metadata
   - Can be extended with libraries like PyPDF2, python-docx

5. **`_extract_executable_metadata(file_path)`**
   - Placeholder for executable metadata
   - Can be extended with pefile for PE files

**Technical Details:**
- Uses `os.stat()` for file system metadata
- Pillow for image processing and EXIF extraction
- ExifRead as fallback for EXIF data
- JSON formatting for complex metadata structures

### modules/timeline_generator.py

Generates timelines of file access and modification events.

#### TimelineGenerator Class:

**Key Methods:**

1. **`generate(directory_path, include_subdirs, sort_by)`**
   - Main timeline generation method
   - Walks through directory structure
   - Collects file timestamps
   - Sorts and formats entries

2. **`_create_timeline_entry(file_path, sort_by)`**
   - Creates formatted timeline entry for a file
   - Extracts all three timestamps (created, modified, accessed)
   - Formats entry with all relevant information

**Technical Details:**
- Uses `os.walk()` for recursive directory traversal
- Uses `os.stat()` for timestamp extraction
- Handles permission errors gracefully
- Formats timestamps in ISO-like format: `YYYY-MM-DD HH:MM:SS`

**Timeline Entry Format:**
```
[Sort Timestamp] | Created: [timestamp] | Modified: [timestamp] | 
Accessed: [timestamp] | Size: [bytes] | File: [name] | Path: [path]
```

## Data Flow

### Hash Calculation Flow:
```
User selects file → browse_hash_file()
    ↓
User clicks "Calculate Hash" → calculate_hash()
    ↓
HashCalculator.calculate() → reads file in chunks
    ↓
Updates hash object → returns hex digest
    ↓
Display in GUI output area
```

### Metadata Extraction Flow:
```
User selects file → browse_metadata_file()
    ↓
User clicks "Extract Metadata" → extract_metadata()
    ↓
MetadataExtractor.extract() → determines file type
    ↓
Calls appropriate extractor method
    ↓
Collects all metadata → returns dictionary
    ↓
Format and display in GUI
```

### Timeline Generation Flow:
```
User selects directory → browse_timeline_directory()
    ↓
User clicks "Generate Timeline" → generate_timeline()
    ↓
TimelineGenerator.generate() → walks directory
    ↓
For each file: _create_timeline_entry()
    ↓
Sort entries by selected timestamp
    ↓
Format and display in GUI
```

## Error Handling

The code includes comprehensive error handling:

1. **File Not Found**: Checks file existence before processing
2. **Permission Errors**: Handles files that can't be accessed
3. **Invalid Input**: Validates user input before processing
4. **Library Errors**: Gracefully handles missing optional libraries
5. **IO Errors**: Catches file reading/writing errors

## Design Patterns

1. **Modular Design**: Separation of concerns with dedicated modules
2. **Single Responsibility**: Each class has a specific purpose
3. **Error Handling**: Try-except blocks for robust error handling
4. **User Feedback**: Message boxes for errors and success notifications

## Extensibility

The code is designed to be easily extensible:

1. **New Hash Algorithms**: Add to `SUPPORTED_ALGORITHMS` dictionary
2. **New File Types**: Add extraction methods in `MetadataExtractor`
3. **New Features**: Add new tabs to the notebook in `main.py`
4. **Custom Formats**: Modify export methods for different formats

## Performance Considerations

1. **Chunked Reading**: Large files are read in chunks to manage memory
2. **Lazy Loading**: Modules are imported only when needed
3. **Efficient Sorting**: Timeline entries are sorted after collection
4. **GUI Responsiveness**: Long operations could be moved to threads (future enhancement)

## Security Considerations

1. **File Path Validation**: Checks file existence before processing
2. **Permission Handling**: Gracefully handles permission errors
3. **Input Sanitization**: Validates user input
4. **Safe File Operations**: Uses context managers for file operations

## Dependencies

- **tkinter**: Built-in Python GUI library
- **hashlib**: Built-in Python hashing library
- **os, pathlib**: Built-in file system operations
- **Pillow**: External library for image processing
- **ExifRead**: External library for EXIF data

## Future Enhancement Ideas

1. **Threading**: Move long operations to background threads
2. **Progress Bars**: Show progress for long operations
3. **Database Storage**: Store results in SQLite database
4. **Advanced Metadata**: Add support for more file types
5. **CLI Mode**: Add command-line interface option
6. **Batch Processing**: Process multiple files at once
7. **Visual Timeline**: Graphical timeline visualization

---

This codebase is designed to be maintainable, extensible, and user-friendly while providing essential digital forensics capabilities.

