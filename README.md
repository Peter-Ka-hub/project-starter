# [Nazwa projektu]

> Szablon README. Zastąp pola w nawiasach i przykłady rzeczywistą treścią. Nie deklaruj funkcji ani poleceń, które nie istnieją. Instrukcja inicjalizacji: [START_HERE.md](START_HERE.md).

## Cel i status

[Problem, odbiorca, główny scenariusz, status projektu].

## Wymagania i szybki start

[Wersje środowiska, zależności, kroki instalacji, konfiguracji i uruchomienia od świeżego klonu].

## Polecenia

| Zadanie | Komenda |
|---|---|
| Instalacja | [rzeczywiste polecenie lub nie dotyczy] |
| Uruchomienie | [polecenie] |
| Testy | [polecenie] |
| Lint / format / typecheck | [polecenia lub nie dotyczy] |
| Build / wydanie | [polecenia lub nie dotyczy] |

## Konfiguracja, dane i wdrożenie

[Parametry, wartości domyślne, sekrety, lokalizacja danych, migracje, sposób wydania i ograniczenia].

## Dokumentacja

- [Cel](docs/PROJECT_BRIEF.md), [wymagania](docs/REQUIREMENTS.md), [architektura](docs/ARCHITECTURE.md), [roadmapa](docs/ROADMAP.md)
- [Standard procesu](PROJECT_PLAYBOOK.md), [instrukcje dla AI](AGENTS.md), [standardy techniczne](docs/standards/)

## Licencja i kontakt

[Właściciel określa prawa, licencję i kanał kontaktu. Nie zakładaj licencji open source.]

## Przykład (TaskCLI, wyłącznie ilustracja)

TaskCLI jest lokalnym narzędziem do obsługi listy zadań. Wariant minimalny w `templates/python-cli/` demonstruje walidację tytułu i testy. Wymaga Python 3.12, bez bibliotek zewnętrznych. Z katalogu przykładu uruchom `python -m src.app "Kupić mleko"` i `python -m unittest discover -s tests -v`. Przykład nie zapisuje zadań na dysku; nie jest kompletnym MVP.
