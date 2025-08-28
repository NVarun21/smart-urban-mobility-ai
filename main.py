from ml_models.demand_forecast import train_and_predict
from optimization.ortools_vrp import solve_vrp
from optimization.pulp_model import solve_bus_allocation
from optimization.gurobi_solver import demo as gurobi_demo
from dashboard.optimization_results import summarize
from llm_integration.llm_interface import explain_route

def run():
    print("1) Training & predicting demand (toy)...")
    preds = train_and_predict()
    print(preds)

    print("\n2) Solving VRP with OR-Tools...")
    route = solve_vrp()
    print("Route:", route)

    print("\n3) LP allocation with PuLP...")
    allocation = solve_bus_allocation(buses=5)
    print("Allocation:", allocation)

    print("\n4) LLM Explainer (placeholder)...")
    print(explain_route(route))

    print("\n5) Optional: Gurobi demo (runs only if available)...")
    gurobi_demo()

    print("\n6) Summary")
    summarize(route, allocation)

if __name__ == '__main__':
    run()
