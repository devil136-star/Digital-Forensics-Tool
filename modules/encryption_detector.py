"""
Encryption Detection Module
Detect encrypted files and identify encryption algorithms
"""

import os


class EncryptionDetector:
    """Detect encryption in files."""
    
    def detect(self, file_path):
        """
        Detect encryption in file.
        
        Args:
            file_path (str): Path to file
            
        Returns:
            dict: Detection results
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        result = {
            'file_path': file_path,
            'file_name': os.path.basename(file_path),
            'likely_encrypted': False,
            'encryption_type': 'Unknown',
            'entropy': 0.0,
            'analysis': {}
        }
        
        try:
            with open(file_path, 'rb') as f:
                data = f.read(1024)  # Read first 1KB
            
            # Calculate entropy
            entropy = self._calculate_entropy(data)
            result['entropy'] = entropy
            
            # High entropy (>7.5) suggests encryption
            if entropy > 7.5:
                result['likely_encrypted'] = True
                result['encryption_type'] = 'Possible encryption detected'
            
            # Check for known encryption headers
            result['analysis'] = self._check_encryption_headers(data)
            
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def _calculate_entropy(self, data):
        """Calculate Shannon entropy."""
        if not data:
            return 0
        
        import math
        entropy = 0
        for x in range(256):
            p_x = float(data.count(bytes([x]))) / len(data)
            if p_x > 0:
                entropy += - p_x * math.log2(p_x)
        
        return entropy
    
    def _check_encryption_headers(self, data):
        """Check for known encryption file headers."""
        headers = {
            'PGP': b'-----BEGIN PGP',
            'OpenSSL': b'-----BEGIN',
            'AES': None,  # No standard header
        }
        
        analysis = {}
        for enc_type, header in headers.items():
            if header and data.startswith(header):
                analysis[enc_type] = 'Detected'
            else:
                analysis[enc_type] = 'Not detected'
        
        return analysis

