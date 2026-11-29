import os
import json
from pipelines.importers.chatgpt_parser import ChatGPTParser
from pipelines.importers.gemini_parser import GeminiParser
from pipelines.importers.deepseek_parser import DeepSeekParser
from pipelines.importers.txt_parser import TXTParser
from core.identity_distiller import IdentityDistiller

class UniversalChatImporter:
    def __init__(self, identity_name: str = "rainman"):
        self.workspace = "/mnt/f/01_Coding/14_AI-Factory"
        self.identity_file = os.path.join(self.workspace, f"data/identities/{identity_name}/identity.json")
        self.parsers = {
            'chatgpt': ChatGPTParser(),
            'gemini': GeminiParser(),
            'deepseek': DeepSeekParser(),
            'txt': TXTParser()
        }
        self.distiller = IdentityDistiller(self.identity_file)

    def run_import(self, source_type: str, file_path: str):
        print(f"[*] Starting import from {source_type}: {file_path}")
        
        parser = self.parsers.get(source_type)
        if not parser:
            print(f"[!] No parser found for {source_type}")
            return
        
        chat_logs = parser.parse(file_path)
        print(f"[*] Parsed {len(chat_logs)} conversations.")
        
        # Distill identity traits
        print("[*] Distilling identity traits...")
        updated_schema = self.distiller.distill(chat_logs)
        print(f"[*] Updated Identity Schema: {json.dumps(updated_schema, indent=2)}")
        
        # Prepare for ChromaDB (Integration Hook)
        print("[*] Creating identity chunks for vector storage...")
        chunks = self.distiller.create_identity_chunks(chat_logs)
        
        # In a real system, we'd call the vector DB ingestor here:
        # self.vector_db.add_documents(chunks)
        print(f"[*] Generated {len(chunks)} identity chunks.")
        print("[+] Import completed successfully.")

if __name__ == "__main__":
    # Example usage / Sample flow
    importer = UniversalChatImporter()
    
    # Mock some data for verification if file doesn't exist
    sample_file = "/mnt/f/01_Coding/14_AI-Factory/sample_chatgpt.json"
    with open(sample_file, 'w', encoding='utf-8') as f:
        json.dump([
            {
                "title": "Rust Programming Help",
                "mapping": {
                    "1": {"message": {"author": {"role": "user"}, "content": {"parts": ["How do I use Traits in Rust?"]}, "create_time": 1700000000}},
                    "2": {"message": {"author": {"role": "assistant"}, "content": {"parts": ["Traits are like interfaces..."]}, "create_time": 1700000005}}
                }
            }
        ], f)
    
    importer.run_import('chatgpt', sample_file)
