# Scientific Research Methodology Course Project
## Github - @yxsh07
# Evolving Negotiation Policies in MAS Supply Chains

## LLM + MAS + Evolutionary Optimization

This repository implements a multi-agent supply-chain negotiation framework based on LLM-driven consensus, enhanced with evolutionary optimization to improve negotiation strategies. It provides a simulation environment where agents (Retailers, Manufacturers, Suppliers) negotiate using either rule-based, standard LLM, or evolved LLM policies.

### Features
- **Multi-Agent Simulation (Mesa)**: detailed supply chain modeling.
- **LLM Negotiation Agents**: Agents capable of natural language negotiation.
- **Genetic / Swarm Optimization**: Evolutionary algorithms to fine-tune negotiation parameters.
- **Automated Experiments and Plots**: Scripts to run simulations and visualize results.
- **IEEE-ready Research Paper**: Includes the source for the associated research paper.

### Project Structure
- `src/`: Source code for agents, simulation, and optimization.
    - `agents/`: Agent implementations (LLM, Rule-based).
    - `simulation/`: Mesa model and world definitions.
    - `optimizer/`: Evolutionary optimization scripts.
- `config/`: Configuration files (YAML pipelines).
- `results/`: Output directory for experimentation data and plots.
- `docs/`: Detailed documentation and experiment guides.

### Reproduce Results

**Prerequisites**
- Python 3.8+
- Dependencies listed in `requirements.txt`

**Installation**
```bash
pip install -r requirements.txt
# Or via setup.py
# python setup.py install
```

**Running Experiments**
To run the standard comparison experiment (Rule-based vs LLM vs Evolved LLM):
```bash
python run_experiments.py --mode comparison --runs 5
```

**Running Optimization**
To evolve new negotiation policies:
```bash
python run_optimization.py
```

### Citation
If you use this code, please cite our paper:
> [Authors], "Evolving Negotiation Policies in MAS Supply Chains", [Conference/Journal], 2024. arXiv:2411.10184
