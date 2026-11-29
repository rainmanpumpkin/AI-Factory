import os
import json
from pathlib import Path
from ingestor import AI_Ingestor

def bootstrap_rainman():
    ingestor = AI_Ingestor()
    
    # 1. Register Rainman
    print(ingestor.register_user("rainman", "/mnt/f/01_Coding/13_AI-as-Me/data/extracted_identity.json"))
    
    # 2. Sync data from AI-as-Me
    source_path = "/mnt/f/01_Coding/13_AI-as-Me/data/extracted_identity.json"
    with open(source_path, "r", encoding="utf-8") as f:
        source_data = json.load(f)
    
    # Mapping old keys to new schema
    if "behavioral_heuristics" in source_data:
        print(ingestor.update_pillar("rainman", "behavioral_heuristics", source_data["behavioral_heuristics"]))
    
    # Add a philosophical core entry for testing
    print(ingestor.update_pillar("rainman", "philosophical_core", "The machine is an extension of the will, not a replacement for it."))

if __name__ == "__main__":
    bootstrap_rainman()
