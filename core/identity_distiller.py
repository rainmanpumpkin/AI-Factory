import json
import os
from typing import List, Dict

class IdentityDistiller:
    def __init__(self, identity_file: str):
        self.identity_file = identity_file
        self.schema = self._load_schema()

    def _load_schema(self) -> Dict:
        if os.path.exists(self.identity_file):
            with open(self.identity_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "name": "Unknown",
            "heuristics": [],
            "tone_style": [],
            "knowledge_domains": [],
            "research_interests": []
        }

    def distill(self, chat_logs: List[Dict]):
        """
        Analyzes chat logs to extract identity traits.
        In a real scenario, this would call an LLM.
        For this implementation, we simulate extraction based on keyword analysis or 
        structured patterns.
        """
        # Simulated extraction logic
        new_heuristics = set(self.schema.get("heuristics", []))
        new_tone = set(self.schema.get("tone_style", []))
        new_domains = set(self.schema.get("knowledge_domains", []))

        for chat in chat_logs:
            full_text = " ".join([m['text'] for m in chat['messages'] if m['role'] == 'user'])
            
            # Simple simulation: Extracting domains from keywords
            if "python" in full_text.lower() or "rust" in full_text.lower():
                new_domains.add("Programming")
            if "philosophy" in full_text.lower():
                new_domains.add("Philosophy")
            
            # Simulating tone detection
            if "?" in full_text:
                new_tone.add("Inquisitive")
            if "please" in full_text.lower():
                new_tone.add("Polite")

        self.schema["heuristics"] = list(new_heuristics)
        self.schema["tone_style"] = list(new_tone)
        self.schema["knowledge_domains"] = list(new_domains)
        
        self._save_schema()
        return self.schema

    def _save_schema(self):
        os.makedirs(os.path.dirname(self.identity_file), exist_ok=True)
        with open(self.identity_file, 'w', encoding='utf-8') as f:
            json.dump(self.schema, f, indent=4)

    def create_identity_chunks(self, chat_logs: List[Dict]) -> List[Dict]:
        """Converts logs into a format suitable for ChromaDB ingestion."""
        chunks = []
        for chat in chat_logs:
            content = "\n".join([f"{m['role']}: {m['text']}" for m in chat['messages']])
            chunks.append({
                "content": content,
                "metadata": {
                    "source": chat['source'],
                    "title": chat['title'],
                    "type": "chat_history"
                }
            })
        return chunks
