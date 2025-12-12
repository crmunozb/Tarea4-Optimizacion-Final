import cplex
import time
from solve_mtz_gurobi import read_atsp

def solve_MTZ_CPLEX(matrix, timelimit=3600):
    n=len(matrix)
    model=cplex.Cplex()

    #=========================================
    #  Configuración acelerada
    #=========================================
    model.set_log_stream(None)
    model.set_warning_stream(None)
    model.set_results_stream(None)

    model.parameters.timelimit.set(timelimit)
    model.parameters.mip.display.set(0)
    model.parameters.emphasis.mip.set(1)      # Enfoque en optimalidad
    model.parameters.preprocessing.presolve.set(1)
    model.parameters.mip.cuts.mircut.set(2)
    model.parameters.mip.interval.set(1)

    model.objective.set_sense(model.objective.sense.minimize)

    #=========================================
    # VARIABLES x_ij y u_i
    #=========================================
    x=[]
    for i in range(n):
        for j in range(n):
            x.append(f"x_{i}_{j}")

    model.variables.add(
        names=x,
        types=[model.variables.type.binary]*(n*n),
        obj=[matrix[i][j] for i in range(n) for j in range(n)]
    )

    u=[f"u_{i}" for i in range(n)]
    model.variables.add(
        names=u,
        types=[model.variables.type.continuous]*n,
        lb=[0]*n, ub=[n-1]*n
    )

    offset_u=n*n

    #=========================================
    #  RESTRICCIONES TSP + OPTIMIZADAS
    #=========================================

    # ELIMINAR x_ii SIN RESTRICCIÓN -> más rápido
    for i in range(n):
        model.variables.set_upper_bounds([ (i*n+i,0) ])

    # FIJAR NODO RAÍZ PARA ROMPER SIMETRÍA
    model.linear_constraints.add(
        lin_expr=[cplex.SparsePair([0*n+j for j in range(n)],[1]*n)],
        senses=["E"], rhs=[1]
    )
    model.linear_constraints.add(
        lin_expr=[cplex.SparsePair([i*n+0 for i in range(n)],[1]*n)],
        senses=["E"], rhs=[1]
    )

    # Asignación (resto)
    for i in range(1,n):
        idx=[i*n+j for j in range(n)]
        model.linear_constraints.add(lin_expr=[cplex.SparsePair(idx,[1]*n)],senses=["E"],rhs=[1])

    for j in range(1,n):
        idx=[i*n+j for i in range(n)]
        model.linear_constraints.add(lin_expr=[cplex.SparsePair(idx,[1]*n)],senses=["E"],rhs=[1])

    # Restricción MTZ clásica u_i - u_j + (n-1)x <= n-2
    for i in range(1,n):
        for j in range(1,n):
            if i!=j:
                model.linear_constraints.add(
                    lin_expr=[cplex.SparsePair(
                        [offset_u+i, offset_u+j, i*n+j],[1,-1,n-1]
                    )],
                    senses=["L"], rhs=[n-2]
                )

    #=========================================
    # RESOLVER
    #=========================================
    start=time.time()
    try:
        model.solve()
        t=time.time()-start
        feasible=model.solution.is_primal_feasible()
        gap=model.solution.MIP.get_mip_relative_gap()*100 if feasible else 100
        obj=model.solution.get_objective_value() if feasible else None

        return {"time":t,"gap":gap,"objective":obj,
                "vars":model.variables.get_num(),
                "constrs":model.linear_constraints.get_num()}
    except:
        return {"time":None,"gap":None,"objective":None}


if __name__=="__main__":
    matrix=read_atsp("data/instances/inst_37_cities_1.atsp")
    print(solve_MTZ_CPLEX(matrix,60))
