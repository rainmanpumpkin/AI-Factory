import argparse
import os
import sys
import json
from universal_importer import UniversalChatImporter
from ingestor import AI_Ingestor

def main():
    parser = argparse.ArgumentParser(description='AI-Factory: The core engine for distilling identity from chat logs.')
    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Import command
    import_parser = subparsers.add_parser('import', help='Import and process chat logs from a file.')
    import_parser.add_argument('file_path', help='Path to the file to import.')
    import_parser.add_argument('--source', '-s', choices=['chatgpt', 'gemini', 'deepseek', 'txt'], help='Source type. If omitted, will try to guess from extension.')
    import_parser.add_argument('--identity', '-i', default='rainman', help='Identity name to update.')

    # Distill command
    distill_parser = subparsers.add_parser('distill', help='Run the distillation process for a specific user ID.')
    distill_parser.add_argument('user_id', help='User ID to distill traits for.')

    # UX Demo command
    subparsers.add_parser('ux-demo', help='Run a demo of the AI-Factory UX.')

    args = parser.parse_args()

    if args.command == 'import':
        file_path = args.file_path
        source = args.source
        identity = args.identity
        
        if not os.path.exists(file_path):
            print(f"Error: File {file_path} does not exist.")
            sys.exit(1)
            
        if not source:
            ext = os.path.splitext(file_path)[1].lower()
            if ext == '.json':
                source = 'chatgpt'
            elif ext == '.txt':
                source = 'txt'
            else:
                print(f"Error: Could not guess source for {file_path}. Please specify with --source.")
                sys.exit(1)
                
        print(f"[*] Importing {file_path} as {source} for identity '{identity}'...")
        importer = UniversalChatImporter(identity_name=identity)
        importer.run_import(source, file_path)

    elif args.command == 'distill':
        user_id = args.user_id
        print(f"[*] Distilling traits for user: {user_id}")
        ingestor = AI_Ingestor()
        identity = ingestor.get_identity(user_id)
        if not identity:
            print(f"[!] No identity found for {user_id}. Registering now...")
            ingestor.register_user(user_id, "")
            identity = ingestor.get_identity(user_id)
        
        print(f"[+] Identity for {user_id}:")
        print(json.dumps(identity, indent=2))

    elif args.command == 'ux-demo':
        print("--- AI-Factory UX Demo ---")
        print("1. Ingesting raw data...")
        print("2. Distilling identity pillars...")
        print("3. Generating behavioral heuristics...")
        print("4. Ready for deployment.")
        print("--------------------------")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
