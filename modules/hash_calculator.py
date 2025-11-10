"""
Hash Calculator Module
Calculates file hashes using various algorithms (MD5, SHA1, SHA256, SHA512)
"""

import hashlib
import os


class HashCalculator:
    """Calculate and verify file hashes using different algorithms."""
    
    SUPPORTED_ALGORITHMS = {
        'MD5': hashlib.md5,
        'SHA1': hashlib.sha1,
        'SHA256': hashlib.sha256,
        'SHA512': hashlib.sha512
    }
    
    def __init__(self):
        """Initialize the hash calculator."""
        pass
    
    def calculate(self, file_path, algorithm='SHA256', chunk_size=8192):
        """
        Calculate hash of a file.
        
        Args:
            file_path (str): Path to the file
            algorithm (str): Hash algorithm to use (MD5, SHA1, SHA256, SHA512)
            chunk_size (int): Size of chunks to read file in bytes
            
        Returns:
            str: Hexadecimal hash value
            
        Raises:
            ValueError: If algorithm is not supported
            FileNotFoundError: If file does not exist
            IOError: If file cannot be read
        """
        if algorithm.upper() not in self.SUPPORTED_ALGORITHMS:
            raise ValueError(f"Unsupported algorithm: {algorithm}")
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        hash_obj = self.SUPPORTED_ALGORITHMS[algorithm.upper()]()
        
        try:
            with open(file_path, 'rb') as f:
                while chunk := f.read(chunk_size):
                    hash_obj.update(chunk)
            return hash_obj.hexdigest()
        except IOError as e:
            raise IOError(f"Error reading file: {str(e)}")
    
    def verify(self, file_path, expected_hash, algorithm='SHA256'):
        """
        Verify file hash against expected value.
        
        Args:
            file_path (str): Path to the file
            expected_hash (str): Expected hash value
            algorithm (str): Hash algorithm to use
            
        Returns:
            bool: True if hash matches, False otherwise
        """
        calculated_hash = self.calculate(file_path, algorithm)
        return calculated_hash.upper() == expected_hash.strip().upper()

