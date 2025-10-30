print("\n----- Question 2 : Topology ----")
print("Name: Swasthik Yesh")
print("USN: 4MW23CS171")

import networkx as nx
import matplotlib.pyplot as plt

N = 6
M = 3 

plt.figure(figsize=(10, 8))
plt.suptitle("Swasthik Yesh - 4MW23CS171 ", fontsize=16)

G_bus = nx.path_graph(N)
plt.subplot(221) 
plt.title("Bus Topology")
nx.draw(G_bus, with_labels=True, node_color='lightblue', font_weight='bold')

G_star = nx.star_graph(N-1) 
plt.subplot(222) 
plt.title("Star Topology")
nx.draw(G_star, with_labels=True, node_color='lightgreen', font_weight='bold')

G_ring = nx.cycle_graph(N)
plt.subplot(223) 
plt.title("Ring Topology")
nx.draw(G_ring, with_labels=True, node_color='lightcoral', font_weight='bold')

G_mesh = nx.complete_graph(N) 
plt.subplot(224) 
plt.title(f"Full Mesh Topology (N={N})")
pos_mesh = nx.circular_layout(G_mesh) 
nx.draw(G_mesh, pos=pos_mesh, with_labels=True, node_color='lightgoldenrodyellow', font_weight='bold')

print("Generating plot window with all 4 topologies...")
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
print("Plot window closed.")