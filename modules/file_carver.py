"""
File Carver Module
Recover deleted files from disk images
"""

import os
import struct


class FileCarver:
    """Carve files from disk images."""
    
    # File signatures for carving
    SIGNATURES = {
        'JPEG': (b'\xFF\xD8\xFF', b'\xFF\xD9'),
        'PNG': (b'\x89PNG\r\n\x1a\n', b'\x49\x45\x4E\x44\xAE\x42\x60\x82'),
        'PDF': (b'%PDF', None),
        'ZIP': (b'PK\x03\x04', None),
    }
    
    def carve(self, disk_image_path, file_type='JPEG', output_dir=None):
        """
        Carve files from disk image.
        
        Args:
            disk_image_path (str): Path to disk image
            file_type (str): Type of files to carve
            output_dir (str): Directory to save carved files
            
        Returns:
            dict: Carving results
        """
        if not os.path.exists(disk_image_path):
            raise FileNotFoundError(f"File not found: {disk_image_path}")
        
        if output_dir is None:
            output_dir = os.path.join(os.path.dirname(disk_image_path), 'carved_files')
        
        os.makedirs(output_dir, exist_ok=True)
        
        result = {
            'file_type': file_type,
            'files_carved': 0,
            'output_directory': output_dir,
            'carved_files': []
        }
        
        if file_type not in self.SIGNATURES:
            result['error'] = f'Unsupported file type: {file_type}'
            return result
        
        header, footer = self.SIGNATURES[file_type]
        
        try:
            with open(disk_image_path, 'rb') as f:
                content = f.read()
                offset = 0
                
                while True:
                    # Find header
                    pos = content.find(header, offset)
                    if pos == -1:
                        break
                    
                    # Find footer if specified
                    if footer:
                        end_pos = content.find(footer, pos + len(header))
                        if end_pos == -1:
                            offset = pos + 1
                            continue
                        file_data = content[pos:end_pos + len(footer)]
                    else:
                        # For files without footer, use a maximum size
                        file_data = content[pos:pos + 10 * 1024 * 1024]  # 10MB max
                    
                    # Save carved file
                    filename = f'carved_{file_type.lower()}_{result["files_carved"]}.{file_type.lower()}'
                    file_path = os.path.join(output_dir, filename)
                    
                    with open(file_path, 'wb') as out:
                        out.write(file_data)
                    
                    result['carved_files'].append({
                        'filename': filename,
                        'offset': pos,
                        'size': len(file_data)
                    })
                    result['files_carved'] += 1
                    
                    offset = pos + len(header)
                    
                    if result['files_carved'] >= 100:  # Limit
                        break
        except Exception as e:
            result['error'] = str(e)
        
        return result

