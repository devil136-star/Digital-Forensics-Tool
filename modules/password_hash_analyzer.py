"""
Password Hash Analyzer Module
Identify and analyze password hashes
"""

import re
import hashlib


class PasswordHashAnalyzer:
    """Analyze password hashes."""
    
    # Hash patterns
    HASH_PATTERNS = {
        'MD5': r'^[a-fA-F0-9]{32}$',
        'SHA1': r'^[a-fA-F0-9]{40}$',
        'SHA256': r'^[a-fA-F0-9]{64}$',
        'SHA512': r'^[a-fA-F0-9]{128}$',
        'bcrypt': r'^\$2[aby]?\$\d{1,2}\$[./A-Za-z0-9]{53}$',
        'NTLM': r'^[a-fA-F0-9]{32}$',
        'LM': r'^[a-fA-F0-9]{32}$',
    }
    
    def identify(self, hash_string):
        """
        Identify hash type.
        
        Args:
            hash_string (str): Hash string to identify
            
        Returns:
            dict: Identification results
        """
        hash_string = hash_string.strip()
        result = {
            'hash': hash_string,
            'detected_type': 'Unknown',
            'possible_types': [],
            'length': len(hash_string)
        }
        
        for hash_type, pattern in self.HASH_PATTERNS.items():
            if re.match(pattern, hash_string):
                result['possible_types'].append(hash_type)
                if result['detected_type'] == 'Unknown':
                    result['detected_type'] = hash_type
        
        return result
    
    def crack_dictionary(self, hash_string, wordlist_path=None):
        """
        Attempt dictionary attack on hash.
        
        Args:
            hash_string (str): Hash to crack
            wordlist_path (str): Path to wordlist file
            
        Returns:
            dict: Cracking results
        """
        result = {
            'hash': hash_string,
            'cracked': False,
            'password': None,
            'attempts': 0
        }
        
        if wordlist_path and os.path.exists(wordlist_path):
            hash_info = self.identify(hash_string)
            hash_type = hash_info['detected_type']
            
            try:
                with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        password = line.strip()
                        result['attempts'] += 1
                        
                        # Try different hash algorithms
                        test_hash = None
                        if hash_type == 'MD5':
                            test_hash = hashlib.md5(password.encode()).hexdigest()
                        elif hash_type == 'SHA1':
                            test_hash = hashlib.sha1(password.encode()).hexdigest()
                        elif hash_type == 'SHA256':
                            test_hash = hashlib.sha256(password.encode()).hexdigest()
                        elif hash_type == 'SHA512':
                            test_hash = hashlib.sha512(password.encode()).hexdigest()
                        
                        if test_hash and test_hash.lower() == hash_string.lower():
                            result['cracked'] = True
                            result['password'] = password
                            break
                        
                        if result['attempts'] >= 10000:  # Limit attempts
                            break
            except Exception as e:
                result['error'] = str(e)
        else:
            result['note'] = 'Wordlist file required for dictionary attack'
        
        return result

