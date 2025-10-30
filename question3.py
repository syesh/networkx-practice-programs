import networkx as nx

print("\n ---- Question 3: Bellman-Ford Shortest Path Tree ----")
print("Name: Swasthik Yesh")
print("USN: 4MW23CS171 \n")

G_network = nx.DiGraph() 
G_network.add_edges_from([
    ('A', 'B', {'weight': 10}),
    ('A', 'C', {'weight': 3}),
    ('C', 'B', {'weight': 4}),
    ('B', 'D', {'weight': 2}),
    ('C', 'D', {'weight': 8}),
    ('C', 'E', {'weight': 5}),
    ('D', 'E', {'weight': -1}), 
    ('B', 'E', {'weight': 7})
])

source_node = 'A'
target_node = 'E' 
print(f"Source Node: {source_node}\n")

try:
    pred, dist = nx.bellman_ford_predecessor_and_distance(G_network, source_node, weight='weight')
    
    print("--- Shortest Path Tree ---")
    print("Distances from source 'A':")
    for node, d in sorted(dist.items()):
        print(f"  To Node '{node}': {d}")
        
    print("\nPredecessor nodes (to build the tree):")
    for node, p in sorted(pred.items()):
        print(f"  Node '{node}' is reached from: {p}")
    print("\n--- Example Path (A -> E) ---")
    
    if target_node not in pred:
        print(f"No path exists from {source_node} to {target_node}.")
    else:
        path = [target_node]
        current_node = target_node
        
        while current_node != source_node:
            predecessor = pred[current_node][0] 
            path.append(predecessor)
            current_node = predecessor
        path.reverse()
        
        print(f"Shortest path: {' -> '.join(path)}")
        print(f"Total cost: {dist[target_node]}")


except nx.NetworkXUnbounded:
    print("Error: Graph contains a negative-weight cycle.")