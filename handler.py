# handler.py
# A custom module for handling actions and conversational responses.
import os

class ActionHandler:
    def __init__(self):
        # A simple dictionary to map command phrases to functions.
        # This is the "plugin system" you can easily extend.
        self.commands = {
            "open calculator": self.open_calculator,
            "what's the time": self.get_current_time,
            # Add more commands here
        }

    def handle_input(self, text: str) -> str:
        # Convert the input text to lowercase for easier matching.
        text_lower = text.lower()

        # Check for a specific command
        for command_phrase, action_func in self.commands.items():
            if command_phrase in text_lower:
                # Execute the command and return its response.
                response = action_func()
                return response

        # If no command is found, return the input text itself.
        # The LLM Core will then process this for a conversational response.
        return "conversational"

    # Example command functions
    def open_calculator(self) -> str:
        import subprocess
        # Command to open the calculator on different OS.
        # This is a good example of OS-specific handling.
        try:
            if os.name == 'nt':  # Windows
                subprocess.Popen("calc.exe")
            elif os.name == 'posix': # macOS, Linux
                subprocess.Popen("gnome-calculator" or "kcalc" or "calculator") # Common Linux calculator names
            return "Opening the calculator."
        except FileNotFoundError:
            return "Sorry, I couldn't find the calculator application."
    
    def get_current_time(self) -> str:
        import datetime
        now = datetime.datetime.now()
        current_time = now.strftime("%I:%M %p")
        return f"The current time is {current_time}."