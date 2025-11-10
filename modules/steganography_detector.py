"""
Steganography Detection Module
Detect hidden data in images
"""

import os
from PIL import Image
import numpy as np


class SteganographyDetector:
    """Detect steganography in images."""
    
    def detect(self, image_path):
        """
        Detect steganography in image.
        
        Args:
            image_path (str): Path to image file
            
        Returns:
            dict: Detection results
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"File not found: {image_path}")
        
        result = {
            'file_path': image_path,
            'file_name': os.path.basename(image_path),
            'lsb_analysis': {},
            'statistical_analysis': {},
            'suspicious': False
        }
        
        try:
            img = Image.open(image_path)
            img_array = np.array(img)
            
            # LSB Analysis
            result['lsb_analysis'] = self._analyze_lsb(img_array)
            
            # Statistical Analysis
            result['statistical_analysis'] = self._statistical_analysis(img_array)
            
            # Determine if suspicious
            if result['lsb_analysis'].get('entropy', 0) > 7.5:
                result['suspicious'] = True
                result['suspicion_reason'] = 'High entropy detected in LSB'
            
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def _analyze_lsb(self, img_array):
        """Analyze Least Significant Bits."""
        try:
            # Extract LSBs
            lsb = img_array & 1
            
            # Calculate entropy
            unique, counts = np.unique(lsb, return_counts=True)
            probabilities = counts / counts.sum()
            entropy = -np.sum(probabilities * np.log2(probabilities + 1e-10))
            
            return {
                'entropy': float(entropy),
                'lsb_pattern': 'Random' if entropy > 7.0 else 'Structured',
                'note': 'High entropy may indicate hidden data'
            }
        except:
            return {'error': 'LSB analysis failed'}
    
    def _statistical_analysis(self, img_array):
        """Statistical analysis of image."""
        try:
            return {
                'mean': float(np.mean(img_array)),
                'std': float(np.std(img_array)),
                'min': int(np.min(img_array)),
                'max': int(np.max(img_array))
            }
        except:
            return {'error': 'Statistical analysis failed'}

