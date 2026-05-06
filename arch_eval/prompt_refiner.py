from typing import List

def refine_prompt(query: str, flaws: List[str]) -> str:
    # Modify the prompt based on detected flaws
    if "Cycle detected" in flaws:
        query += " Please resolve the circular dependencies in the system."
    
    if "Isolated services" in flaws:
        query += " Ensure that all services have valid dependencies and are not isolated."
    
    if "Invalid dependencies" in flaws:
        query += " Ensure all dependencies are valid and point to existing services in the architecture."
    
    if "No cycles detected" in flaws:
        query += " Please verify that there are no unintended circular dependencies in the architecture."

    # If other flaws are detected, include general refinement
    if flaws:
        query += " Please fix any structural or dependency issues."
    
    return query