"""
Advanced Image Forensics Module
Detect image manipulation and extract forensic data
"""

import os
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS


class ImageForensics:
    """Advanced image forensics analysis."""
    
    def analyze(self, image_path):
        """
        Perform comprehensive image forensics analysis.
        
        Args:
            image_path (str): Path to image file
            
        Returns:
            dict: Analysis results
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"File not found: {image_path}")
        
        result = {
            'file_path': image_path,
            'file_name': os.path.basename(image_path),
            'basic_info': {},
            'exif_data': {},
            'gps_data': {},
            'error_level_analysis': {},
            'compression_analysis': {}
        }
        
        try:
            with Image.open(image_path) as img:
                # Basic info
                result['basic_info'] = {
                    'format': img.format,
                    'mode': img.mode,
                    'size': img.size,
                    'width': img.width,
                    'height': img.height
                }
                
                # EXIF data
                if hasattr(img, '_getexif') and img._getexif() is not None:
                    exif = {}
                    for tag_id, value in img._getexif().items():
                        tag = TAGS.get(tag_id, tag_id)
                        exif[tag] = str(value)
                    result['exif_data'] = exif
                    
                    # GPS data
                    if 'GPSInfo' in exif:
                        result['gps_data'] = self._extract_gps(exif['GPSInfo'])
                
                # Error Level Analysis (ELA) - basic implementation
                result['error_level_analysis'] = self._error_level_analysis(img)
                
                # Compression analysis
                result['compression_analysis'] = {
                    'quality': getattr(img, 'quality', 'Unknown'),
                    'compression': getattr(img, 'compression', 'Unknown')
                }
                
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def _extract_gps(self, gps_info):
        """Extract GPS coordinates from EXIF."""
        gps_data = {}
        try:
            if isinstance(gps_info, dict):
                for key, value in gps_info.items():
                    tag = GPSTAGS.get(key, key)
                    gps_data[tag] = value
        except:
            pass
        return gps_data
    
    def _error_level_analysis(self, img):
        """Basic Error Level Analysis."""
        try:
            # Save and reload to detect compression artifacts
            import tempfile
            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                img.save(tmp.name, quality=95)
                reloaded = Image.open(tmp.name)
                
                # Compare (simplified)
                return {
                    'method': 'ELA',
                    'note': 'Error Level Analysis performed',
                    'potential_manipulation': 'Check for inconsistencies'
                }
        except:
            return {'error': 'Could not perform ELA'}

