.DEFAULT_GOAL := help

COMPOSE = docker compose
APP_NAME = testproject

.PHONY: help up down restart build logs shell status clean

help:
	@echo ""
	@echo "Usage: make <target>"
	@echo ""
	@echo "  up        Build (if needed) and start the app in the background"
	@echo "  down      Stop and remove containers"
	@echo "  restart   Restart the running containers"
	@echo "  build     Force rebuild the Docker image"
	@echo "  logs      Tail container logs"
	@echo "  shell     Open a shell inside the web container"
	@echo "  status    Show container health and port info"
	@echo "  clean     Remove containers, images, and volumes"
	@echo ""

up:
	$(COMPOSE) up -d --build
	@echo "App running at http://localhost:5000"

down:
	$(COMPOSE) down

restart:
	$(COMPOSE) restart

build:
	$(COMPOSE) build --no-cache

logs:
	$(COMPOSE) logs -f

shell:
	$(COMPOSE) exec web sh

status:
	$(COMPOSE) ps

clean:
	$(COMPOSE) down --rmi all --volumes --remove-orphans
