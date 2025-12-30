
import random

class BaseNegotiator:
    def __init__(self):
        pass
    
    def negotiate(self, agent, partner):
        raise NotImplementedError

class RuleBasedNegotiator(BaseNegotiator):
    def __init__(self, reorder_point=20, target_stock=50, price_cap=15):
        self.reorder_point = reorder_point
        self.target_stock = target_stock
        self.price_cap = price_cap

    def negotiate(self, agent, partner):
        # Current logic for Retailer/Manufacturer
        if agent.inventory < self.reorder_point:
            qty = self.target_stock - agent.inventory
            price = 10 # Baseline fixed price
            if price <= self.price_cap:
                order = {"from": agent.unique_id, "qty": qty, "price": price}
                partner.receive_order(order)

class LLMNegotiator(BaseNegotiator):
    def __init__(self, policy_vector=None):
        """
        policy_vector: dict of gene values [0.0, 1.0] evolving the persona
        keys: alpha (aggressiveness), beta (patience), gamma (long-termism)
        """
        self.policy_vector = policy_vector or {
            "alpha": 0.5, 
            "beta": 0.5,
            "gamma": 0.5,
            "delta": 0.5,
            "theta": 0.5
        }
    
    def construct_system_prompt(self, agent):
        # The 'Genes' influence the prompt
        alpha = self.policy_vector['alpha']
        beta = self.policy_vector['beta']
        
        persona = "You are a Supply Chain Manager."
        if alpha > 0.7:
            persona += " You are aggressive and prioritize low costs above all."
        elif alpha < 0.3:
            persona += " You are cooperative and value long-term relationships."
            
        if beta > 0.7:
            persona += " You are patient and willing to wait for better deals."
        else:
            persona += " You are urgent and need stock immediately."
            
        return persona
        
    def negotiate(self, agent, partner):
        # 1. Construct Prompt
        system_prompt = self.construct_system_prompt(agent)
        state_desc = f"Inventory: {agent.inventory}, Cash: {agent.cash}, Backlog: {agent.backlog}"
        
        # 2. Call LLM (Mocked for this implementation unless API key provided)
        decision = self._mock_llm_call(system_prompt, state_desc)
        
        # 3. Parse Action
        if decision['action'] == 'ORDER':
            order = {"from": agent.unique_id, "qty": decision['qty'], "price": decision['price']}
            partner.receive_order(order)
            
    def _mock_llm_call(self, system_prompt, user_prompt):
        # Simulated LLM output logic based on gene influence
        # Higher alpha (aggressiveness) -> Lower price offers
        # Higher gamma -> Larger quantities (bulk)
        
        alpha = self.policy_vector['alpha']
        
        # Simple simulated logic
        qty = 30 # standard batch
        price = 12 - (alpha * 4) # Price between 8 and 12 based on aggressiveness
        
        return {"action": "ORDER", "qty": int(qty), "price": round(price, 2)}
