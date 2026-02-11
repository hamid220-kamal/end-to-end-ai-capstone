import re

class DialogManager:
    def __init__(self):
        self.rules = [
            (r'open (.*)', 'OPEN_APP'),
            (r'search (.*)', 'SEARCH_WEB'),
            (r'who is (.*)', 'SEARCH_WEB'),
            (r'what is (.*)', 'SEARCH_WEB'),
            (r'time', 'GET_TIME'),
            (r'date', 'GET_DATE'),
            (r'hello|hi', 'GREETING'),
            (r'exit|quit', 'EXIT')
        ]

    def process_input(self, text):
        """
        Parses the user text and returns an intent and parameters.
        Returns: (intent, params)
        """
        text = text.lower().strip()
        
        for pattern, intent in self.rules:
            match = re.search(pattern, text)
            if match:
                params = match.groups()
                return intent, params[0] if params else None
        
        return 'UNKNOWN', None
