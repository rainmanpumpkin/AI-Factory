import os
from typing import List, Dict
import re

class TXTParser:
    def parse(self, file_path: str) -> List[Dict]:
        """
        Parses raw .txt files into a structured conversation format.
        Assumes standard separators like:
        - [Timestamp] User: Message
        - User: Message
        - Or double newlines separating blocks.
        """
        if not os.path.exists(file_path):
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Heuristic: split by double newlines to find conversation blocks or messages
        # This can be refined based on the specific "standard" the user has in mind.
        # Here we'll look for pattern: [Role]: [Message]
        
        extracted_chats = []
        current_messages = []
        
        # Simple regex for "Name: Message" or "[Timestamp] Name: Message"
        pattern = re.compile(r'(?:\[.*?\]\s*)?(\w+):\s*(.*)', re.IGNORECASE)
        
        lines = content.splitlines()
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            match = pattern.match(line)
            if match:
                role_raw = match.group(1).lower()
                text = match.group(2)
                
                # Map common names to user/assistant
                role = 'user' if role_raw in ['user', 'me', 'human'] else 'assistant'
                
                current_messages.append({
                    'role': role,
                    'text': text,
                    'timestamp': None
                })
        
        if current_messages:
            extracted_chats.append({
                'source': 'txt',
                'title': os.path.basename(file_path),
                'messages': current_messages
            })
            
        return extracted_chats
