"""
Email Analyzer Module
Parse and analyze email files
"""

import os
import email
from email.header import decode_header


class EmailAnalyzer:
    """Analyze email files."""
    
    def analyze(self, email_file_path):
        """
        Analyze email file.
        
        Args:
            email_file_path (str): Path to email file (.eml, .msg)
            
        Returns:
            dict: Email analysis results
        """
        if not os.path.exists(email_file_path):
            raise FileNotFoundError(f"File not found: {email_file_path}")
        
        result = {
            'file_path': email_file_path,
            'file_name': os.path.basename(email_file_path),
            'headers': {},
            'subject': '',
            'from': '',
            'to': '',
            'cc': '',
            'bcc': '',
            'date': '',
            'body': '',
            'attachments': [],
            'links': []
        }
        
        try:
            with open(email_file_path, 'r', encoding='utf-8', errors='ignore') as f:
                msg = email.message_from_file(f)
            
            # Extract headers
            for key, value in msg.items():
                decoded_value = self._decode_header(value)
                result['headers'][key] = decoded_value
            
            # Extract common fields
            result['subject'] = self._decode_header(msg.get('Subject', ''))
            result['from'] = self._decode_header(msg.get('From', ''))
            result['to'] = self._decode_header(msg.get('To', ''))
            result['cc'] = self._decode_header(msg.get('Cc', ''))
            result['bcc'] = self._decode_header(msg.get('Bcc', ''))
            result['date'] = self._decode_header(msg.get('Date', ''))
            
            # Extract body
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    if content_type == 'text/plain':
                        body = part.get_payload(decode=True)
                        if body:
                            result['body'] = body.decode('utf-8', errors='ignore')
                    elif part.get_content_disposition() == 'attachment':
                        filename = part.get_filename()
                        if filename:
                            result['attachments'].append({
                                'filename': self._decode_header(filename),
                                'content_type': content_type,
                                'size': len(part.get_payload(decode=True) or b'')
                            })
            else:
                body = msg.get_payload(decode=True)
                if body:
                    result['body'] = body.decode('utf-8', errors='ignore')
            
            # Extract links from body
            import re
            url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
            result['links'] = re.findall(url_pattern, result['body'])
            
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def _decode_header(self, header):
        """Decode email header."""
        if not header:
            return ''
        decoded_parts = decode_header(header)
        decoded_string = ''
        for part, encoding in decoded_parts:
            if isinstance(part, bytes):
                if encoding:
                    decoded_string += part.decode(encoding, errors='ignore')
                else:
                    decoded_string += part.decode('utf-8', errors='ignore')
            else:
                decoded_string += part
        return decoded_string

