### setup

```bash
pip install -r requirements.txt
```

### run

```bash
uvicorn main:app --reload
```

### run prometheus

```bash
docker run -d -p 9090:9090 -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus
```
