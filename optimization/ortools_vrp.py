from math import radians, sin, cos, sqrt, atan2
import pandas as pd
from ortools.constraint_solver import pywrapcp, routing_enums_pb2

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = radians(lat2-lat1)
    dlon = radians(lon2-lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c

def build_distance_matrix(df):
    coords = df[['lat','lon']].values.tolist()
    n = len(coords)
    dist = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            dist[i][j] = int(haversine(coords[i][0], coords[i][1], coords[j][0], coords[j][1]) * 1000)
    return dist

def solve_vrp(csv='data/locations.csv', num_vehicles=1, depot_index=0):
    df = pd.read_csv(csv)
    dist_matrix = build_distance_matrix(df)

    manager = pywrapcp.RoutingIndexManager(len(dist_matrix), num_vehicles, depot_index)
    routing = pywrapcp.RoutingModel(manager)

    def distance_cb(i, j):
        return dist_matrix[manager.IndexToNode(i)][manager.IndexToNode(j)]
    transit_idx = routing.RegisterTransitCallback(distance_cb)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_idx)

    search_params = pywrapcp.DefaultRoutingSearchParameters()
    search_params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    solution = routing.SolveWithParameters(search_params)

    route = []
    if solution:
        index = routing.Start(0)
        while not routing.IsEnd(index):
            route.append(manager.IndexToNode(index))
            index = solution.Value(routing.NextVar(index))
        route.append(manager.IndexToNode(index))
    return [df.loc[i, 'id'] for i in route]

if __name__ == "__main__":
    print("Suggested route:", solve_vrp())
