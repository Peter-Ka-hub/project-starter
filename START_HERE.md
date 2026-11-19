# Jak korzystać z szablonu

To jest szkielet, nie gotowy produkt. Pliki `.md` zawierają instrukcje i przykłady, a wartości w nawiasach kwadratowych należy uzupełnić. Wspólny przykład dokumentacji to **TaskCLI**, lokalne narzędzie zadań. Przykłady nie są wymaganiami Twojego projektu.

## Pierwsze kroki

1. Skopiuj zawartość katalogu, łącznie z plikami ukrytymi, do nowego repozytorium. W istniejącym projekcie scal pliki ręcznie; nie nadpisuj konfiguracji, licencji, historii ani instrukcji agentów.
2. Przeczytaj `PROJECT_PLAYBOOK.md` i `AGENTS.md`. Jeśli Twoje narzędzie AI nie odczytuje AGENTS automatycznie, wskaż mu ten plik w ustawieniach lub pierwszym poleceniu.
3. Uzupełnij `docs/PROJECT_BRIEF.md` i `docs/REQUIREMENTS.md`; wybierz zakres pierwszego przepływu.
4. Uzupełnij `docs/ARCHITECTURE.md` i `docs/ROADMAP.md`. Zapisuj tylko istotne decyzje w `docs/adr/`.
5. Wybierz natywną strukturę, wersję środowiska, menedżer zależności i lockfile (jeśli obsługiwany). Przejrzyj `.gitignore`, `.editorconfig`, `.env.example`. Nie dodawaj pustych katalogów na zapas.
6. Usuń przykłady z dokumentacji, których nie potrzebujesz. Zaktualizuj README rzeczywistymi komendami. Jeśli chcesz, skorzystaj z `templates/python-cli/` jako demonstracji. Nie kopiuj go do projektu w innej technologii.
7. W nowym repo wykonaj `git init`, sprawdź `git status` i staged diff przed pierwszym commitem. Nie wersjonuj sekretów.
8. Skonfiguruj faktyczne testy, formatowanie, lint i CI adekwatnie do projektu; nie twórz pustych kontroli udających sukces. Przejdź przez `docs/checklists/FOUNDATION.md`.
9. Zbuduj pierwszy działający przepływ end-to-end, a następnie MVP w małych iteracjach. Przed wydaniem sprawdź `docs/checklists/RELEASE.md`.

## Co wykorzystać

| Element | Kiedy |
|---|---|
| README, AGENTS, PLAYBOOK, .gitignore | Od początku (AGENTS, gdy pracujesz z AI) |
| Brief, wymagania, architektura, roadmapa | Przed właściwą implementacją, w małym projekcie połącz je w README i usuń zbędne odnośniki |
| Standardy, Definition of Done | Od początku, dostosuj do skali |
| ADR | Gdy decyzja ma trwałe skutki |
| .env.example | Tylko gdy aplikacja czyta konfigurację z otoczenia |
| SECURITY, CONTRIBUTING, CHANGELOG | Zależnie od ryzyka, współpracy i wydań |
| GitHub CI, Docker | Jeżeli wynikają z technologii i sposobu pracy |
| Licencja | Świadomy wybór właściciela przed dystrybucją |

## Prompt startowy dla AI

Po skonfigurowaniu instrukcji i dokumentacji użyj [AI_START_PROMPT.md](AI_START_PROMPT.md). Zawiera pełny prompt uruchamiający pracę agenta w trybie AUTO, PLAN lub ZADANIE. Poniższy skrócony prompt również pozostaje dostępny.

## Przykładowe pierwsze polecenie dla AI

> Przeczytaj AGENTS.md, PROJECT_PLAYBOOK.md i dokumenty projektu. Odróżnij przykłady od wymagań. Ustal aktualny stan repozytorium, wskaż brakujące decyzje i zaproponuj minimalny plan inicjalizacji. Nie dodawaj technologii bez potrzeby. Po zatwierdzeniu istotnych decyzji przygotuj fundament oraz pierwszy testowalny przepływ. Udokumentuj rzeczywiste komendy i wyniki weryfikacji.

Po inicjalizacji usuń ten przewodnik oraz nieużywane `templates/`, jeżeli nie są już potrzebne. Nie dodawaj przykładowej licencji bez decyzji właściciela.
