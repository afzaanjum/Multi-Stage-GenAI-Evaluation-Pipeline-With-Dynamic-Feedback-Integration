from arch_eval.llm_judge import generate_system_architecture
from arch_eval.graph_analysis import analyze_graph
from arch_eval.rule_engine import validate_architecture_rules
from arch_eval.prompt_refiner import refine_prompt
from arch_eval.scorer import calculate_score
from arch_eval.visualizer import visualize_architecture
from typing import List, Dict

MAX_ITERATIONS = 3
SCORE_THRESHOLD = 85  # Define a threshold for acceptable score

def run_pipeline(query: str) -> tuple:
    """
    Full evaluation pipeline:
      1. Generate architecture via Gemini (with mock fallback)
      2. Analyze graph structure
      3. Validate rules
      4. Refine prompt and repeat up to MAX_ITERATIONS if necessary
      5. Score and visualize the final result

    Returns: (architecture, flaws, score, visual_path)
    """
    flaws = []
    architecture = None
    score = {"total": 0, "graph_score": 0, "rule_score": 0}

    for iteration in range(MAX_ITERATIONS):
        print(f"[Pipeline] Iteration {iteration + 1}/{MAX_ITERATIONS}")

        # Step 1: Generate architecture
        try:
            architecture, _, _ = generate_system_architecture(query)
        except Exception as e:
            raise Exception(f"Architecture generation failed: {e}")

        # Step 2: Graph analysis
        flaws = []
        try:
            graph_flaws = analyze_graph(architecture)
            flaws.extend(graph_flaws)
        except Exception as e:
            flaws.append(f"Graph analysis error: {e}")

        # Step 3: Rule validation
        try:
            rule_flaws = validate_architecture_rules(architecture)
            flaws.extend(rule_flaws)
        except Exception as e:
            flaws.append(f"Rule validation error: {e}")

        # Step 4: Calculate score
        graph_metrics = {"No cycles detected": "Yes"} if not any("Cycle" in f for f in flaws) else {}
        score = calculate_score(flaws, graph_metrics, {})

        # Step 5: Check if score exceeds threshold
        if score["total"] >= SCORE_THRESHOLD:
            print(f"[Pipeline] Score threshold reached: {score['total']}. Stopping.")
            break

        # Step 6: Stop early if no meaningful flaws
        critical_flaws = [f for f in flaws if "No cycles" not in f]
        if not critical_flaws:
            print(f"[Pipeline] No critical flaws at iteration {iteration + 1}. Stopping.")
            break

        # Step 7: Refine prompt for next iteration
        if iteration < MAX_ITERATIONS - 1:
            query = refine_prompt(query, flaws)
            print(f"[Pipeline] Refined prompt for next iteration.")

    # Step 8: Final visualization
    visual = None
    try:
        visual = visualize_architecture(architecture)
    except Exception as e:
        print(f"[Pipeline] Visualization error: {e}")

    return architecture, flaws, score, visual