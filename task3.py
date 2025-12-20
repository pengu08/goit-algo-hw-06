import heapq
from task1 import create_kyiv_metro

def dijkstra(graph, start):
    """
    Manual implementation of Dijkstra's algorithm.
    Returns distances and paths from start node to all other reachable nodes.
    """
    # distances[node] = shortest distance from start to node
    distances = {node: float('infinity') for node in graph.nodes()}
    distances[start] = 0
    
    # paths[node] = the node preceding this node on the shortest path
    predecessors = {node: None for node in graph.nodes()}
    
    # Priority queue stores (distance, node)
    pq = [(0, start)]
    
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        # If we've already found a shorter path to this node, ignore it
        if current_distance > distances[current_node]:
            continue
            
        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor].get('weight', 1)
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
                
    return distances, predecessors

def get_path(predecessors, start, goal):
    """Reconstructs the path from start to goal using predecessors dictionary."""
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = predecessors[current]
    path.reverse()
    
    if path[0] == start:
        return path
    return []

def all_pairs_shortest_paths(graph):
    """Calculates shortest paths between all pairs of vertices."""
    all_shortest_paths = {}
    for node in graph.nodes():
        distances, predecessors = dijkstra(graph, node)
        all_shortest_paths[node] = (distances, predecessors)
    return all_shortest_paths

if __name__ == "__main__":
    metro = create_kyiv_metro()
    
    print("Calculating all-pairs shortest paths...")
    all_paths = all_pairs_shortest_paths(metro)
    print(f"Total pairs processed: {len(all_paths) * len(all_paths)}\n")
    
    # Display results for some specific long-distance routes
    routes = [
        ("Akademmistechko", "Lisova"),     # West to East
        ("Heroiv Dnipra", "Teremky"),      # North to South
        ("Syrets", "Chervonyi Khutir"),   # North-West to South-East
        ("Akademmistechko", "Teremky")    # Bridge between Red and Blue lines
    ]
    
    print(f"{'From':<20} | {'To':<20} | {'Dist':<5} | {'Path'}")
    print("-" * 100)
    
    for start, goal in routes:
        distances, predecessors = all_paths[start]
        dist = distances[goal]
        path = get_path(predecessors, start, goal)
        path_str = " -> ".join(path)
        print(f"{start:<20} | {goal:<20} | {dist:<5} | {path_str}")