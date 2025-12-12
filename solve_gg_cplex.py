import cplex,time

def solve_GG_CPLEX(matrix,timelimit=3600):
    n=len(matrix)
    model=cplex.Cplex()

    model.set_log_stream(None)
    model.set_warning_stream(None)
    model.set_results_stream(None)

    model.parameters.timelimit.set(timelimit)
    model.parameters.preprocessing.presolve.set(1)
    model.parameters.emphasis.mip.set(1)
    model.parameters.mip.cuts.mircut.set(2)

    model.objective.set_sense(model.objective.sense.minimize)

    #=========================================
    # VARIABLES
    #=========================================
    x=[f"x_{i}_{j}" for i in range(n) for j in range(n)]
    model.variables.add(names=x, types=['B']*(n*n),
                        obj=[matrix[i][j] for i in range(n) for j in range(n)])

    g=[f"g_{i}_{j}" for i in range(n) for j in range(n)]
    model.variables.add(names=g,types=['C']*(n*n),
                        lb=[0]*(n*n),ub=[n-1]*(n*n))

    offset=n*n

    #=========================================
    # ASIGNACIÓN + SIMETRÍA
    #=========================================
    for i in range(n):
        if i==0:       # ciudad raíz
            model.linear_constraints.add(lin_expr=[cplex.SparsePair([i*n+j for j in range(n)],[1]*n)],
                                         senses=["E"],rhs=[1])
        else:
            model.linear_constraints.add(lin_expr=[cplex.SparsePair([i*n+j for j in range(n)],[1]*n)],
                                         senses=["E"],rhs=[1])

    for j in range(n):
        if j==0:
            model.linear_constraints.add(lin_expr=[cplex.SparsePair([i*n+j for i in range(n)],[1]*n)],
                                         senses=["E"],rhs=[1])
        else:
            model.linear_constraints.add(lin_expr=[cplex.SparsePair([i*n+j for i in range(n)],[1]*n)],
                                         senses=["E"],rhs=[1])

    # quitar autovuelos
    for i in range(n):
        model.variables.set_upper_bounds([(i*n+i,0)])

    #=========================================
    # GG - capacidad
    #=========================================
    for i in range(n):
        for j in range(n):
            if i!=j:
                model.linear_constraints.add(
                    lin_expr=[cplex.SparsePair([offset+i*n+j, i*n+j],[1,-(n-1)])],
                    senses=["L"], rhs=[0]
                )

    # flujo balance
    for k in range(1,n):
        idx=[];coef=[]
        for i in range(n):
            if i!=k: idx.append(offset+i*n+k);coef.append(1)
        for j in range(n):
            if j!=k: idx.append(offset+k*n+j);coef.append(-1)
        model.linear_constraints.add(lin_expr=[cplex.SparsePair(idx,coef)],
                                     senses=["E"],rhs=[1])

    #=========================================
    # SOLVE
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
