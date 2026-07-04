class SymbioticRlaif:
    def trade(self, agent_a_demand, agent_b_supply):
        return min(agent_a_demand, agent_b_supply)