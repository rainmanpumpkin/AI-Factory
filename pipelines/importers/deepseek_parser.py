import json
import os
import csv
from typing import List, Dict

class DeepSeekParser:
    def parse(self, file_path: str) -> List[Dict]:
        """Parses DeepSeek export (often CSV or JSON)."""
        if not os.path.exists(file_path):
            return []
        
        if file_path.endswith('.csv'):
            return self._parse_csv(file_path)
        else:
            return self._parse_json(file_path)

    def _parse_json(self, file_path: str) -> List[Dict]:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        extracted_chats = []
        # Assuming DeepSeek JSON is a list of chat objects
        for chat in data:
            messages = []
            for msg in chat.get('messages', []):
                messages.append({
                    'role': msg.get('role'),
                    'text': msg.get('content'),
                    'timestamp': msg.get('created_at')
                })
            if messages:
                extracted_chats.append({
                    'source': 'deepseek',
                    'title': chat.get('title', 'Untitled'),
                    'messages': messages
                })
        return extracted_chats

    def _parse_csv(self, file_path: str) -> List[Dict]:
        extracted_chats = []
        # Simple CSV parser assuming columns: chat_id, title, role, content, created_at
        chats_map = {}
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                cid = row.get('chat_id', 'default')
                if cid not in chats_map:
                    chats_map[cid] = {'title': row.get('title', 'Untitled'), 'messages': []}
                
                chats_map[cid]['messages'].append({
                    'role': row.get('role'),
                    'text': row.get('content'),
                    'timestamp': row.get('created_at')
                })
        
        for cid, chat in chats_map.items():
            extracted_chats.append({
                'source': 'deepseek',
                'title': chat['title'],
                'messages': chat['messages']
            })
        return extracted_chats
