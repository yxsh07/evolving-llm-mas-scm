
import mesa
import random
from .agents import Supplier, Manufacturer, Retailer
from .config import *

class SimpleScheduler:
    def __init__(self, model):
        self.model = model
        self.agents = []
    def add(self, agent):
        self.agents.append(agent)
    def step(self):
        random.shuffle(self.agents)
        for agent in self.agents:
            agent.step()

class SCMModel(mesa.Model):
    def __init__(self, mode="RULE_BASED", policy_map=None):
        super().__init__()
        self.mode = mode
        self.policy_map = policy_map or {}
        self.schedule = SimpleScheduler(self)
        self.running = True
        
        # Create Agents
        self.agent_map = {}
        self.next_agent_id = 0
        
        # Suppliers
        for _ in range(NUM_SUPPLIERS):
            a = Supplier(self.next_id(), self)
            self.schedule.add(a)
            self.agent_map[a.unique_id] = a
            
        # Manufacturers
        for _ in range(NUM_MANUFACTURERS):
            a = Manufacturer(self.next_id(), self)
            self.schedule.add(a)
            self.agent_map[a.unique_id] = a
            
        # Retailers
        for _ in range(NUM_RETAILERS):
            a = Retailer(self.next_id(), self)
            self.schedule.add(a)
            self.agent_map[a.unique_id] = a
            
        self.datacollector = mesa.DataCollector(
            model_reporters={
                "Total_Cash": lambda m: sum([a.cash for a in m.schedule.agents]),
                "Total_Inventory": lambda m: sum([a.inventory for a in m.schedule.agents])
            },
            agent_reporters={
                "Cash": "cash",
                "Inventory": "inventory",
                "Backlog": "backlog"
            }
        )
        
    def step(self):
        self.datacollector.collect(self)
        self.schedule.step()
        
    def get_agent_by_id(self, agent_id):
        return self.agent_map.get(agent_id)
        
    def next_id(self):
        self.next_agent_id += 1
        return self.next_agent_id
