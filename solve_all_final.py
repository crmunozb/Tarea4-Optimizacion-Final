import os
import pandas as pd
import numpy as np

from solve_mtz_gurobi import solve_MTZ
from solve_gg_gurobi import solve_GG
from solve_mtz_cplex import solve_MTZ_CPLEX
from solve_gg_cplex import solve_GG_CPLEX

# ====================== CONFIG ======================
BASE = "data/scaled"
RESULT_DIR = "results"
FILES_LIST = "files_to_run.txt"   # Lista manual de instancias a correr

os.makedirs(RESULT_DIR, exist_ok=True)
TIME_LIMIT = 3600   # 1 hora por modelo/solver


# ===================== LOADER =====================
def load_instance_from_csv(path):
    """
    Lee una instancia ATSP desde CSV y devuelve:
    - n: número de nodos
    - matrix: matriz de distancias (numpy array)
    """
    df = pd.read_csv(path, header=None)
    matrix = df.values
    n = matrix.shape[0]
    return n, matrix


# ===================== CARGAR LISTA =====================
files_to_run = []
with open(FILES_LIST, "r") as f:
    for line in f:
        name = line.strip()
        if name.endswith(".csv"):
            files_to_run.append(name)

print("\n==========================================")
print(" Ejecutando Benchmark desde files_to_run.txt")
for x in files_to_run:
    print(" •", x)
print("==========================================")

if len(files_to_run) != 10:
    print(f"\n⚠ ADVERTENCIA: Se cargaron {len(files_to_run)} instancias, la tarea exige 10.\n")


results = []


# ======================== BENCHMARK =========================
for file in files_to_run:

    path = os.path.join(BASE, file)

    try:
        n, matrix = load_instance_from_csv(path)
    except Exception as e:
        print(f"❌ Error leyendo {file} → {e}")
        continue

    print("\n---------------------------------------------")
    print(f" Resolviendo {file} | N={n}")
    print("---------------------------------------------")

    row = {"Instancia": file, "N": n}

    # ===== GUROBI MTZ =====
    try:
        print("[GUROBI][MTZ]", end=" ")
        r = solve_MTZ(matrix, timelimit=TIME_LIMIT)
        print(f"OK {r['time']:.2f}s | Gap={r['gap']:.3f}%")
        row.update({
            "MTZ_GU_time": r["time"], "MTZ_GU_gap": r["gap"], "MTZ_GU_obj": r["objective"],
            "MTZ_GU_vars": r["vars"], "MTZ_GU_constrs": r["constrs"]
        })
    except Exception as e:
        print("ERROR", e)
        row.update({"MTZ_GU_time": TIME_LIMIT, "MTZ_GU_gap": 100, "MTZ_GU_obj": None})

    # ===== GUROBI GG =====
    try:
        print("[GUROBI][GG ]", end=" ")
        r = solve_GG(matrix, timelimit=TIME_LIMIT)
        print(f"OK {r['time']:.2f}s | Gap={r['gap']:.3f}%")
        row.update({
            "GG_GU_time": r["time"], "GG_GU_gap": r["gap"], "GG_GU_obj": r["objective"],
            "GG_GU_vars": r["vars"], "GG_GU_constrs": r["constrs"]
        })
    except Exception as e:
        print("ERROR", e)
        row.update({"GG_GU_time": TIME_LIMIT, "GG_GU_gap": 100, "GG_GU_obj": None})

    # ===== CPLEX MTZ =====
    try:
        print("[CPLEX][MTZ]", end=" ")
        r = solve_MTZ_CPLEX(matrix, timelimit=TIME_LIMIT)
        print(f"OK {r['time']:.2f}s | Gap={r['gap']:.3f}%")
        row.update({
            "MTZ_CP_time": r["time"], "MTZ_CP_gap": r["gap"], "MTZ_CP_obj": r["objective"],
            "MTZ_CP_vars": r["vars"], "MTZ_CP_constrs": r["constrs"]
        })
    except Exception as e:
        print("ERROR", e)
        row.update({"MTZ_CP_time": TIME_LIMIT, "MTZ_CP_gap": 100, "MTZ_CP_obj": None})

    # ===== CPLEX GG =====
    try:
        print("[CPLEX][GG ]", end=" ")
        r = solve_GG_CPLEX(matrix, timelimit=TIME_LIMIT)
        print(f"OK {r['time']:.2f}s | Gap={r['gap']:.3f}%")
        row.update({
            "GG_CP_time": r["time"], "GG_CP_gap": r["gap"], "GG_CP_obj": r["objective"],
            "GG_CP_vars": r["vars"], "GG_CP_constrs": r["constrs"]
        })
    except Exception as e:
        print("ERROR", e)
        row.update({"GG_CP_time": TIME_LIMIT, "GG_CP_gap": 100, "GG_CP_obj": None})

    results.append(row)
    pd.DataFrame(results).to_csv(f"{RESULT_DIR}/PROGRESS.csv", index=False)


# ============== EXPORT FINAL ==============
df = pd.DataFrame(results)

order = [
    "Instancia", "N",
    "MTZ_GU_vars", "MTZ_GU_constrs", "MTZ_GU_time", "MTZ_GU_gap", "MTZ_GU_obj",
    "GG_GU_vars", "GG_GU_constrs", "GG_GU_time", "GG_GU_gap", "GG_GU_obj",
    "MTZ_CP_vars", "MTZ_CP_constrs", "MTZ_CP_time", "MTZ_CP_gap", "MTZ_CP_obj",
    "GG_CP_vars", "GG_CP_constrs", "GG_CP_time", "GG_CP_gap", "GG_CP_obj"
]

df = df[[c for c in order if c in df.columns]]
df.to_csv(f"{RESULT_DIR}/INFORME_FINAL_FULL.csv", index=False)

print("\n=============== RESULTADO FINAL ===============")
print(df.to_string(index=False))
print("===============================================")
print("Guardado en → results/INFORME_FINAL_FULL.csv\n")
