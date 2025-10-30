import networkx as nx

print("\n--- Question 4: Link Failure Simulation ---")
print("Name: Swasthik Yesh")
print("USN: 4MW23CS171\n")

G_fail = nx.Graph() 
G_fail.add_edges_from([
    ('A', 'B', {'weight': 3}),
    ('B', 'C', {'weight': 4}),
    ('A', 'D', {'weight': 10}), 
    ('D', 'C', {'weight': 2})
])

node_1 = 'A'
node_2 = 'C'
edge_to_remove = ('A', 'B') 

print(f"Original Graph Edges: {G_fail.edges(data=True)}")

try:
    original_len = nx.shortest_path_length(G_fail, source=node_1, target=node_2, weight='weight')
    original_path = nx.shortest_path(G_fail, source=node_1, target=node_2, weight='weight')
    print(f"\nOriginal shortest path from {node_1} to {node_2}: {original_path}")
    print(f"Original path length: {original_len}")

except nx.NetworkXNoPath:
    print(f"No path between {node_1} and {node_2} even before failure.")
    exit()

print(f"\n--- Simulating link failure: Removing edge {edge_to_remove} ---\n")
G_fail.remove_edge(*edge_to_remove)

try:
    new_len = nx.shortest_path_length(G_fail, source=node_1, target=node_2, weight='weight')
    new_path = nx.shortest_path(G_fail, source=node_1, target=node_2, weight='weight')
    print(f"New shortest path from {node_1} to {node_2}: {new_path}")
    print(f"New path length: {new_len}")
    print(f"\nChange in path length: {new_len - original_len}")

except nx.NetworkXNoPath:
    print(f"FAILURE: No path exists between {node_1} and {node_2} after link failure.")