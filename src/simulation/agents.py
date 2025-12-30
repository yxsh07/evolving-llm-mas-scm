
import mesa
import numpy as np
from .config import *

class BaseSCMAgent(mesa.Agent):
    def __init__(self, unique_id, model, role):
        super().__init__(model)
        self.unique_id = unique_id
        self.role = role
        self.inventory = INITIAL_INVENTORY
        self.cash = INITIAL_CASH
        self.backlog = 0
        self.orders_placed = []  # Requests sent to upstream
        self.orders_received = [] # Requests received from downstream
        
        # Policy hook (can be rule-based or LLM-based)
        self.negotiation_policy = None 

    def step(self):
        pass

class Retailer(BaseSCMAgent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model, "Retailer")
        self.demand_history = []
    
    def step(self):
        # 1. Generate Stochastic Customer Demand
        demand = max(0, int(np.random.normal(DEMAND_MEAN, DEMAND_STD)))
        self.demand_history.append(demand)
        
        # 2. Fulfill Demand
        fulfilled = min(self.inventory, demand + self.backlog)
        self.inventory -= fulfilled
        self.backlog = (demand + self.backlog) - fulfilled
        
        # Revenue
        self.cash += fulfilled * SELLING_PRICE
        self.cash -= (self.inventory * HOLDING_COST) + (self.backlog * BACKORDER_COST)
        
        # 3. Restock Decision (Negotiation/Ordering)
        # Identify upstream manufacturer
        manufacturers = [a for a in self.model.schedule.agents if isinstance(a, Manufacturer)]
        if manufacturers:
            partner = manufacturers[0] # Simplification: Single Source
            self.initiate_negotiation(partner)
            
    def initiate_negotiation(self, partner):
        # Default Logic: Rule-based (s, S) policy if no sophisticated policy exists
        if self.negotiation_policy:
            self.negotiation_policy.negotiate(self, partner)
        else:
            # Simple reorder point logic
            REORDER_POINT = 20
            TARGET_STOCK = 50
            if self.inventory < REORDER_POINT:
                qty = TARGET_STOCK - self.inventory
                # Direct order (no negotiation in baseline)
                order = {"from": self.unique_id, "qty": qty, "price": 10} # Fixed price logic for baseline
                partner.receive_order(order)

class Manufacturer(BaseSCMAgent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model, "Manufacturer")
        self.production_queue = []
    
    def receive_order(self, order):
        self.orders_received.append(order)
        
    def step(self):
        # 1. Process Received Orders (Production Planning)
        # This is where negotiation with Supplier happens or Production Scheduling
        
        total_qty_needed = sum([o['qty'] for o in self.orders_received])
        
        # 2. Production
        # Assume 1 unit raw material = 1 unit product
        possible_production = min(self.inventory, total_qty_needed)
        self.inventory -= possible_production
        
        # 3. Fulfillment / Shipping
        # For simplicity in this step, we fulfill immediately logic-wise, 
        # but in real delayed SCM we would put in a shipping queue.
        # Here we just update cash/inventory.
        
        for order in self.orders_received:
            qty = order['qty']
            if possible_production >= qty:
                # Full fill
                possible_production -= qty
                # Send goods -> In a real simulation, this takes 'TRANSIT_TIME'. 
                # manipulating other agent's state directly for MVP
                requester = self.model.get_agent_by_id(order['from'])
                requester.inventory += qty 
                requester.cash -= qty * order['price']
                self.cash += qty * order['price']
            else:
                pass # Partial fill not implemented for MVP
        
        self.orders_received = [] # Clear daily queue
        
        # 4. Restock Raw Materials
        suppliers = [a for a in self.model.schedule.agents if isinstance(a, Supplier)]
        if suppliers:
            self.initiate_negotiation(suppliers[0])
            
    def initiate_negotiation(self, partner):
        if self.negotiation_policy:
            self.negotiation_policy.negotiate(self, partner)
        else:
             if self.inventory < 30:
                 qty = 60
                 order = {"from": self.unique_id, "qty": qty, "price": 5}
                 partner.receive_order(order)

class Supplier(BaseSCMAgent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model, "Supplier")
        self.inventory = 10000 # Infinite Source effectively
        
    def receive_order(self, order):
        self.orders_received.append(order)
        
    def step(self):
        # Always fulfill logic for Supplier
        for order in self.orders_received:
             qty = order['qty']
             requester = self.model.get_agent_by_id(order['from'])
             requester.inventory += qty
             requester.cash -= qty * order['price']
             self.cash += qty * order['price']
             
        self.orders_received = []
