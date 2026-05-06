import matplotlib.pyplot as plt
import networkx as nx
from typing import List, Dict

def visualize_architecture(architecture: Dict) -> str:
    # Create a directed graph from architecture's dependencies
    G = nx.DiGraph()
    for dep in architecture["dependencies"]:
        G.add_edge(dep["depends_on"], dep["service"])

    # Visualize the graph
    plt.figure(figsize=(8, 6))
    pos = nx.spring_layout(G)
    nx.draw_networkx_nodes(G, pos, node_size=2000, node_color="skyblue", alpha=0.6)
    nx.draw_networkx_edges(G, pos, width=2, alpha=0.7, edge_color="gray")
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold")
    
    # Save the architecture graph as an image
    image_path = "architecture_graph.png"
    plt.title("System Architecture")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(image_path)  # Save the graph as an image file
    plt.close()  # Close the plot to avoid memory issues

    return image_path