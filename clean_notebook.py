import json

nb_path = '/home/desarrollo03/Documentos/UNIVERSIDAD/TIC/TIC-workspacev2/02_Data_understanding-v2/01_descubrimiento_estructural.ipynb'

try:
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    # Strip outputs and execution_count
    for cell in nb.get('cells', []):
        if cell.get('cell_type') == 'code':
            cell['outputs'] = []
            cell['execution_count'] = None

    with open(nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    
    print("Notebook outputs cleared successfully.")

except Exception as e:
    print(f"Error clearing outputs: {e}")
