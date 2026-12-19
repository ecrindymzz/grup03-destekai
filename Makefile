MODEL ?= qwen2.5:3b

kur:
	pip install -r api/requirements.txt pytest

model:
	docker compose up -d ollama
	docker compose exec ollama ollama pull $(MODEL)

demo:
	docker compose up -d --build
	docker compose ps
	curl -sf http://localhost:8080/api/saglik

degerlendir:
	python degerlendirme/degerlendir.py

test:
	pytest -v

durdur:
	docker compose down