import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

G.add_node("Restaurant")

G.add_node("Compost Facility")


G.add_node("Farm")

G.add_edge("Farm", "New Buyer")

G.add_edge("Restaurant", "Compost Facility", capacity=30, cost=6)

print(G.edges(data=True))

print(G.nodes())

print(G.edges())


pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True)
edge_labels = nx.get_edge_attributes(G, "capacity")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.show()
