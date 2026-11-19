# Wymagania i kryteria akceptacji

Cel: źródło prawdy dla zachowania produktu. Nadaj stabilne ID, priorytet i mierzalne kryteria. Nie traktuj backlogu jako zatwierdzonego zakresu.

## Wymagania funkcjonalne

| ID | Potrzeba / zachowanie | Priorytet | Kryterium akceptacji |
|---|---|---|---|
| [FR-001] | [opis] | [MUST/SHOULD/IF NEEDED/LATER] | [warunek możliwy do sprawdzenia] |

## Wymagania niefunkcjonalne

[Wydajność i sposób pomiaru, dostępność, prywatność, bezpieczeństwo, kompatybilność, retencja danych; tylko adekwatne].

## Wyjątki i poza zakresem

[Przypadki błędów, ograniczenia, kwestie otwarte, elementy nieplanowane].

## Przykład: TaskCLI

- FR-001 MUST: dodawanie zadania. Mając pustą listę, po dodaniu niepustego tytułu użytkownik widzi zadanie; pusty tytuł zwraca czytelny błąd i nie zapisuje danych.
- FR-002 MUST: trwały zapis. Po ponownym uruchomieniu dodane zadanie nadal istnieje.
- NFR-001 MUST: operacje lokalne nie wymagają połączenia z siecią.
- LATER: synchronizacja między komputerami.
