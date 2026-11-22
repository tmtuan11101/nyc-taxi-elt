.PHONY: up down restart ps logs

up:
	docker compose up -d

down:
	docker compose down
restart:
	docker compose down
	docker compose up -d
ps:
	docker compose ps
logs:
	docker compose logs -f
