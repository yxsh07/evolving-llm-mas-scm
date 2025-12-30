# Research Gap Analysis: Evolving LLM Agents in Supply Chain

**Based on**: arXiv:2411.10184 ("Agentic LLMs in the Supply Chain: Towards Autonomous Multi-Agent Consensus-Seeking")

## 1. Summary of Baseline (arXiv:2411.10184)
- **Core Contribution**: Introduces "Consensus-Seeking" frameworks using LLMs to resolve supply chain issues (e.g., inventory imbalances) without human intervention.
- **Methodology**: Uses LLMs (likely GPT-4 or similar) with specific prompt engineering to negotiate and plan.
- **Validation**: Inventory management case study demonstrating "near-human-level consensus".
- **Key Metric**: Success rate of consensus, reduction in bullwhip effect (inferred).

## 2. Assumptions & Limitations
- **Static Policies**: The LLM's behavior is defined by its pre-prompt and the base model's training. It doesn't "learn" or "evolve" its negotiation strategy over repeated interactions in a specialized way, other than basic in-context learning.
- **Token Efficiency**: Large-scale negotiation might be token-expensive.
- **Optimality**: While they reach *consensus*, it is not guaranteed to be *economically optimal* for the supply chain (e.g., maximizing total profit or minimizing total waste) compared to a highly tuned rule-based system or an optimized agent.
- **Complexity**: The paper focuses on consensus. Supply chains often involve adversarial or semi-cooperative scenarios where "consensus" isn't the only goal—strategic advantage or global optimization matters.

## 3. The Optimization Gap
- **Lack of Policy Evolution**: The widely used approach (including 2411.10184) relies on *fixed* prompt templates or "personas". There is no feedback loop to simple parameters of these personas (e.g., "aggressiveness", "patience", "concession_rate") based on simulation outcomes.
- **Hypothesis**: By treating the LLM's negotiation personality/parameters as a genome, we can use evolutionary algorithms (GA, PSO) to find the "perfect" negotiator for a specific supply chain topology.

## 4. Proposed Contribution
- **System**: A MAS simulation (Mesa) with Suppliers, Manufacturers, Retailers.
- **Novelty**: Wrapper around the LLM that exposes tunable parameters (alpha, beta, etc.) to an optimizer.
- **Comparison**:
    1.  **Rule-Based**: Standard Min/Max inventory policies.
    2.  **LLM (Vanilla)**: Standard prompt-based negotiation (like arXiv:2411.10184).
    3.  **LLM + Evolution**: Optimized negotiation parameters.

## 5. Implementation Requirements
- **Simulator**: Must support fast-forwarding for evolution (run thousands of episodes). LLM calls might be too slow for pure evolution, so we might need a "distilled" policy or a hybrid approach where we optimize meta-parameters that guide the LLM, or use lighter models. *Constraint Checklist: "must implement all 8 stages".*
