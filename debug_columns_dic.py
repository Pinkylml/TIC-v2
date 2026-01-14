import pandas as pd
import os

dic_path = '/home/desarrollo03/Documentos/UNIVERSIDAD/TIC/TIC-workspacev2/ENCUESTAS/Diciembre.xlsx'
outfile = '/home/desarrollo03/Documentos/UNIVERSIDAD/TIC/TIC-workspacev2/cols_dic.txt'

def dump_cols(path):
    if not os.path.exists(path):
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

dump_cols(dic_path)
