#!/bin/bash

echo "🚀 Starting FastAPI Observability Stack..."

# Navigate to monitoring directory
cd monitoring

# Clean up any existing containers
echo "🧹 Cleaning up existing containers..."
docker-compose down -v

# Build and start all services
echo "🔨 Building and starting services..."
docker-compose up --build -d

echo "⏳ Waiting for services to start..."
sleep 15

# Check if services are running
echo "📊 Service Status:"
docker-compose ps

echo "
🎉 Stack is ready!

📱 Access URLs:
- FastAPI App: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin)
- Loki: http://localhost:3100

🔥 Generate some traffic:
curl http://localhost:8000/trace

📈 Or use hey for load testing:
hey -z 30s -q 5 http://localhost:8000/trace
"
