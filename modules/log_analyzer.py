"""
Log Analyzer Module
Parse and analyze log files
"""

import os
import re
from datetime import datetime
from collections import Counter


class LogAnalyzer:
    """Analyze log files."""
    
    def analyze(self, log_file_path):
        """
        Analyze log file.
        
        Args:
            log_file_path (str): Path to log file
            
        Returns:
            dict: Analysis results
        """
        if not os.path.exists(log_file_path):
            raise FileNotFoundError(f"File not found: {log_file_path}")
        
        result = {
            'file_path': log_file_path,
            'file_name': os.path.basename(log_file_path),
            'total_lines': 0,
            'errors': [],
            'warnings': [],
            'info': [],
            'ip_addresses': [],
            'urls': [],
            'timestamps': [],
            'statistics': {}
        }
        
        try:
            with open(log_file_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line_num, line in enumerate(f, 1):
                    result['total_lines'] += 1
                    
                    # Extract errors
                    if re.search(r'\b(?:error|ERROR|Error|exception|Exception|fail|FAIL)\b', line):
                        result['errors'].append({'line': line_num, 'content': line.strip()[:200]})
                    
                    # Extract warnings
                    if re.search(r'\b(?:warn|WARN|warning|WARNING)\b', line):
                        result['warnings'].append({'line': line_num, 'content': line.strip()[:200]})
                    
                    # Extract IP addresses
                    ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
                    ips = re.findall(ip_pattern, line)
                    result['ip_addresses'].extend(ips)
                    
                    # Extract URLs
                    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
                    urls = re.findall(url_pattern, line)
                    result['urls'].extend(urls)
                    
                    # Extract timestamps
                    timestamp_patterns = [
                        r'\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}',
                        r'\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2}:\d{2}',
                    ]
                    for pattern in timestamp_patterns:
                        timestamps = re.findall(pattern, line)
                        result['timestamps'].extend(timestamps)
            
            # Calculate statistics
            result['statistics'] = {
                'error_count': len(result['errors']),
                'warning_count': len(result['warnings']),
                'unique_ips': len(set(result['ip_addresses'])),
                'unique_urls': len(set(result['urls'])),
                'ip_frequency': dict(Counter(result['ip_addresses']).most_common(10))
            }
        except Exception as e:
            result['error'] = str(e)
        
        return result

