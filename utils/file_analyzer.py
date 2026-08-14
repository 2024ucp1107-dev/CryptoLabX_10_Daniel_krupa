"""File Analysis Module - Analyzes text files for cryptanalysis"""

import os
from collections import Counter


class FileAnalyzer:
    """Analyzes text files for character count, word count, line count, and letter frequency."""
    
    def __init__(self):
        """Initialize the FileAnalyzer."""
        pass
    
    def analyze_file(self, filepath):
        """
        Analyze a text file and return statistics.
        
        Args:
            filepath (str): Path to the text file to analyze
            
        Returns:
            dict: Dictionary containing analysis results with keys:
                - total_characters: Total number of characters
                - total_words: Total number of words
                - total_lines: Total number of lines
                - unique_characters: Count of unique characters
                - letter_frequency: List of (letter, count) tuples sorted by frequency (descending)
            Returns None if file cannot be read.
        """
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
            
            if not content:
                return None
            
            # Count characters, words, and lines
            total_characters = len(content)
            total_words = len(content.split())
            total_lines = len(content.split('\n'))
            unique_characters = len(set(content))
            
            # Calculate letter frequency (only alphabetic characters, case-insensitive)
            letters_only = ''.join(c.lower() for c in content if c.isalpha())
            letter_frequency = Counter(letters_only)
            sorted_frequency = letter_frequency.most_common()
            
            return {
                'total_characters': total_characters,
                'total_words': total_words,
                'total_lines': total_lines,
                'unique_characters': unique_characters,
                'letter_frequency': sorted_frequency
            }
        
        except FileNotFoundError:
            print(f"Error: File '{filepath}' not found.")
            return None
        except Exception as e:
            print(f"Error reading file: {str(e)}")
            return None
