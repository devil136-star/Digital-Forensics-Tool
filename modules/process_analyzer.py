"""
Process Analyzer Module
Analyze running processes
"""

import os
import psutil


class ProcessAnalyzer:
    """Analyze system processes."""
    
    def analyze(self):
        """
        Analyze running processes.
        
        Returns:
            dict: Process analysis results
        """
        result = {
            'processes': [],
            'statistics': {}
        }
        
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'username', 'memory_info', 'cpu_percent', 'create_time']):
                try:
                    proc_info = proc.info
                    processes.append({
                        'pid': proc_info['pid'],
                        'name': proc_info['name'],
                        'username': proc_info['username'],
                        'memory_mb': proc_info['memory_info'].rss / 1024 / 1024 if proc_info['memory_info'] else 0,
                        'cpu_percent': proc_info['cpu_percent'],
                        'create_time': proc_info['create_time']
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            result['processes'] = sorted(processes, key=lambda x: x['memory_mb'], reverse=True)[:50]
            result['statistics'] = {
                'total_processes': len(processes),
                'total_memory_mb': sum(p['memory_mb'] for p in result['processes'])
            }
        except ImportError:
            result['error'] = 'psutil library not installed. Install with: pip install psutil'
        except Exception as e:
            result['error'] = str(e)
        
        return result

