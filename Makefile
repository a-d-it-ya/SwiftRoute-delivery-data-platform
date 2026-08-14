.PHONY: help up down logs test generate stream consume dbt api dashboard

help:
	@echo "make up          Start Docker Compose services"
	@echo "make down        Stop Docker Compose services"
	@echo "make logs        Tail all service logs"
	@echo "make test        Run pytest"
	@echo "make generate    Generate and load 30 days of historical data"
	@echo "make stream      Start the streaming producer"
	@echo "make consume     Start the Kafka consumer"
	@echo "make dbt         Run dbt build and tests"
	@echo "make api         Run FastAPI locally"
	@echo "make dashboard   Run Streamlit locally"

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f

test:
	pytest

generate:
	python -m src.data_generator.batch --days 30 --load

stream:
	python -m src.data_generator.streaming

consume:
	python -m src.kafka.consumer

dbt:
	cd dbt && dbt build --profiles-dir .

api:
	uvicorn src.api.main:app --host 0.0.0.0 --port $${API_PORT:-8000}

dashboard:
	streamlit run dashboard/app.py --server.port $${DASHBOARD_PORT:-8501}

