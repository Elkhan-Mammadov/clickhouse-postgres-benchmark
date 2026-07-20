.PHONY: up down benchmark charts clean help

help:
	@echo "Available commands:"
	@echo "  make up         - Start Docker containers"
	@echo "  make down       - Stop Docker containers"
	@echo "  make benchmark  - Run benchmark"
	@echo "  make charts     - Generate benchmark charts"
	@echo "  make clean      - Remove generated results"

up:
	docker compose up -d

down:
	docker compose down

benchmark:
	python benchmark.py

charts:
	python scripts/generate_charts.py

clean:
	rm -rf results/*
	rm -rf reports/*.png
