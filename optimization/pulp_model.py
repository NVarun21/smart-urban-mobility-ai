# Simple bus assignment LP: assign k buses to stops to cover predicted demand
import pulp as pp
import pandas as pd

def solve_bus_allocation(csv='data/demand_sample.csv', buses=5):
    df = pd.read_csv(csv)
    demand_by_stop = df.groupby('stop_id')['expected_demand'].mean().to_dict()
    stops = list(demand_by_stop.keys())

    prob = pp.LpProblem('bus_alloc', pp.LpMaximize)
    x = pp.LpVariable.dicts('buses', stops, lowBound=0, cat='Integer')

    # objective: maximize covered demand (assume each bus covers 10 pax per hour as toy)
    prob += pp.lpSum(10 * x[s] for s in stops)

    # capacity per stop should not exceed demand * 1.2 (toy)
    for s in stops:
        prob += 10 * x[s] <= 1.2 * demand_by_stop[s]

    # total buses constraint
    prob += pp.lpSum(x[s] for s in stops) <= buses

    prob.solve(pp.PULP_CBC_CMD(msg=False))
    return {s: int(x[s].value()) for s in stops}

if __name__ == '__main__':
    print(solve_bus_allocation())
