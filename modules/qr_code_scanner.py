"""
QR Code/Barcode Scanner Module
Scan QR codes and barcodes from images
"""

import os
from PIL import Image


class QRCodeScanner:
    """Scan QR codes and barcodes."""
    
    def scan(self, image_path):
        """
        Scan QR codes and barcodes from image.
        
        Args:
            image_path (str): Path to image file
            
        Returns:
            dict: Scan results
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"File not found: {image_path}")
        
        result = {
            'file_path': image_path,
            'file_name': os.path.basename(image_path),
            'qr_codes': [],
            'barcodes': [],
            'error': None
        }
        
        try:
            # Try using pyzbar if available
            try:
                from pyzbar import pyzbar
                img = Image.open(image_path)
                decoded = pyzbar.decode(img)
                
                for obj in decoded:
                    data = obj.data.decode('utf-8')
                    if obj.type == 'QRCODE':
                        result['qr_codes'].append({
                            'type': 'QR Code',
                            'data': data,
                            'rect': obj.rect
                        })
                    else:
                        result['barcodes'].append({
                            'type': obj.type,
                            'data': data,
                            'rect': obj.rect
                        })
            except ImportError:
                result['error'] = 'pyzbar library not installed. Install with: pip install pyzbar'
            except Exception as e:
                result['error'] = f'Scanning error: {str(e)}'
                
        except Exception as e:
            result['error'] = str(e)
        
        return result

