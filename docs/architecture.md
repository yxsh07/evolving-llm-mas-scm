# System Architecture

The project is designed as a modular Multi-Agent System (MAS) integrated with Evolutionary Algorithms (EA).

## Core Components

### 1. Simulation Environment (`src/simulation`)
Built using the **Mesa** framework.
- **`SCMModel`**: The central model class that manages the scheduler, agents, and data collection.
- **Scheduler**: Activates agents in random order each step.
- **DataCollector**: Tracks key metrics like Total Cash, Inventory Levels, and Backlog.

### 2. Agents (`src/agents`)
Agents represent entities in the supply chain (Retailers, Manufacturers, Suppliers).
- **`BaseNegotiator`**: Abstract base class for negotiation logic.
- **`RuleBasedNegotiator`**: Uses fixed heuristic rules (e.g., reorder points, fixed margins).
- **`LLMNegotiator`**: Uses an LLM (or simulated persona) to generate negotiation offers. The persona is parameterized by genes (Alpha, Beta, etc.).

### 3. Optimizer (`src/optimizer`)
Uses **DEAP** for genetic algorithms.
- **`optimizer.py`**: Runs the evolutionary loop.
    - **Genome**: Vector of floats [0-1] representing negotiation traits (Aggressiveness, Patience, etc.).
    - **Fitness Function**: Runs a full simulation with the evolved policy and returns the total supply chain profit.
- **`evaluator.py`**: Analyzes results from multiple runs and generates plots.

### 4. Orchestrator (`src/orchestrator.py`)
the main entry point for running experiments. It configures the simulation mode ("RULE_BASED", "LLM", "LLM_EVOLVED") and handles data persistence.

## Data Flow
1. **Configuration**: Parameters loaded from `config/` or CLI args.
2. **Initialization**: Model creates agents with specific Policies.
3. **Execution**: Step-by-step simulation where agents negotiate and trade.
4. **Data Collection**: Metrics saved to `results/`.
5. **Optimization (Optional)**: Genetic algorithm evolves policy parameters over generations.
