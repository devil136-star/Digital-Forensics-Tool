"""
String Searcher Module
Searches for strings and patterns in files
"""

import os
import re
from pathlib import Path


class StringSearcher:
    """Search for strings and patterns in files."""
    
    def search(self, file_path, pattern, use_regex=False, case_sensitive=False, encoding='utf-8'):
        """
        Search for pattern in file.
        
        Args:
            file_path (str): Path to file or directory
            pattern (str): Pattern to search for
            use_regex (bool): Use regex pattern
            case_sensitive (bool): Case sensitive search
            encoding (str): File encoding
            
        Returns:
            list: Search results
        """
        results = []
        
        if os.path.isfile(file_path):
            results.extend(self._search_file(file_path, pattern, use_regex, case_sensitive, encoding))
        elif os.path.isdir(file_path):
            for root, dirs, files in os.walk(file_path):
                for file in files:
                    file_path_full = os.path.join(root, file)
                    try:
                        results.extend(self._search_file(file_path_full, pattern, use_regex, case_sensitive, encoding))
                    except:
                        pass
        
        return results
    
    def _search_file(self, file_path, pattern, use_regex, case_sensitive, encoding):
        """Search in a single file."""
        results = []
        
        try:
            with open(file_path, 'r', encoding=encoding, errors='ignore') as f:
                for line_num, line in enumerate(f, 1):
                    if use_regex:
                        flags = 0 if case_sensitive else re.IGNORECASE
                        matches = re.finditer(pattern, line, flags)
                        for match in matches:
                            results.append({
                                'file': file_path,
                                'line': line_num,
                                'position': match.start(),
                                'match': match.group(),
                                'context': line.strip()[:100]
                            })
                    else:
                        if case_sensitive:
                            if pattern in line:
                                pos = line.find(pattern)
                                results.append({
                                    'file': file_path,
                                    'line': line_num,
                                    'position': pos,
                                    'match': pattern,
                                    'context': line.strip()[:100]
                                })
                        else:
                            if pattern.lower() in line.lower():
                                pos = line.lower().find(pattern.lower())
                                results.append({
                                    'file': file_path,
                                    'line': line_num,
                                    'position': pos,
                                    'match': pattern,
                                    'context': line.strip()[:100]
                                })
        except:
            # Try binary search
            try:
                with open(file_path, 'rb') as f:
                    content = f.read()
                    if not case_sensitive:
                        pattern_bytes = pattern.lower().encode()
                        content_lower = content.lower()
                    else:
                        pattern_bytes = pattern.encode()
                        content_lower = content
                    
                    offset = 0
                    while True:
                        pos = content_lower.find(pattern_bytes, offset)
                        if pos == -1:
                            break
                        results.append({
                            'file': file_path,
                            'line': None,
                            'position': pos,
                            'match': pattern,
                            'context': f'Binary match at offset {pos}'
                        })
                        offset = pos + 1
            except:
                pass
        
        return results
    
    def extract_patterns(self, file_path, pattern_type='all'):
        """
        Extract common patterns from file.
        
        Args:
            file_path (str): Path to file
            pattern_type (str): Type of patterns to extract (email, url, ip, credit_card, all)
            
        Returns:
            dict: Extracted patterns
        """
        patterns = {
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'url': r'https?://[^\s<>"{}|\\^`\[\]]+',
            'ip': r'\b(?:\d{1,3}\.){3}\d{1,3}\b',
            'credit_card': r'\b(?:\d{4}[-\s]?){3}\d{4}\b',
            'phone': r'\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b',
            'ssn': r'\b\d{3}-\d{2}-\d{4}\b',
        }
        
        results = {}
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                
                if pattern_type == 'all':
                    for name, pattern in patterns.items():
                        matches = re.findall(pattern, content, re.IGNORECASE)
                        results[name] = list(set(matches))  # Remove duplicates
                elif pattern_type in patterns:
                    matches = re.findall(patterns[pattern_type], content, re.IGNORECASE)
                    results[pattern_type] = list(set(matches))
        except:
            pass
        
        return results

