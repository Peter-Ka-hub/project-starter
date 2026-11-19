# ADR-[numer]: [tytuł]

- Status: [proponowana / zaakceptowana / odrzucona / zastąpiona]
- Data: [YYYY-MM-DD]
- Powiązania: [wymagania, decyzje]

## Kontekst
[Co wymusza decyzję?]
## Opcje
[Co najmniej rozsądne alternatywy, koszty i ryzyka; jeśli brak alternatyw, dlaczego?]
## Decyzja
[Co i dlaczego; kto zatwierdził, jeśli ma to znaczenie.]
## Konsekwencje
[Korzyści, ograniczenia, ryzyka, przesłanki ponownego rozważenia.]

## Przykład (ilustracja)

ADR-0001, status proponowana: lokalny zapis JSON dla TaskCLI. JSON jest prosty i bez zewnętrznych zależności; SQLite daje transakcje i lepszą współbieżność. Wybór JSON dla jednego procesu pod warunkiem bezpiecznego zapisu. Ponowna ocena przy równoległych zapisach lub rosnącym modelu danych.
