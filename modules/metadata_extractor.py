"""
Metadata Extractor Module
Extracts metadata from various file types including images, documents, and executables
"""

import os
import json
from datetime import datetime
from pathlib import Path

try:
    from PIL import Image
    from PIL.ExifTags import TAGS
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    import exifread
    EXIFREAD_AVAILABLE = True
except ImportError:
    EXIFREAD_AVAILABLE = False


class MetadataExtractor:
    """Extract metadata from various file types."""
    
    def __init__(self):
        """Initialize the metadata extractor."""
        pass
    
    def extract(self, file_path):
        """
        Extract metadata from a file.
        
        Args:
            file_path (str): Path to the file
            
        Returns:
            dict: Dictionary containing metadata
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        metadata = {}
        
        # Basic file information
        metadata.update(self._get_basic_info(file_path))
        
        # File type specific metadata
        file_ext = Path(file_path).suffix.lower()
        
        if file_ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif']:
            metadata.update(self._extract_image_metadata(file_path))
        elif file_ext in ['.pdf', '.doc', '.docx', '.xls', '.xlsx']:
            metadata.update(self._extract_document_metadata(file_path))
        elif file_ext in ['.exe', '.dll', '.so', '.bin']:
            metadata.update(self._extract_executable_metadata(file_path))
        
        return metadata
    
    def _get_basic_info(self, file_path):
        """Extract basic file information."""
        stat = os.stat(file_path)
        
        return {
            'File Name': os.path.basename(file_path),
            'File Path': file_path,
            'File Size (bytes)': stat.st_size,
            'File Size (KB)': round(stat.st_size / 1024, 2),
            'File Size (MB)': round(stat.st_size / (1024 * 1024), 2),
            'File Extension': Path(file_path).suffix,
            'Created': datetime.fromtimestamp(stat.st_ctime).strftime('%Y-%m-%d %H:%M:%S'),
            'Modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
            'Accessed': datetime.fromtimestamp(stat.st_atime).strftime('%Y-%m-%d %H:%M:%S'),
            'Is File': os.path.isfile(file_path),
            'Is Directory': os.path.isdir(file_path),
        }
    
    def _extract_image_metadata(self, file_path):
        """Extract metadata from image files."""
        metadata = {}
        
        # Try using PIL/Pillow
        if PIL_AVAILABLE:
            try:
                with Image.open(file_path) as img:
                    metadata['Image Format'] = img.format
                    metadata['Image Mode'] = img.mode
                    metadata['Image Size'] = f"{img.size[0]} x {img.size[1]}"
                    
                    # Extract EXIF data
                    if hasattr(img, '_getexif') and img._getexif() is not None:
                        exif_data = {}
                        for tag_id, value in img._getexif().items():
                            tag = TAGS.get(tag_id, tag_id)
                            exif_data[tag] = str(value)
                        if exif_data:
                            metadata['EXIF Data'] = json.dumps(exif_data, indent=2)
            except Exception as e:
                metadata['Image Metadata Error'] = str(e)
        
        # Try using exifread as fallback
        if EXIFREAD_AVAILABLE and not metadata.get('EXIF Data'):
            try:
                with open(file_path, 'rb') as f:
                    tags = exifread.process_file(f)
                    if tags:
                        exif_data = {}
                        for tag in tags.keys():
                            exif_data[tag] = str(tags[tag])
                        metadata['EXIF Data (exifread)'] = json.dumps(exif_data, indent=2)
            except Exception as e:
                if 'Image Metadata Error' not in metadata:
                    metadata['Image Metadata Error'] = str(e)
        
        return metadata
    
    def _extract_document_metadata(self, file_path):
        """Extract metadata from document files."""
        metadata = {
            'Document Type': 'Document File',
            'Note': 'Advanced document metadata extraction requires specialized libraries'
        }
        
        # For PDF files, we could use PyPDF2 or pdfplumber
        # For Office files, we could use python-docx, openpyxl, etc.
        # This is a basic implementation
        
        return metadata
    
    def _extract_executable_metadata(self, file_path):
        """Extract metadata from executable files."""
        metadata = {
            'Executable Type': 'Executable File',
            'Note': 'Advanced executable metadata extraction requires specialized tools'
        }
        
        # On Windows, we could use pefile for PE files
        # On Linux, we could use readelf, objdump, etc.
        # This is a basic implementation
        
        return metadata

