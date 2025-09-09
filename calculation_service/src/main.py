import asyncio
import json
from domain.use_cases import CalculateCreditStateUseCase
from adapters.redis_adapter import psub, pub
from metrics import computation_counter, computation_time_gauge, start_metrics_server

start_metrics_server()
async def reader():
    async with psub as p:
        await p.subscribe('credit_query')
        while True:
            message = await p.get_message(ignore_subscribe_messages=True)
            await asyncio.sleep(0)
            if message:
                computation_counter.inc()
                with computation_time_gauge.time():
                    data = json.loads(message['data'])
                    use_case = CalculateCreditStateUseCase()
                    result = use_case.execute(data)
                    result['email'] = data['email']
                    result['query_day'] = data['query_day']  # Agregado para fixer "N/A"
                    await pub.publish('credit_result', json.dumps(result))

if __name__ == '__main__':
    asyncio.run(reader())