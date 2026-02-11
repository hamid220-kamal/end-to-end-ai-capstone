import os
import webbrowser
import datetime
import subprocess

class CommandExecutor:
    def execute(self, intent, params=None):
        """Executes the command based on intent."""
        response = ""
        
        try:
            if intent == 'OPEN_APP':
                if 'calculator' in params:
                    subprocess.Popen('calc.exe')
                    response = "Opening Calculator."
                elif 'notepad' in params:
                    subprocess.Popen('notepad.exe')
                    response = "Opening Notepad."
                elif any(x in params for x in ['browser', 'chrome', 'google', 'edge']):
                    webbrowser.open('http://google.com')
                    response = "Opening Web Browser."
                else:
                    response = f"I'm not sure how to open {params} yet. Try 'calculator', 'notepad', or 'browser'."

            elif intent == 'SEARCH_WEB':
                url = f"https://www.google.com/search?q={params}"
                webbrowser.open(url)
                response = f"Searching Google for '{params}'."

            elif intent == 'GET_TIME':
                now = datetime.datetime.now().strftime("%H:%M:%S")
                response = f"The time is {now}."

            elif intent == 'GET_DATE':
                today = datetime.date.today().strftime("%Y-%m-%d")
                response = f"Today's date is {today}."

            elif intent == 'GREETING':
                response = "Hello! I am your AI assistant. How can I help you?"

            elif intent == 'EXIT':
                response = "Goodbye!"
            
            else:
                response = "I didn't understand that command."
                
        except Exception as e:
            response = f"Error executing command: {str(e)}"

        return response
