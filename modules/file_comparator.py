"""
File Comparator Module
Compares two files byte-by-byte
"""

import os
import hashlib


class FileComparator:
    """Compare two files and find differences."""
    
    def compare(self, file1_path, file2_path):
        """
        Compare two files.
        
        Args:
            file1_path (str): Path to first file
            file2_path (str): Path to second file
            
        Returns:
            dict: Comparison results
        """
        if not os.path.exists(file1_path):
            raise FileNotFoundError(f"File not found: {file1_path}")
        if not os.path.exists(file2_path):
            raise FileNotFoundError(f"File not found: {file2_path}")
        
        result = {
            'file1': {
                'path': file1_path,
                'name': os.path.basename(file1_path),
                'size': os.path.getsize(file1_path),
                'hash_md5': None,
                'hash_sha256': None
            },
            'file2': {
                'path': file2_path,
                'name': os.path.basename(file2_path),
                'size': os.path.getsize(file2_path),
                'hash_md5': None,
                'hash_sha256': None
            },
            'identical': False,
            'size_match': False,
            'hash_match': False,
            'differences': []
        }
        
        # Calculate hashes
        result['file1']['hash_md5'] = self._calculate_hash(file1_path, 'md5')
        result['file1']['hash_sha256'] = self._calculate_hash(file1_path, 'sha256')
        result['file2']['hash_md5'] = self._calculate_hash(file2_path, 'md5')
        result['file2']['hash_sha256'] = self._calculate_hash(file2_path, 'sha256')
        
        # Compare sizes
        result['size_match'] = result['file1']['size'] == result['file2']['size']
        
        # Compare hashes
        result['hash_match'] = (
            result['file1']['hash_md5'] == result['file2']['hash_md5'] and
            result['file1']['hash_sha256'] == result['file2']['hash_sha256']
        )
        
        result['identical'] = result['hash_match']
        
        # Find byte differences if sizes match
        if result['size_match'] and not result['hash_match']:
            result['differences'] = self._find_differences(file1_path, file2_path)
        
        return result
    
    def _calculate_hash(self, file_path, algorithm='md5'):
        """Calculate file hash."""
        hash_obj = hashlib.md5() if algorithm == 'md5' else hashlib.sha256()
        with open(file_path, 'rb') as f:
            while chunk := f.read(8192):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    
    def _find_differences(self, file1_path, file2_path, max_diffs=100):
        """Find byte differences between files."""
        differences = []
        try:
            with open(file1_path, 'rb') as f1, open(file2_path, 'rb') as f2:
                offset = 0
                while True:
                    byte1 = f1.read(1)
                    byte2 = f2.read(1)
                    
                    if not byte1 and not byte2:
                        break
                    if not byte1 or not byte2:
                        differences.append({
                            'offset': offset,
                            'file1': hex(byte1[0]) if byte1 else 'EOF',
                            'file2': hex(byte2[0]) if byte2 else 'EOF'
                        })
                        break
                    
                    if byte1 != byte2:
                        differences.append({
                            'offset': offset,
                            'file1': hex(byte1[0]),
                            'file2': hex(byte2[0])
                        })
                        if len(differences) >= max_diffs:
                            break
                    
                    offset += 1
        except Exception as e:
            differences.append({'error': str(e)})
        
        return differences

