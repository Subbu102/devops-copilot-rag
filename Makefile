.help: Show this help message
help:
	@echo "DevOps Copilot RAG - Available Commands"
	@echo ""
	@echo "Installation & Setup:"
	@echo "  make install       - Install dependencies"
	@echo "  make setup         - Setup environment"
	@echo ""
	@echo "Development:"
	@echo "  make dev           - Run development server"
	@echo "  make test          - Run tests"
	@echo "  make lint          - Run linting"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build  - Build Docker image"
	@echo "  make docker-up     - Start Docker Compose"
	@echo "  make docker-down   - Stop Docker Compose"
	@echo ""
	@echo "Kubernetes:"
	@echo "  make k8s-deploy    - Deploy to Kubernetes"
	@echo "  make k8s-delete    - Delete Kubernetes deployment"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean         - Clean cache and build files"
	@echo "  make format        - Format code with black"
	@echo ""

.PHONY: install
install:
	pip install -r requirements.txt

.PHONY: setup
setup: install
	cp .env.example .env
	mkdir -p logs
	mkdir -p vector_store/chroma_db

.PHONY: dev
dev:
	python main.py

.PHONY: test
test:
	pytest tests/ -v --cov=app

.PHONY: lint
lint:
	flake8 app/ tests/
	black --check app/ tests/

.PHONY: format
format:
	black app/ tests/

.PHONY: docker-build
docker-build:
	docker build -t devops-copilot-rag:latest .

.PHONY: docker-up
docker-up:
	docker-compose up -d

.PHONY: docker-down
docker-down:
	docker-compose down

.PHONY: docker-logs
docker-logs:
	docker-compose logs -f app

.PHONY: k8s-deploy
k8s-deploy:
	kubectl apply -f kubernetes/

.PHONY: k8s-delete
k8s-delete:
	kubectl delete -f kubernetes/

.PHONY: k8s-logs
k8s-logs:
	kubectl logs -f deployment/devops-copilot

.PHONY: clean
clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf build/
	rm -rf dist/

.DEFAULT_GOAL := help
