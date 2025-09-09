import json
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from redis_adapter import pub
from metrics import request_counter, app as metrics_app

app = FastAPI()
app.mount("/metrics", metrics_app)

class CreditQuery(BaseModel):
    initial_capital: float = 2000000.0
    rates: list[float] = [0.2639, 0.2450, 0.22]
    payment_days: list[int] = [15, 30, 45, 60, 75]
    payment_amounts: list[float]
    query_day: int
    email: str

async def publish_query(data: dict):
    await pub.publish('credit_query', json.dumps(data))

@app.post("/credit_state")
async def handle_query(query: CreditQuery, background_tasks: BackgroundTasks):
    request_counter.inc()
    data = query.dict()
    background_tasks.add_task(publish_query, data)
    return {"status": "Query published for processing"}