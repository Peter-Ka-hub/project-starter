# Roadmapa i stan prac

Cel: uporządkować priorytety i zależności. Aktualizuj po osiągnięciu istotnych rezultatów. Nie uznawaj zadań za zakończone bez dowodów.

| ID | Zadanie / rezultat | Zależności | Status | Dowód / kryterium |
|---|---|---|---|---|
| [T-001] | [rezultat] | [ID lub brak] | [todo/doing/blocked/done] | [test, commit, decyzja] |

## Zalecana kolejność

1. Brief i ryzyka → minimalna architektura.
2. Repozytorium, odtwarzalne uruchomienie, jakość i CI stosownie do potrzeb.
3. Walking skeleton: pierwszy rzeczywisty, testowalny przepływ.
4. MVP: kolejne wymagania według wartości i zależności.
5. Stabilizacja, wydanie, utrzymanie; iteruj na podstawie informacji zwrotnej.

## Przykład: TaskCLI (wszystkie statusy ilustracyjne)

| ID | Zadanie | Zależności | Status | Kryterium |
|---|---|---|---|---|
| T-01 | Fundament Python i test runner | brak | todo | świeży klon uruchamia smoke test |
| T-02 | Dodanie tytułu (część FR-001) | T-01 | todo | poprawny tytuł przyjęty, pusty odrzucony |
| T-03 | Zapis i odczyt (FR-002) | T-02 | todo | restart nie traci zadania |
| T-04 | Wydanie MVP | T-03 | todo | checklisty i testy udokumentowane |
