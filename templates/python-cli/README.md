# Przykład techniczny: Python CLI

Cel: działający walking skeleton demonstrujący punkt wejścia, walidację, testy oraz opcjonalną konteneryzację i CI. Python 3.12, bez zależności zewnętrznych. Nie jest produktem z trwałym zapisem.

Z tego katalogu:

```sh
python -m src.app "Kupić mleko"
python -m unittest discover -s tests -v
```

Opcjonalny Docker (wymaga Docker Engine i Compose):

```sh
docker compose build
docker compose run --rm app "Kupić mleko"
docker compose run --rm --entrypoint python app -m unittest discover -s tests -v
```

Obraz jest przykładem deweloperskim: zawiera testy, nie ma serwera ani wolumenów. Przed produkcyjną dystrybucją oceń potrzebę obrazu, przypnij odpowiedni obraz bazowy według polityki projektu i zweryfikuj skany oraz działanie na platformie docelowej.

Jeśli chcesz przenieść przykład do katalogu głównego projektu, scal `src/`, `tests/`, `Dockerfile`, `compose.yaml`, `.dockerignore` i zmień główny README. Workflow `ci.yml.example` skopiuj do `.github/workflows/ci.yml` **w katalogu głównym repozytorium**, tylko jeśli ten kod też jest w katalogu głównym. Dostosuj wersję Python, akcje i kontrole; wersje akcji są ilustracją, nie deklaracją najnowszych wydań. Dodaj formatter/lint/typecheck, jeśli wynika to ze standardu projektu.

Przykład błędnego wejścia: `python -m src.app " "` zwraca komunikat i niezerowy kod wyjścia.
