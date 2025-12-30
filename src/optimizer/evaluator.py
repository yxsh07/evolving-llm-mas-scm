
import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

def evaluate():
    output_dir = "results/plots"
    os.makedirs(output_dir, exist_ok=True)
    
    # Load all results
    files = glob.glob("results/raw/*.csv")
    dfs = []
    for f in files:
        df = pd.read_csv(f)
        if 'Step' not in df.columns:
            df.rename(columns={df.columns[0]: 'Step'}, inplace=True)
        dfs.append(df)
        
    if not dfs:
        print("No results found in results/raw/")
        return

    full_df = pd.concat(dfs)
    
    # 1. Summary Metrics Table
    # Group by Mode, then Run. Take the last step of each run.
    last_step_df = full_df[full_df['Step'] == full_df['Step'].max()]
    
    # Calculate Profit derived from Final Total_Cash
    # Assumption: 4 agents (1 S, 1 M, 2 R). Initial Cash = 1000 each -> 4000 Total.
    INITIAL_TOTAL_CASH = 4000 
    last_step_df['Profit'] = last_step_df['Total_Cash'] - INITIAL_TOTAL_CASH
    
    summary = last_step_df.groupby('Mode')['Profit'].describe()
    summary.to_csv("results/summary.csv")
    print("Summary statistics saved to results/summary.csv")
    print(summary)

    # 2. Plots
    modes = full_df['Mode'].unique()
    
    # Plot 1: Average Total Cash over Time
    plt.figure(figsize=(10, 6))
    for mode in modes:
        mode_df = full_df[full_df['Mode'] == mode]
        # Mean across runs for each step
        mean_cash = mode_df.groupby('Step')['Total_Cash'].mean()
        plt.plot(mean_cash.index, mean_cash.values, label=mode)
    
    plt.title("Average Total Supply Chain Cash Over Time")
    plt.xlabel("Step")
    plt.ylabel("Total Cash ($)")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{output_dir}/cash_comparison.png")
    
    # Plot 2: Average Backlog (Unmet Demand)
    # The 'Backlog' column is likely the sum of all agents' backlog if reported by model, 
    # OR we need to sum agent columns.
    # In model.py: model_reporters={"Total_Cash": ..., "Total_Inventory": ...}
    # Agent reporters: "Backlog". DataCollector stores agent data in a separate attribute usually,
    # but get_model_vars_dataframe only returns model vars. 
    # Ah, I only logged model vars (Total_Cash, Total_Inventory) in the orchestrator data collection!
    # I cannot plot Backlog unless I modify orchestrator/model to log it at model level.
    # I will limit to Cash and Inventory for this iteration.
    
    plt.figure(figsize=(10, 6))
    for mode in modes:
        mode_df = full_df[full_df['Mode'] == mode]
        mean_inv = mode_df.groupby('Step')['Total_Inventory'].mean()
        plt.plot(mean_inv.index, mean_inv.values, label=mode)
        
    plt.title("Average Total System Inventory Over Time")
    plt.xlabel("Step")
    plt.ylabel("Units")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{output_dir}/inventory_comparison.png")

if __name__ == "__main__":
    evaluate()
