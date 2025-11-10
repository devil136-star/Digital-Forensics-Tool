"""
Browser History Analyzer Module
Extract and analyze browser history
"""

import os
import sqlite3
import json
from datetime import datetime, timedelta


class BrowserHistoryAnalyzer:
    """Analyze browser history."""
    
    def analyze_chrome(self, history_path=None):
        """
        Analyze Chrome browser history.
        
        Args:
            history_path (str): Path to Chrome history file
            
        Returns:
            list: History entries
        """
        if history_path is None:
            # Default Chrome history location
            if os.name == 'nt':  # Windows
                history_path = os.path.expanduser(
                    r'~\AppData\Local\Google\Chrome\User Data\Default\History'
                )
            else:  # Linux/Mac
                history_path = os.path.expanduser('~/.config/google-chrome/Default/History')
        
        if not os.path.exists(history_path):
            return {'error': f'Chrome history not found at: {history_path}'}
        
        results = []
        try:
            # Copy database to avoid lock issues
            import shutil
            temp_db = history_path + '.temp'
            shutil.copy2(history_path, temp_db)
            
            conn = sqlite3.connect(temp_db)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT url, title, visit_count, last_visit_time
                FROM urls
                ORDER BY last_visit_time DESC
                LIMIT 1000
            """)
            
            for row in cursor.fetchall():
                url, title, visit_count, last_visit_time = row
                # Chrome timestamps are in microseconds since 1601-01-01
                timestamp = datetime(1601, 1, 1) + timedelta(microseconds=last_visit_time)
                
                results.append({
                    'url': url,
                    'title': title,
                    'visit_count': visit_count,
                    'last_visit': timestamp.strftime('%Y-%m-%d %H:%M:%S')
                })
            
            conn.close()
            os.remove(temp_db)
        except Exception as e:
            return {'error': str(e)}
        
        return results
    
    def analyze_firefox(self, profile_path=None):
        """
        Analyze Firefox browser history.
        
        Args:
            profile_path (str): Path to Firefox profile
            
        Returns:
            list: History entries
        """
        if profile_path is None:
            if os.name == 'nt':  # Windows
                profile_path = os.path.expanduser(
                    r'~\AppData\Roaming\Mozilla\Firefox\Profiles'
                )
            else:  # Linux/Mac
                profile_path = os.path.expanduser('~/.mozilla/firefox')
        
        # Find default profile
        if os.path.isdir(profile_path):
            for item in os.listdir(profile_path):
                if item.endswith('.default') or item.endswith('.default-release'):
                    profile_path = os.path.join(profile_path, item)
                    break
        
        history_path = os.path.join(profile_path, 'places.sqlite')
        
        if not os.path.exists(history_path):
            return {'error': f'Firefox history not found at: {history_path}'}
        
        results = []
        try:
            conn = sqlite3.connect(history_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT url, title, visit_count, last_visit_date
                FROM moz_places
                ORDER BY last_visit_date DESC
                LIMIT 1000
            """)
            
            for row in cursor.fetchall():
                url, title, visit_count, last_visit_date = row
                # Firefox timestamps are in microseconds since 1970-01-01
                if last_visit_date:
                    timestamp = datetime.fromtimestamp(last_visit_date / 1000000)
                    results.append({
                        'url': url,
                        'title': title,
                        'visit_count': visit_count,
                        'last_visit': timestamp.strftime('%Y-%m-%d %H:%M:%S')
                    })
            
            conn.close()
        except Exception as e:
            return {'error': str(e)}
        
        return results

