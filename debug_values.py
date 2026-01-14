import pandas as pd
import numpy as np

def inspect_file(path, name):
    print(f"--- {name} ---")
    try:
        df = pd.read_excel(path)
        
        # Cols matching keywords
        def find_col(k):
            return [c for c in df.columns if k in str(c).lower()]
        
        col_t_trabajo = find_col('4.1.5')
        col_t_busqueda = find_col('4.1.13')
        col_trabaja_act = find_col('4.1 ') # 4.1. ¿Actualmente...?
        
        print("Muestreo 4.1.5 (Tiempo Trabajo):")
        for c in col_t_trabajo:
            print(f"Col: {c}")
            print(df[c].dropna().unique()[:10])
            
        print("\nMuestreo 4.1.13 (Tiempo Busqueda):")
        for c in col_t_busqueda:
            print(f"Col: {c}")
            print(df[c].dropna().unique()[:10])

        cols_skills = [c for c in df.columns if '3.' in str(c)]
        print(f"\nSkills (3.): {len(cols_skills)} encontradas.")
        print(cols_skills[:3])
        
    except Exception as e:
        print(f"Error {e}")

inspect_file('ENCUESTAS/Julio.xlsx', 'JULIO')
inspect_file('ENCUESTAS/Diciembre.xlsx', 'DICIEMBRE')
