import json
import os
from typing import List, Dict

class GeminiParser:
    def parse(self, file_path: str) -> List[Dict]:
        """Parses Gemini (Google Takeout) JSON export."""
        if not os.path.exists(file_path):
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        extracted_chats = []
        # Gemini Takeout structure is usually a list of conversations
        for entry in data:
            messages = []
            # Gemini JSON often has 'conversations' or similar key
            # Standard Takeout format varies, but usually:
            # { "conversations": [ { "messages": [ { "content": "...", "author": "..." } ] } ] }
            raw_messages = entry.get('messages', [])
            for msg in raw_messages:
                # In Gemini Takeout, role is often identified by author
                role = 'user' if msg.get('author') == 'USER' else 'assistant'
                content = msg.get('content', '')
                if content:
                    messages.append({
                        'role': role,
                        'text': content,
                        'timestamp': msg.get('timestamp')
                    })
            
            if messages:
                extracted_chats.append({
                    'source': 'gemini',
                    'title': entry.get('title', 'Untitled'),
                    'messages': messages
                })
        return extracted_chats
