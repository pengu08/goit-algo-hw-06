from task1 import create_kyiv_metro
from collections import deque

def dfs_path(graph, start, goal):
    """Finds a path using Depth First Search."""
    stack = [(start, [start])]
    visited = set()
    
    while stack:
        (vertex, path) = stack.pop()
        if vertex not in visited:
            if vertex == goal:
                return path
            visited.add(vertex)
            for neighbor in graph.neighbors(vertex):
                stack.append((neighbor, path + [neighbor]))
    return None

def bfs_path(graph, start, goal):
    """Finds a path using Breadth First Search."""
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        (vertex, path) = queue.popleft()
        if vertex == goal:
            return path
        
        for neighbor in graph.neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None

if __name__ == "__main__":
    metro = create_kyiv_metro()
    
    start_station = "Zoloti Vorota"
    end_station = "Ploshcha Ukrainskykh Heroiv"
    
    print(f"Finding path from {start_station} to {end_station}...\n")

    dfs_result = dfs_path(metro, start_station, end_station)
    bfs_result = bfs_path(metro, start_station, end_station)
    
    print(f"DFS Path ({len(dfs_result)} nodes):")
    print(" -> ".join(dfs_result))
    
    print(f"\nBFS Path ({len(bfs_result)} nodes):")
    print(" -> ".join(bfs_result))
    
    print("\n--- Comparison and Explanation ---")
    print(f"DFS path length: {len(dfs_result)}")
    print(f"BFS path length: {len(bfs_result)}")