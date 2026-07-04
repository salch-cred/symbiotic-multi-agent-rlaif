from fastapi import FastAPI
from pydantic import BaseModel
from src.model import SymbioticRlaif
app = FastAPI()
sym = SymbioticRlaif()
class TradeData(BaseModel):
    agent_a_demand: float
    agent_b_supply: float
@app.post("/trade")
def trade(data: TradeData):
    return {"exchanged": sym.trade(data.agent_a_demand, data.agent_b_supply)}