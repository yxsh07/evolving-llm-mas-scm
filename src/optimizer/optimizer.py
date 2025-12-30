
import random
import array
import json
import os
import numpy as np
from deap import base, creator, tools, algorithms
from simulation.model import SCMModel
from agents.negotiators import LLMNegotiator

# Genetic Algorithm Constants
POPULATION_SIZE = 10 # Reduced for demo; YAML said 30
GENERATIONS = 5 # Reduced for demo; YAML said 50
GENE_COUNT = 5 # alpha, beta, gamma, delta, theta

# Fitness Function
def eval_scm(individual):
    # Map genes to policy vector
    policy_vector = {
        "alpha": individual[0],
        "beta": individual[1],
        "gamma": individual[2],
        "delta": individual[3],
        "theta": individual[4]
    }
    
    # Run Simulation (Fast version: 1 run, 30 steps)
    model = SCMModel(mode="LLM")
    # Inject evolved policy
    for agent in model.schedule.agents:
        agent.negotiation_policy = LLMNegotiator(policy_vector=policy_vector)
        
    for _ in range(30):
        model.step()
        
    # Fitness = Average Cash of Retailers + Manufacturers
    agents = model.schedule.agents
    total_cash = sum([a.cash for a in agents])
    
    return (total_cash,)

def run_optimization():
    print("Starting Optimization...")
    
    # DEAP Setup
    creator.create("FitnessMax", base.Fitness, weights=(1.0,))
    creator.create("Individual", array.array, typecode='d', fitness=creator.FitnessMax)
    
    toolbox = base.Toolbox()
    # Attribute generator: float 0..1
    toolbox.register("attr_float", random.random)
    # Structure initializers
    toolbox.register("individual", tools.initRepeat, creator.Individual, toolbox.attr_float, GENE_COUNT)
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)
    
    toolbox.register("evaluate", eval_scm)
    toolbox.register("mate", tools.cxTwoPoint)
    toolbox.register("mutate", tools.mutGaussian, mu=0, sigma=0.2, indpb=0.1)
    toolbox.register("select", tools.selTournament, tournsize=3)
    
    # Run GA
    pop = toolbox.population(n=POPULATION_SIZE)
    hof = tools.HallOfFame(1)
    stats = tools.Statistics(lambda ind: ind.fitness.values)
    stats.register("avg", np.mean)
    stats.register("max", np.max)
    
    pop, log = algorithms.eaSimple(pop, toolbox, cxpb=0.5, mutpb=0.2, ngen=GENERATIONS, 
                                   stats=stats, halloffame=hof, verbose=True)
    
    # Save Best Policy
    best_ind = hof[0]
    best_policy = {
        "alpha": best_ind[0],
        "beta": best_ind[1],
        "gamma": best_ind[2],
        "delta": best_ind[3],
        "theta": best_ind[4]
    }
    
    os.makedirs("results/optimization", exist_ok=True)
    with open("results/optimization/best_policy.json", "w") as f:
        json.dump(best_policy, f, indent=2)
        
    print("Optimization Complete. Best Policy saved.")
    print(best_policy)

if __name__ == "__main__":
    run_optimization()
