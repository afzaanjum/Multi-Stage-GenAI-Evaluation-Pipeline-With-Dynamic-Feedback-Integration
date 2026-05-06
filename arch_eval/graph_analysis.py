import networkx as nx
from typing import List, Dict

def analyze_graph(architecture: Dict) -> List[str]:
    # Create a directed graph based on architecture dependencies
    G = nx.DiGraph()

    # Add services and dependencies as nodes and edges in the graph
    for dependency in architecture["dependencies"]:
        G.add_edge(dependency["depends_on"], dependency["service"])

    flaws = []

    # Check for cycles in the graph (i.e., circular dependencies)
    if nx.is_directed_acyclic_graph(G):
        flaws.append("No cycles detected")
    else:
        cycles = list(nx.simple_cycles(G))  # Find all cycles in the graph
        flaws.append(f"Cycle detected in the architecture: {cycles}")

    # Check for isolated services (services with no dependencies)
    isolated_services = [service for service in architecture["services"] if service not in G.nodes()]
    if isolated_services:
        flaws.append(f"Isolated services found: {', '.join(isolated_services)}")

    # Check for services with invalid dependencies (i.e., dependencies that are not part of the architecture)
    invalid_dependencies = []
    for dependency in architecture["dependencies"]:
        if dependency["depends_on"] not in architecture["services"]:
            invalid_dependencies.append(dependency["depends_on"])
    if invalid_dependencies:
        flaws.append(f"Invalid dependencies found: {', '.join(set(invalid_dependencies))}")

    return flaws