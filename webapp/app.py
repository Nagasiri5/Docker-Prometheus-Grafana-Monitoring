from flask import Flask, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time, random

app = Flask(__name__)

REQUEST_COUNT = Counter('webapp_http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'http_status'])
REQUEST_LATENCY = Histogram('webapp_request_latency_seconds', 'Latency of requests in seconds', ['endpoint'])

@app.route('/')
def hello():
    start = time.time()
    time.sleep(random.uniform(0.01, 0.3))
    latency = time.time() - start
    REQUEST_LATENCY.labels(endpoint='/').observe(latency)
    REQUEST_COUNT.labels(method='GET', endpoint='/', http_status='200').inc()
    return "Hello — Prometheus + Grafana monitoring demo!"

@app.route('/slow')
def slow():
    start = time.time()
    time.sleep(0.7)
    latency = time.time() - start
    REQUEST_LATENCY.labels(endpoint='/slow').observe(latency)
    REQUEST_COUNT.labels(method='GET', endpoint='/slow', http_status='200').inc()
    return "This was slow"

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
