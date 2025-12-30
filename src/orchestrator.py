
import argparse
import os
import pandas as pd
from simulation.model import SCMModel
from agents.negotiators import RuleBasedNegotiator, LLMNegotiator

def run_experiment(mode, runs, output_dir):
    print(f"Starting Experiment: {mode} ({runs} runs)")
    
    all_results = []
    
    for r in range(runs):
        # Configure Agents based on Mode
        policy_map = {}
        # We need to inject policies into the model/agents
        # Since my Model code initializes agents inside it, I need to modify agents after init
        # or pass a factory.
        
        # Simplified: Create model, then iterate agents to set policy
        model = SCMModel(mode=mode)
        
        for agent in model.schedule.agents:
            if mode == "RULE_BASED":
                agent.negotiation_policy = RuleBasedNegotiator()
            elif mode == "LLM":
                # Vanilla LLM (Default vector)
                agent.negotiation_policy = LLMNegotiator()
            elif mode == "LLM_EVOLVED":
                import json
                try:
                    with open("results/optimization/best_policy.json", "r") as f:
                         best_policy = json.load(f)
                    agent.negotiation_policy = LLMNegotiator(policy_vector=best_policy)
                except FileNotFoundError:
                    print("Warning: best_policy.json not found, using default evolved vector.")
                    agent.negotiation_policy = LLMNegotiator(policy_vector={"alpha":0.2, "beta":0.8, "gamma":0.9})
        
        # Run Simulation
        for _ in range(50): # 50 steps per run
            model.step()
            
        # Collect Data
        df = model.datacollector.get_model_vars_dataframe()
        df['Run'] = r
        df['Mode'] = mode
        all_results.append(df)
        print(f"Run {r+1}/{runs} completed.")
        
    # Agggregate and Save
    final_df = pd.concat(all_results)
    output_path = os.path.join(output_dir, f"{mode}_results.csv")
    final_df.to_csv(output_path)
    print(f"Saved results to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=str, required=True, choices=["RULE_BASED", "LLM", "LLM_EVOLVED"])
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--output_dir", type=str, default="results/raw")
    
    args = parser.parse_args()
    
    run_experiment(args.mode, args.runs, args.output_dir)
