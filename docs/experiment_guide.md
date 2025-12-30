# Experiment Guide

This guide explains how to run different types of experiments in the framework.

## Modes

The system supports three primary modes:

1. **RULE_BASED**: Agents use hardcoded heuristics. fast and deterministic baseline.
2. **LLM**: Agents use a standard, non-optimized LLM persona.
3. **LLM_EVOLVED**: Agents use the best policy discovered by the genetic algorithm.

## Running Standard Experiments

Use `run_experiments.py` to execute runs.

```bash
# Run 5 iterations of Rule-Based simulation
python run_experiments.py --mode RULE_BASED --runs 5

# Run comparison of all modes
python run_experiments.py --mode comparison --runs 5
```

Results are saved to `results/raw/` as CSV files. Plots are generated in `results/plots/`.

## Running Optimization

To evolve new strategies:

```bash
python run_optimization.py
```

This will:
1. Initialize a population of random negotiation policies.
2. Evaluate each policy by running a simulation.
3. Evolve the population over `GENERATIONS` (set in code/config).
4. Save the best policy to `results/optimization/best_policy.json`.

## Configuration

Parameters like `POPULATION_SIZE`, `GENERATIONS`, and Simulation steps are currently defined as constants in `src/optimizer/optimizer.py` and `src/simulation/config.py`.
