# Reproduction Steps

Follow these steps to reproduce the results presented in the paper/project.

## 1. Environment Setup

Ensure you have Python 3.8+ installed.

```bash
# Clone the repository
git clone https://github.com/your-username/evolving-llm-mas-scm.git
cd evolving-llm-mas-scm

# Install dependencies
pip install -r requirements.txt
```

## 2. Evolving Policies

First, run the evolutionary optimizer to find the optimal LLM negotiation parameters.

```bash
python run_optimization.py
```
*Note: This may take some time depending on generation count.*

Verify that `results/optimization/best_policy.json` is created.

## 3. Comparative Analysis

Run the main experiment to compare Rule-Based, Vanilla LLM, and Evolved LLM agents.

```bash
python run_experiments.py --mode comparison --runs 10
```

## 4. Analyzing Results

Check the output in `results/plots/`:
- `cash_comparison.png`: Shows the detailed economic performance.
- `inventory_comparison.png`: Shows inventory stability.
- `summary.csv`: Statistical summary of the runs.

The Evolved LLM should demonstrate higher Total Cash or better stability compared to the baselines.
