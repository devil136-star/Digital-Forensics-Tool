"""
File Type Identifier Module
Identifies file types by magic numbers/headers
"""

import os
import struct


class FileTypeIdentifier:
    """Identify file types by magic numbers."""
    
    # Common file signatures (magic numbers)
    SIGNATURES = {
        # Images
        b'\xFF\xD8\xFF': ('JPEG', 'image/jpeg'),
        b'\x89PNG\r\n\x1a\n': ('PNG', 'image/png'),
        b'GIF87a': ('GIF87a', 'image/gif'),
        b'GIF89a': ('GIF89a', 'image/gif'),
        b'BM': ('BMP', 'image/bmp'),
        b'RIFF': ('WEBP/AVI', 'image/webp'),
        
        # Documents
        b'%PDF': ('PDF', 'application/pdf'),
        b'PK\x03\x04': ('ZIP/Office', 'application/zip'),
        b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1': ('MS Office', 'application/msword'),
        b'{\\rtf': ('RTF', 'application/rtf'),
        
        # Archives
        b'Rar!\x1a\x07': ('RAR', 'application/x-rar-compressed'),
        b'7z\xbc\xaf\x27\x1c': ('7Z', 'application/x-7z-compressed'),
        b'\x1f\x8b': ('GZIP', 'application/gzip'),
        
        # Executables
        b'MZ': ('PE/EXE', 'application/x-msdownload'),
        b'\x7fELF': ('ELF', 'application/x-executable'),
        b'\xca\xfe\xba\xbe': ('Java Class', 'application/java'),
        
        # Audio/Video
        b'ID3': ('MP3', 'audio/mpeg'),
        b'\x00\x00\x00\x18ftypmp4': ('MP4', 'video/mp4'),
        b'\x00\x00\x00\x20ftypmp4': ('MP4', 'video/mp4'),
        b'RIFF': ('WAV/AVI', 'audio/wav'),
        
        # Text
        b'\xef\xbb\xbf': ('UTF-8 BOM', 'text/plain'),
        b'\xff\xfe': ('UTF-16 LE', 'text/plain'),
        b'\xfe\xff': ('UTF-16 BE', 'text/plain'),
    }
    
    def identify(self, file_path):
        """
        Identify file type by magic number.
        
        Args:
            file_path (str): Path to the file
            
        Returns:
            dict: File type information
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        result = {
            'file_path': file_path,
            'file_name': os.path.basename(file_path),
            'extension': os.path.splitext(file_path)[1].lower(),
            'detected_type': 'Unknown',
            'mime_type': 'application/octet-stream',
            'signature': None,
            'header_hex': None,
            'match': False
        }
        
        try:
            with open(file_path, 'rb') as f:
                # Read first 32 bytes
                header = f.read(32)
                result['header_hex'] = header.hex()
                
                # Check against known signatures
                for signature, (file_type, mime_type) in self.SIGNATURES.items():
                    if header.startswith(signature):
                        result['detected_type'] = file_type
                        result['mime_type'] = mime_type
                        result['signature'] = signature.hex()
                        result['match'] = True
                        break
                
                # Check if extension matches detected type
                result['extension_match'] = self._check_extension_match(
                    result['extension'], 
                    result['detected_type']
                )
                
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def _check_extension_match(self, extension, detected_type):
        """Check if file extension matches detected type."""
        extension_map = {
            '.jpg': ['JPEG', 'JPG'],
            '.jpeg': ['JPEG', 'JPG'],
            '.png': ['PNG'],
            '.gif': ['GIF87a', 'GIF89a'],
            '.bmp': ['BMP'],
            '.pdf': ['PDF'],
            '.zip': ['ZIP/Office'],
            '.doc': ['MS Office'],
            '.docx': ['ZIP/Office'],
            '.exe': ['PE/EXE'],
            '.dll': ['PE/EXE'],
            '.mp3': ['MP3'],
            '.mp4': ['MP4'],
        }
        
        if extension in extension_map:
            return detected_type in extension_map[extension]
        return None

