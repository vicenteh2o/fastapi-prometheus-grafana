### setup

```bash
pip install -r requirements.txt
```

### run

```bash
uvicorn main:app --reload
```

### run prometheus (run on default docker network)

```bash
docker run -d -p 9090:9090 -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus
```

### run grafana (run on default docker network)

```bash
docker run -d -p 3000:3000 grafana/grafana
```

### conect grafana to prometheus (run on same docker network)

```bash
docker network create fastapi-monitoring

docker run -d --name prometheus --network fastapi-monitoring -p 9090:9090 -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus

docker run -d --name grafana --network fastapi-monitoring -p 3000:3000 grafana/grafana
```
