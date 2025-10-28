.PHONY: init test lint coverage docker-build clean

init:
	pip install -r requirements.txt
	pre-commit install

test:
	pytest tests/ -v --cov=src

lint:
	flake8 src/ tests/
	black src/ tests/ --check

format:
	black src/ tests/

coverage:
	pytest tests/ --cov=src --cov-report=html

docker-build:
	docker build -t ims-cli:latest .

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name ".coverage" -delete
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type f -name "*.db" -delete