import numpy as np
import pandas as pd
import os

def gen(N,name):
    matrix = np.random.randint(10,300,(N,N)).astype(float)
    np.fill_diagonal(matrix,0)

    os.makedirs("data/scaled",exist_ok=True)
    path = f"data/scaled/{name}.csv"
    pd.DataFrame(matrix).to_csv(path,index=False,header=False)

    print(f"✔ Instancia GRANDE generada → {path} | N={N}")

# ======= grandes =========
gen(200,"inst_large_200_generated")
gen(300,"inst_large_300_generated")
gen(400,"inst_large_400_generated")

print("\nAGREGAR A files_to_run.txt:")
print("inst_large_200_generated.csv")
print("inst_large_300_generated.csv")
print("inst_large_400_generated.csv")
