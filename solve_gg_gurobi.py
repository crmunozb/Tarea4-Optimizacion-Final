import gurobipy as gp
from gurobipy import GRB
import time
from solve_mtz_gurobi import read_atsp

def solve_GG(matrix, timelimit=3600):
    n=len(matrix)
    m=gp.Model("ATSP_GG_Opt")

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
    g=m.addVars(n,n,vtype=GRB.CONTINUOUS,lb=0,ub=n-1,name="g")

    m.setObjective(gp.quicksum(matrix[i][j]*x[i,j] for i in range(n) for j in range(n)),GRB.MINIMIZE)

    # =============================
    # 1) Eliminar autovuelos
    # =============================
    for i in range(n):
        x[i,i].ub=0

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
    # 4) GG: flujo
    # =============================
    m.addConstrs((g[i,j] <= (n-1)*x[i,j] for i in range(n) for j in range(n) if i!=j))

    for k in range(1,n):
        m.addConstr(
            gp.quicksum(g[i,k] for i in range(n) if i!=k) -
            gp.quicksum(g[k,j] for j in range(n) if j!=k) == 1
        )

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
    print("GG mejorado Gurobi =>",solve_GG(A,60))
