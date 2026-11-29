import os
import json
import shutil
from pathlib import Path

class AI_Ingestor:
    """
    AI Ingestor: The core engine for the AI Factory.
    Responsible for ingesting raw identity data and manufacturing
    standardized identity profiles for multiple users.
    """
    
    def __init__(self, base_dir="/mnt/f/01_Coding/14_AI-Factory"):
        self.base_dir = Path(base_dir)
        self.data_dir = self.base_dir / "data"
        self.identities_dir = self.data_dir / "identities"
        
        # Ensure directories exist
        self.identities_dir.mkdir(parents=True, exist_ok=True)

    def register_user(self, user_id, raw_data_path):
        """
        Ingest raw data from a user and create a template identity.
        """
        user_path = self.identities_dir / user_id
        user_path.mkdir(exist_ok=True)
        
        # Simulate processing raw data into a structured identity
        # In a real scenario, this would involve RAG or LLM extraction
        structured_identity = {
            "user_id": user_id,
            "status": "initialized",
            "pillars": {
                "philosophical_core": [],
                "professional_identity": [],
                "behavioral_heuristics": [],
                "decision_making_patterns": [],
                "preferences_and_tastes": []
            }
        }
        
        identity_file = user_path / "identity.json"
        with open(identity_file, "w", encoding="utf-8") as f:
            json.dump(structured_identity, f, indent=4)
            
        return f"User {user_id} registered and identity template created at {identity_file}"

    def update_pillar(self, user_id, pillar_name, content):
        """
        Update a specific identity pillar for a user.
        """
        identity_file = self.identities_dir / user_id / "identity.json"
        if not identity_file.exists():
            return f"Error: User {user_id} not found."
            
        with open(identity_file, "r", encoding="utf-8") as f:
            identity = json.load(f)
            
        if pillar_name in identity["pillars"]:
            if isinstance(content, list):
                identity["pillars"][pillar_name].extend(content)
            else:
                identity["pillars"][pillar_name].append(content)
                
            with open(identity_file, "w", encoding="utf-8") as f:
                json.dump(identity, f, indent=4)
            return f"Updated {pillar_name} for user {user_id}."
        else:
            return f"Error: Pillar {pillar_name} does not exist."

    def get_identity(self, user_id):
        """
        Retrieve the full identity profile for a user.
        """
        identity_file = self.identities_dir / user_id / "identity.json"
        if not identity_file.exists():
            return None
        with open(identity_file, "r", encoding="utf-8") as f:
            return json.load(f)

if __name__ == "__main__":
    ingestor = AI_Ingestor()
    # Example usage:
    # print(ingestor.register_user("rainman", "/mnt/f/01_Coding/13_AI-as-Me/data/extracted_identity.json"))
