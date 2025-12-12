import numpy as np
import pandas as pd
import os

def gen(N,name):
    matrix = np.random.randint(10,300,(N,N)).astype(float)
    np.fill_diagonal(matrix,0)

    os.makedirs("data/scaled",exist_ok=True)
    path=f"data/scaled/{name}.csv"

    pd.DataFrame(matrix).to_csv(path,index=False,header=False)
    print(f"✔ SMALL generada → {path} | N={N}")

# Generar solo las faltantes para small
gen(20,"inst_small_20_generated")
gen(30,"inst_small_30_generated")
gen(35,"inst_small_35_generated")
gen(50,"inst_small_50_generated")

print("\n➡ Agregar a files_to_run.txt:\n")
print("inst_small_20_generated.csv")
print("inst_small_30_generated.csv")
print("inst_small_35_generated.csv")
print("inst_small_50_generated.csv")
