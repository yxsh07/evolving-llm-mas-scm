import sys
import os
import argparse

# Add src to python path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from orchestrator import run_experiment

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Supply Chain Experiments")
    parser.add_argument("--mode", type=str, choices=["RULE_BASED", "LLM", "LLM_EVOLVED", "comparison"], default="comparison", help="Experiment mode")
    parser.add_argument("--runs", type=int, default=1, help="Number of runs per mode")
    parser.add_argument("--output_dir", type=str, default="results/raw", help="Output directory for results")

    args = parser.parse_args()

    if args.mode == "comparison":
        modes = ["RULE_BASED", "LLM", "LLM_EVOLVED"]
        for m in modes:
            run_experiment(m, args.runs, args.output_dir)
        
        # Run evaluation after comparison
        from optimizer.evaluator import evaluate
        print("Running Evaluation and Plotting...")
        evaluate()
    else:
        run_experiment(args.mode, args.runs, args.output_dir)
