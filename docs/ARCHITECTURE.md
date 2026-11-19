# Architektura projektu

Cel: opisać aktualne lub proponowane granice systemu i zasady techniczne. Zaznacz, które fragmenty są planem, a które działają. Szczegóły decyzji zapisuj w ADR.

## Do uzupełnienia

- Status / wersja dokumentu: [plan / aktualne]
- Stack, wersje runtime, narzędzia: [wybory i powody]
- Moduły oraz odpowiedzialności: [granice, zależności]
- Przepływ danych i kontrakty: [wejścia, wyjścia, API, błędy]
- Model danych: [encje, walidacja, migracje, retencja]
- Granice zaufania i uprawnienia: [ryzyka, zabezpieczenia]
- Środowisko i dystrybucja: [lokalne, testowe, docelowe; Docker tylko jeżeli potrzebny]
- Kluczowe decyzje: [linki do ADR, kompromisy, pytania]

## Przykład: TaskCLI (plan, nie zaimplementowana architektura)

```mermaid
flowchart LR
    U[Użytkownik] --> C[CLI: parser]
    C --> D[Logika zadań]
    D --> S[Lokalny zapis JSON]
```

Python, jeden proces, brak serwera. Parser nie odpowiada za trwały zapis. Model zadania: id, tytuł. Tytuł jest niepusty, a zapis ma być odporny na przerwanie. Dane użytkownika pozostają lokalne. Docker opcjonalny jako przykład powtarzalnego uruchomienia, nie jako wymaganie dla użytkownika CLI.
