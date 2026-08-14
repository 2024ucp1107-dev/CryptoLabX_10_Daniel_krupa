"""Logger Module - Logs application events and user actions"""

import os
from datetime import datetime


class Logger:
    """Logs application events with timestamp and action details."""
    
    def __init__(self):
        """Initialize the Logger and create logs directory if needed."""
        self.logs_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
        self.log_file = os.path.join(self.logs_dir, 'cryptolabx.log')
        
        # Create logs directory if it doesn't exist
        if not os.path.exists(self.logs_dir):
            os.makedirs(self.logs_dir)
    
    def log(self, action, details=""):
        """
        Log an action with timestamp.
        
        Args:
            action (str): The action being logged (e.g., 'MENU', 'ANALYZE', 'EXIT')
            details (str): Optional details about the action
        """
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            message = f"[{timestamp}] ACTION: {action}"
            if details:
                message += f" | DETAILS: {details}"
            
            # Append to log file
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(message + '\n')
        
        except Exception as e:
            print(f"Warning: Could not write to log file: {str(e)}")
    
    def get_log_path(self):
        """
        Get the path to the log file.
        
        Returns:
            str: Path to the log file
        """
        return self.log_file
