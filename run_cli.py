import argparse
import json
from arch_eval.pipeline import run_pipeline

def parse_arguments():
    parser = argparse.ArgumentParser(description="Run system architecture evaluation.")
    parser.add_argument('query', type=str, help='System design query to evaluate')
    return parser.parse_args()

def main():
    args = parse_arguments()

    # Run the pipeline with the user's query
    architecture, flaws, score, visual = run_pipeline(args.query)

    # Output the results
    print("Generated System Architecture:")
    print(json.dumps(architecture, indent=2))

    print("\nDetected Flaws:")
    for flaw in flaws:
        print(f"- {flaw}")

    print("\nScore Breakdown:")
    print(f"Final Score: {score['total']}")
    for metric, value in score.items():
        if metric != "total":
            print(f"{metric}: {value}")

if __name__ == "__main__":
    main()