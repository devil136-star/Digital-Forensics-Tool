"""
Network Packet Analyzer Module
Analyze network packet capture files
"""

import os


class PacketAnalyzer:
    """Analyze network packet files."""
    
    def analyze(self, pcap_file_path):
        """
        Analyze PCAP file.
        
        Args:
            pcap_file_path (str): Path to PCAP file
            
        Returns:
            dict: Analysis results
        """
        if not os.path.exists(pcap_file_path):
            raise FileNotFoundError(f"File not found: {pcap_file_path}")
        
        result = {
            'file_path': pcap_file_path,
            'file_name': os.path.basename(pcap_file_path),
            'packets': [],
            'statistics': {},
            'note': 'Full packet analysis requires scapy library'
        }
        
        try:
            # Try using scapy if available
            try:
                from scapy.all import rdpcap
                packets = rdpcap(pcap_file_path)
                
                result['statistics'] = {
                    'total_packets': len(packets),
                    'protocols': {}
                }
                
                for packet in packets[:100]:  # Limit to first 100
                    if hasattr(packet, 'summary'):
                        result['packets'].append({
                            'summary': packet.summary(),
                            'protocol': packet.name if hasattr(packet, 'name') else 'Unknown'
                        })
                        
                        protocol = packet.name if hasattr(packet, 'name') else 'Unknown'
                        result['statistics']['protocols'][protocol] = \
                            result['statistics']['protocols'].get(protocol, 0) + 1
            except ImportError:
                result['error'] = 'scapy library not installed. Install with: pip install scapy'
            except Exception as e:
                result['error'] = f'Analysis error: {str(e)}'
                
        except Exception as e:
            result['error'] = str(e)
        
        return result

