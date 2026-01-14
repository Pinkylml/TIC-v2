import json
import os

nb_path = '/home/desarrollo03/Documentos/UNIVERSIDAD/TIC/TIC-workspacev2/02_Data_understanding-v2/01_descubrimiento_estructural.ipynb'

print(f"Checking file: {nb_path}")

if not os.path.exists(nb_path):
    print("File does not exist.")
else:
    try:
        with open(nb_path, 'r', encoding='utf-8') as f:
            content = f.read()
            nb = json.loads(content)
        print("JSON is valid.")
        
        # Check basic keys
        if "cells" in nb:
            print(f"Found {len(nb['cells'])} cells.")
        else:
            print("Missing 'cells' key.")
            
        if "metadata" in nb:
            print("Found 'metadata'.")
        else:
            print("Missing 'metadata'.")
            
        if "nbformat" in nb:
            print(f"nbformat: {nb['nbformat']}")
        else:
            print("Missing 'nbformat'.")
            
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error: {e}")
        # Print context around error
        lines = content.splitlines()
        print(f"Error at line {e.lineno}, column {e.colno}")
        if e.lineno <= len(lines):
            print(f"Line content: {lines[e.lineno-1]}")
    except Exception as e:
        print(f"Unexpected error: {e}")
