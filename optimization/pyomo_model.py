from pyomo.environ import ConcreteModel, Var, NonNegativeIntegers, Objective, Constraint, maximize, value, RangeSet, Param, summation
import pandas as pd

def solve_pyomo(csv='data/demand_sample.csv', buses=5):
    df = pd.read_csv(csv)
    dem = df.groupby('stop_id')['expected_demand'].mean().to_dict()
    stops = list(dem.keys())

    m = ConcreteModel()
    m.S = RangeSet(0, len(stops)-1)
    m.dem = Param(m.S, initialize=lambda m,i: list(dem.values())[i])
    m.x = Var(m.S, domain=NonNegativeIntegers)

    def obj(m): return sum(10*m.x[i] for i in m.S)
    m.obj = Objective(rule=obj, sense=maximize)

    def cap(m, i): return 10*m.x[i] <= 1.2*m.dem[i]
    m.cap = Constraint(m.S, rule=cap)

    m.total = Constraint(expr=sum(m.x[i] for i in m.S) <= buses)

    from pyomo.opt import SolverFactory
    opt = SolverFactory('glpk')  # or 'cbc' if available
    res = opt.solve(m, tee=False)
    return {stops[i]: int(round(value(m.x[i]))) for i in m.S}

if __name__ == '__main__':
    print(solve_pyomo())
