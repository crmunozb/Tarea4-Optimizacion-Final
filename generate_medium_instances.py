import numpy as np
import pandas as pd
import os

def generar_instancia(N, name):
    matrix = np.random.randint(10, 300, size=(N,N)).astype(float)
    np.fill_diagonal(matrix, 0)

    os.makedirs("data/scaled", exist_ok=True)
    path = f"data/scaled/{name}.csv"
    pd.DataFrame(matrix).to_csv(path, index=False, header=False)

    print(f"✔ Instancia generada → {path}  |  N={N}")

# ======= medianas ========
generar_instancia(60, "inst_medium_60_generated")
generar_instancia(90, "inst_medium_90_generated")
generar_instancia(120, "inst_medium_120_generated")

print("\nAGREGAR A files_to_run.txt:")
print("inst_medium_60_generated.csv")
print("inst_medium_90_generated.csv")
print("inst_medium_120_generated.csv")
