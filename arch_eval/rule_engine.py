from typing import Dict, List
import networkx as nx

# Define some basic architectural rules (expand as needed)
def validate_architecture_rules(architecture: Dict) -> List[str]:
    rules = []
    
    # Rule 1: Ensure each service must have at least one dependency (for simplicity)
    for service in architecture["services"]:
        if not any(dep["service"] == service for dep in architecture["dependencies"]):
            rules.append(f"Service '{service}' does not have any dependencies.")
    
    # Rule 2: Ensure there's no service without any dependent service (unless it's a root service)
    dependent_services = {dep["depends_on"] for dep in architecture["dependencies"]}
    for service in architecture["services"]:
        if service not in dependent_services and service != "root":  # 'root' service is often a special case
            rules.append(f"Service '{service}' is not dependent by any other service.")
    
    # Rule 3: Ensure all dependencies are valid services (no dependency on undefined services)
    for dep in architecture["dependencies"]:
        if dep["depends_on"] not in architecture["services"]:
            rules.append(f"Dependency '{dep['depends_on']}' is not a valid service.")
    
    # Rule 4: Ensure there are no cyclic dependencies (circular dependencies)
    G = nx.DiGraph()
    for dependency in architecture["dependencies"]:
        G.add_edge(dependency["depends_on"], dependency["service"])
    
    if not nx.is_directed_acyclic_graph(G):
        cycles = list(nx.simple_cycles(G))
        rules.append(f"Cycle detected in the architecture (circular dependency): {cycles}")
    
    # Rule 5: Check for redundant dependencies (e.g., a service depending on another that already depends on it)
    for dep in architecture["dependencies"]:
        for other_dep in architecture["dependencies"]:
            if dep["service"] == other_dep["depends_on"] and dep["depends_on"] == other_dep["service"]:
                rules.append(f"Redundant dependency detected: {dep['service']} <-> {dep['depends_on']}")

    # Rule 6: Ensure there are no orphaned services (services that don't have dependencies and aren't depended on by others)
    orphaned_services = []
    for service in architecture["services"]:
        if not any(dep["service"] == service for dep in architecture["dependencies"]) and service not in dependent_services:
            orphaned_services.append(service)
    
    if orphaned_services:
        rules.append(f"Orphaned services detected (services with no dependencies or dependents): {', '.join(orphaned_services)}")
    
    # Rule 7: Ensure services are referenced correctly (services listed in the dependencies must exist in the services list)
    for dep in architecture["dependencies"]:
        if dep["service"] not in architecture["services"]:
            rules.append(f"Service '{dep['service']}' is listed in dependencies but not in services.")

    # Rule 8: Ensure that only one 'root' service exists or handle cases of multi-root architectures if applicable
    root_services = [service for service in architecture["services"] if service == "root"]
    if len(root_services) > 1:
        rules.append(f"Multiple 'root' services detected: {', '.join(root_services)}. Typically, only one root service should exist.")
    
    return rules