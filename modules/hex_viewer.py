"""
Hex Viewer Module
View and analyze files in hexadecimal format
"""

import os


class HexViewer:
    """View files in hexadecimal format."""
    
    def view(self, file_path, offset=0, length=512):
        """
        View file in hex format.
        
        Args:
            file_path (str): Path to file
            offset (int): Starting offset
            length (int): Number of bytes to display
            
        Returns:
            dict: Hex view data
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        result = {
            'file_path': file_path,
            'file_name': os.path.basename(file_path),
            'file_size': os.path.getsize(file_path),
            'offset': offset,
            'length': length,
            'lines': []
        }
        
        try:
            with open(file_path, 'rb') as f:
                f.seek(offset)
                data = f.read(length)
                
                for i in range(0, len(data), 16):
                    chunk = data[i:i+16]
                    hex_str = ' '.join(f'{b:02x}' for b in chunk)
                    ascii_str = ''.join(chr(b) if 32 <= b < 127 else '.' for b in chunk)
                    
                    result['lines'].append({
                        'offset': offset + i,
                        'hex': hex_str,
                        'ascii': ascii_str,
                        'bytes': list(chunk)
                    })
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def search_hex(self, file_path, hex_pattern):
        """
        Search for hex pattern in file.
        
        Args:
            file_path (str): Path to file
            hex_pattern (str): Hex pattern to search (e.g., "FF D8 FF")
            
        Returns:
            list: List of offsets where pattern found
        """
        pattern_bytes = bytes.fromhex(hex_pattern.replace(' ', '').replace('-', ''))
        offsets = []
        
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
                offset = 0
                while True:
                    pos = content.find(pattern_bytes, offset)
                    if pos == -1:
                        break
                    offsets.append(pos)
                    offset = pos + 1
        except Exception as e:
            pass
        
        return offsets

