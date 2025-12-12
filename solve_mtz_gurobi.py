import gurobipy as gp
from gurobipy import GRB
import time

def read_atsp(path):
    matrix=[]
    read=False
    with open(path,"r") as f:
        for line in f:
            line=line.strip()
            if not line or line.startswith("#"):
                continue
            if "EDGE_WEIGHT_SECTION" in line:
                read=True
                continue
            if read:
                if "EOF" in line:
                    break
                matrix.append([float(x) for x in line.split()])
    return matrix


def solve_MTZ(matrix, timelimit=3600):
    n=len(matrix)
    m=gp.Model("ATSP_MTZ_Opt")

    m.Params.OutputFlag=0
    m.Params.TimeLimit=timelimit
    m.Params.MIPFocus=1
    m.Params.Presolve=2
    m.Params.Heuristics=0.3
    m.Params.Cuts=2

    # =============================
    # VARIABLES
    # =============================
    x=m.addVars(n,n,vtype=GRB.BINARY,name="x")
    u=m.addVars(n,vtype=GRB.CONTINUOUS,lb=0,ub=n-1,name="u")

    m.setObjective(gp.quicksum(matrix[i][j]*x[i,j] for i in range(n) for j in range(n)),GRB.MINIMIZE)

    # =============================
    # 1) Eliminar autovuelos
    # =============================
    for i in range(n):
        x[i,i].ub=0          # ya no requiere restricción

    # =============================
    # 2) Fijar nodo inicial para romper simetría
    # =============================
    m.addConstr(gp.quicksum(x[0,j] for j in range(n))==1)
    m.addConstr(gp.quicksum(x[i,0] for i in range(n))==1)

    # =============================
    # 3) Asignación
    # =============================
    m.addConstrs((gp.quicksum(x[i,j] for j in range(n))==1 for i in range(n)))
    m.addConstrs((gp.quicksum(x[i,j] for i in range(n))==1 for j in range(n)))

    # =============================
    # 4) Subtours MTZ mejorado
    # =============================
    M=n-1
    for i in range(1,n):
        for j in range(1,n):
            if i!=j:
                m.addConstr(u[i]-u[j]+M*x[i,j]<=M-1)

    # =============================
    # Resolver
    # =============================
    start=time.time()
    m.optimize()
    end=time.time()

    if m.SolCount>0:
        gap=m.MIPGap*100
        obj=m.ObjVal
    else:
        gap=100.0
        obj=None

    return {
        "time":end-start,
        "gap":gap,
        "objective":obj,
        "vars":m.NumVars,
        "constrs":m.NumConstrs
    }


if __name__=="__main__":
    file="data/instances/inst_37_cities_1.atsp"
    A=read_atsp(file)
    r=solve_MTZ(A,60)
    print("\nMTZ Mejorado Gurobi => ",r)
