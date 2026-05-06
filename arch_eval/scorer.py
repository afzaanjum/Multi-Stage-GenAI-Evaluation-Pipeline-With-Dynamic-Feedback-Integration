from typing import List, Dict

def calculate_score(flaws: List[str], graph_metrics: Dict[str, str], rules_metrics: Dict[str, str]) -> Dict[str, float]:
    """
    Calculate a detailed score based on architectural flaws, graph metrics, and rule validation.
    The score is broken down into total score, graph score, and rule score.
    """
    
    total_score = 100.0  # Start with a perfect score of 100.
    
    # Deduct score for each flaw detected with dynamic severity.
    for flaw in flaws:
        if "Cycle detected" in flaw:
            total_score -= 20  # Cyclic dependencies are serious and reduce score significantly.
        elif "Isolated services" in flaw:
            total_score -= 15  # Isolated services are less severe, but still reduce the score.
        elif "Redundant dependency" in flaw:
            total_score -= 10  # Redundant dependencies slightly reduce the score.
        elif "Orphaned services" in flaw:
            total_score -= 12  # Orphaned services have a moderate impact on the overall architecture.
        else:
            total_score -= 5  # Minor flaws, like incorrect references or less impactful issues.

    # Ensure the score does not go below zero.
    total_score = max(0, total_score)

    # Graph score based on graph metrics (e.g., cycles and structure complexity).
    if "No cycles detected" in graph_metrics:
        graph_score = 80  # Good score for having no cycles in the graph.
    else:
        graph_score = 60  # Reduced score for cycles detected.

    # Rule score based on rule validation.
    if not rules_metrics:
        rule_score = 90  # Perfect score if no rules are violated.
    else:
        rule_score = 70  # A lower score if there are rule violations.
        
        # If some specific rules are violated (like invalid dependencies), we can penalize more.
        if "invalid dependency" in rules_metrics:
            rule_score -= 10  # Deduct for invalid dependencies.

    # Optionally, make the scores more granular by considering additional graph and rule factors.
    # You can adjust these factors based on specific business rules or architectural guidelines.

    # Final calculation
    return {
        "total": total_score,
        "graph_score": graph_score,
        "rule_score": rule_score
    }