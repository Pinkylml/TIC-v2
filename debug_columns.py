import pandas as pd
import os

jul_path = '/home/desarrollo03/Documentos/UNIVERSIDAD/TIC/TIC-workspacev2/ENCUESTAS/Julio.xlsx'

outfile = '/home/desarrollo03/Documentos/UNIVERSIDAD/TIC/TIC-workspacev2/cols_list.txt'

def dump_cols(path):
    if not os.path.exists(path):
        with open(outfile, 'w') as f:
            f.write("File not found.")
        return
    try:
        df = pd.read_excel(path)
        cols = df.columns.tolist()
        with open(outfile, 'w') as f:
            for i, c in enumerate(cols):
                f.write(f"{i}: {c}\n")
    except Exception as e:
        with open(outfile, 'w') as f:
            f.write(f"Error: {e}")

dump_cols(jul_path)
