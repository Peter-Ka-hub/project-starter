# Definition of Done (DoD)

Cel: zdefiniować, kiedy zmiana jest gotowa do przekazania lub scalenia. Zależnie od projektu część punktów jest nieistotna; oznacz N/A z uzasadnieniem.

- [ ] Kryteria akceptacji spełnione, zakres nie został rozszerzony bez uzgodnienia.
- [ ] Kod zgodny z architekturą i standardami; przejrzano diff i wpływ na istniejące funkcje.
- [ ] Istotne przypadki i regresje pokryto testami; adekwatne testy przechodzą.
- [ ] Lint, format check, typecheck i build przechodzą, jeżeli obowiązują.
- [ ] Nie wprowadzono sekretów, zbędnych uprawnień ani niezaakceptowanych ryzyk.
- [ ] Dokumentacja, konfiguracja, kontrakty i migracje są aktualne, jeśli zmiana ich dotyczy.
- [ ] CI i review zakończone, jeśli są wymagane. Raport wskazuje niewykonane kontrole i blokery; nie oznaczaj ich jako zaliczone.

## Przykład raportu (fikcyjny)

FR-001 / walidacja tytułu: dodano sprawdzanie i test błędnego wejścia. `python -m unittest discover -s tests -v` — 4/4 OK (przykładowy wynik). Migracje: N/A. Build kontenera: nie uruchomiono, brak Docker; jeżeli wymagany przez kryteria wydania, zadanie wydaniowe pozostaje otwarte.
