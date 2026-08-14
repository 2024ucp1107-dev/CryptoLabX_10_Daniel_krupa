"""CryptoLabX - Main application entry point and CLI menu"""

import os
import sys
from utils.logger import Logger
from utils.file_analyzer import FileAnalyzer

# Initialize logger
logger = Logger()
analyzer = FileAnalyzer()

def display_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("         Welcome to CryptoLabX - Week 1 Toolkit")
    print("="*60)
    print("\nMain Menu:")
    print("1. Encrypt       - Coming Soon")
    print("2. Decrypt       - Coming Soon")
    print("3. Attack        - Coming Soon")
    print("4. Analyze       - Analyze text files from datasets")
    print("5. Exit          - Exit the application")
    print("="*60)

def handle_analyze():
    """Handle file analysis option."""
    print("\n--- File Analysis Module ---")
    
    # List available files in datasets folder
    datasets_path = os.path.join(os.path.dirname(__file__), "datasets")
    
    if not os.path.exists(datasets_path):
        print("Error: datasets folder not found.")
        logger.log("ANALYZE", "FAILED - datasets folder not found")
        return
    
    files = [f for f in os.listdir(datasets_path) if f.endswith('.txt')]
    
    if not files:
        print("No text files found in datasets folder.")
        logger.log("ANALYZE", "FAILED - no files found")
        return
    
    print(f"\nFound {len(files)} text file(s):")
    for i, filename in enumerate(files, 1):
        print(f"  {i}. {filename}")
    
    try:
        choice = int(input("\nSelect file number (or 0 to cancel): "))
        if choice == 0:
            print("Cancelled.")
            return
        if 1 <= choice <= len(files):
            selected_file = files[choice - 1]
            filepath = os.path.join(datasets_path, selected_file)
            
            # Perform analysis
            results = analyzer.analyze_file(filepath)
            
            if results:
                print(f"\n--- Analysis Results for '{selected_file}' ---")
                print(f"Total Characters:  {results['total_characters']}")
                print(f"Total Words:       {results['total_words']}")
                print(f"Total Lines:       {results['total_lines']}")
                print(f"Unique Characters: {results['unique_characters']}")
                print(f"\nLetter Frequency (Top 10):")
                for idx, (letter, freq) in enumerate(results['letter_frequency'][:10], 1):
                    percentage = (freq / results['total_characters']) * 100 if results['total_characters'] > 0 else 0
                    print(f"  {idx:2d}. '{letter}': {freq:4d} ({percentage:5.2f}%)")
                
                logger.log("ANALYZE", f"SUCCESS - analyzed {selected_file}")
            else:
                print("Error analyzing file.")
                logger.log("ANALYZE", "FAILED - file analysis error")
        else:
            print("Invalid selection.")
            logger.log("ANALYZE", "FAILED - invalid selection")
    except ValueError:
        print("Invalid input. Please enter a number.")
        logger.log("ANALYZE", "FAILED - invalid input")

def main():
    """Main application loop."""
    print("\nInitializing CryptoLabX Toolkit...")
    logger.log("STARTUP", "Application started")
    
    while True:
        try:
            display_menu()
            choice = input("\nSelect an option (1-5): ").strip()
            
            if choice == '1':
                print("\n[Encrypt] - Coming Soon")
                logger.log("ENCRYPT", "Selected")
            elif choice == '2':
                print("\n[Decrypt] - Coming Soon")
                logger.log("DECRYPT", "Selected")
            elif choice == '3':
                print("\n[Attack] - Coming Soon")
                logger.log("ATTACK", "Selected")
            elif choice == '4':
                handle_analyze()
                logger.log("ANALYZE", "Completed")
            elif choice == '5':
                print("\nThank you for using CryptoLabX. Goodbye!")
                logger.log("EXIT", "Application closed normally")
                break
            else:
                print("Invalid option. Please select 1-5.")
                logger.log("INVALID", f"Invalid menu option: {choice}")
        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user.")
            logger.log("INTERRUPT", "Application interrupted")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            logger.log("ERROR", f"Exception: {str(e)}")

if __name__ == "__main__":
    main()
