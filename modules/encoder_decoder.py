"""
Encoder/Decoder Module
Base64, Hex, URL encoding/decoding utilities
"""

import base64
import binascii
import urllib.parse


class EncoderDecoder:
    """Encode and decode various formats."""
    
    def encode_base64(self, text):
        """Encode text to Base64."""
        try:
            if isinstance(text, str):
                return base64.b64encode(text.encode('utf-8')).decode('utf-8')
            return base64.b64encode(text).decode('utf-8')
        except Exception as e:
            return f"Error: {str(e)}"
    
    def decode_base64(self, text):
        """Decode Base64 to text."""
        try:
            decoded = base64.b64decode(text)
            try:
                return decoded.decode('utf-8')
            except:
                return decoded.hex()
        except Exception as e:
            return f"Error: {str(e)}"
    
    def encode_hex(self, text):
        """Encode text to hexadecimal."""
        try:
            if isinstance(text, str):
                return text.encode('utf-8').hex()
            return text.hex()
        except Exception as e:
            return f"Error: {str(e)}"
    
    def decode_hex(self, hex_string):
        """Decode hexadecimal to text."""
        try:
            decoded = bytes.fromhex(hex_string.replace(' ', '').replace('-', ''))
            try:
                return decoded.decode('utf-8')
            except:
                return str(decoded)
        except Exception as e:
            return f"Error: {str(e)}"
    
    def encode_url(self, text):
        """URL encode text."""
        try:
            return urllib.parse.quote(text, safe='')
        except Exception as e:
            return f"Error: {str(e)}"
    
    def decode_url(self, text):
        """URL decode text."""
        try:
            return urllib.parse.unquote(text)
        except Exception as e:
            return f"Error: {str(e)}"
    
    def encode_html(self, text):
        """HTML encode text."""
        try:
            return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&#39;')
        except Exception as e:
            return f"Error: {str(e)}"
    
    def decode_html(self, text):
        """HTML decode text."""
        try:
            return text.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"').replace('&#39;', "'")
        except Exception as e:
            return f"Error: {str(e)}"

