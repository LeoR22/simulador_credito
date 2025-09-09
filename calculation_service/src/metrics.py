from prometheus_client import Counter, Gauge, start_http_server
from threading import Thread

# Ejemplo para calculation
computation_counter = Counter('computations_total', 'Total computations')
computation_time_gauge = Gauge('computation_time_seconds', 'Computation time')

# Inicia el servidor en un thread separado
def start_metrics_server():
    start_http_server(8000)  # Puerto expuesto
Thread(target=start_metrics_server, daemon=True).start()