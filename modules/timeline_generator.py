"""
Timeline Generator Module
Generates timelines of file access and modification events
"""

import os
from datetime import datetime
from pathlib import Path


class TimelineGenerator:
    """Generate timelines of file access and modification events."""
    
    def __init__(self):
        """Initialize the timeline generator."""
        pass
    
    def generate(self, directory_path, include_subdirs=True, sort_by='modified'):
        """
        Generate a timeline of file events in a directory.
        
        Args:
            directory_path (str): Path to the directory
            include_subdirs (bool): Whether to include subdirectories
            sort_by (str): Sort by 'modified', 'accessed', or 'created'
            
        Returns:
            list: List of formatted timeline entries
        """
        if not os.path.exists(directory_path):
            raise FileNotFoundError(f"Directory not found: {directory_path}")
        
        if not os.path.isdir(directory_path):
            raise ValueError(f"Path is not a directory: {directory_path}")
        
        timeline_entries = []
        
        # Walk through directory
        if include_subdirs:
            for root, dirs, files in os.walk(directory_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    entry = self._create_timeline_entry(file_path, sort_by)
                    if entry:
                        timeline_entries.append(entry)
        else:
            for item in os.listdir(directory_path):
                item_path = os.path.join(directory_path, item)
                if os.path.isfile(item_path):
                    entry = self._create_timeline_entry(item_path, sort_by)
                    if entry:
                        timeline_entries.append(entry)
        
        # Sort entries
        timeline_entries.sort(key=lambda x: x.split(' | ')[0])
        
        return timeline_entries
    
    def _create_timeline_entry(self, file_path, sort_by):
        """
        Create a timeline entry for a file.
        
        Args:
            file_path (str): Path to the file
            sort_by (str): Which timestamp to use for sorting
            
        Returns:
            str: Formatted timeline entry
        """
        try:
            stat = os.stat(file_path)
            
            created = datetime.fromtimestamp(stat.st_ctime)
            modified = datetime.fromtimestamp(stat.st_mtime)
            accessed = datetime.fromtimestamp(stat.st_atime)
            
            # Determine sort timestamp
            if sort_by == 'created':
                sort_timestamp = created
            elif sort_by == 'accessed':
                sort_timestamp = accessed
            else:  # modified
                sort_timestamp = modified
            
            # Format entry
            file_name = os.path.basename(file_path)
            file_size = stat.st_size
            relative_path = file_path
            
            # Format: [Sort Timestamp] | Created | Modified | Accessed | Size | File Name | Path
            entry = (
                f"{sort_timestamp.strftime('%Y-%m-%d %H:%M:%S')} | "
                f"Created: {created.strftime('%Y-%m-%d %H:%M:%S')} | "
                f"Modified: {modified.strftime('%Y-%m-%d %H:%M:%S')} | "
                f"Accessed: {accessed.strftime('%Y-%m-%d %H:%M:%S')} | "
                f"Size: {file_size} bytes | "
                f"File: {file_name} | "
                f"Path: {relative_path}"
            )
            
            return entry
        except (OSError, PermissionError) as e:
            # Skip files that can't be accessed
            return None

