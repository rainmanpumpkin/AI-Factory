import json
import os
from typing import List, Dict

class ChatGPTParser:
    def parse(self, file_path: str) -> List[Dict]:
        """Parses ChatGPT conversation.json export."""
        if not os.path.exists(file_path):
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        extracted_chats = []
        for conversation in data:
            title = conversation.get('title', 'Untitled')
            messages = []
            mapping = conversation.get('mapping', {})
            
            # Sort messages by creation time if available
            for node_id in mapping:
                node = mapping[node_id]
                message = node.get('message')
                if message and message.get('author', {}).get('role') in ['user', 'assistant']:
                    content_parts = message.get('content', {}).get('parts', [])
                    text = "".join([p for p in content_parts if isinstance(p, str)])
                    if text:
                        messages.append({
                            'role': message['author']['role'],
                            'text': text,
                            'timestamp': message.get('create_time')
                        })
            
            if messages:
                extracted_chats.append({
                    'source': 'chatgpt',
                    'title': title,
                    'messages': messages
                })
        return extracted_chats
