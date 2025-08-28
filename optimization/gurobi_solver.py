# Runs only if gurobi is installed/licensed.
def gurobi_available():
    try:
        import gurobipy as gp  # type: ignore
        return True
    except Exception:
        return False

def demo():
    if not gurobi_available():
        print("Gurobi not installed. Skipping.")
        return
    import gurobipy as gp
    from gurobipy import GRB
    m = gp.Model()
    x = m.addVar(vtype=GRB.INTEGER, name='x', lb=0)
    m.setObjective(2*x, GRB.MAXIMIZE)
    m.addConstr(x <= 10, name='cap')
    m.optimize()
    print("x* =", x.X)

if __name__ == '__main__':
    demo()
