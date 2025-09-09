from prometheus_client import Counter, make_asgi_app

request_counter = Counter('api_requests_total', 'Total API requests')
app = make_asgi_app()