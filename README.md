# Monitor a Web Server using Prometheus + Grafana

## Overview
This project monitors a Flask web server using Prometheus and Grafana.

## Steps to Run
1. Build and start all containers:
   ```bash
   docker-compose up --build
   ```

2. Open the following URLs:
   - Web App → http://localhost:5000
   - Prometheus → http://localhost:9090
   - Grafana → http://localhost:3000 (login: admin / admin)
   - Node Exporter → http://localhost:9100/metrics

3. Generate traffic:
   ```bash
   for i in {1..50}; do curl -s http://localhost:5000/ >/dev/null; sleep 0.5; done
   ```

4. In Grafana:
   - Add Prometheus as data source (http://prometheus:9090)
   - Create panels for request rate, latency, CPU, and memory usage.

## Troubleshooting
- **Targets DOWN** → Check service names in prometheus.yml
- **Grafana no data** → Verify Prometheus scraping
- **Node-exporter permission errors** → Run with `sudo` if needed

## Interview Questions
- How Prometheus scrapes metrics?
- Counter vs Gauge vs Histogram
- How to alert on high latency?
- What does Node Exporter collect?
