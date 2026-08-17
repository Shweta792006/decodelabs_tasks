'''
memory.py 

This file maintains chat conversation history.
 
'''

class ChatMemory:

    def __init__(self):
        self.history = []
        self.max_messages = 10


    def _trim_history(self):
        """
        Keeps only latest messages in conversation.
        """

        if len(self.history) > self.max_messages:
            self.history = self.history[-self.max_messages:]


    def add_user_message(self, message):
        """
        Adds the user message to the conversation history.
        """

        self.history.append(
            {
                'role': 'user',
                'content': message
            }
        )

        self._trim_history()


    def add_ai_message(self, message):
        """
        Adds the AI message to the conversation history.
        """

        self.history.append(
            {
                'role': 'assistant',
                'content': message
            }
        )

        self._trim_history()


    def get_history(self):
        """
        Returns the complete history.
        """

        return self.history


    def clear_memory(self):
        """
        Clears conversation history.
        """

        self.history = []