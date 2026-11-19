# Reguły bezpieczeństwa

Cel: ograniczać ryzyko od pierwszego commita. Rozszerz standard o model zagrożeń i wymagania branżowe, jeśli projekt tego wymaga.

- Sekrety wyłącznie w uzgodnionym mechanizmie konfiguracji/sekretów; nigdy w Git, danych testowych, obrazie, logach i odpowiedziach AI. Wyciek oznacza unieważnienie/rotację sekretu, nie tylko usunięcie pliku.
- Waliduj dane przy przekraczaniu granic zaufania. Stosuj parametryzowane zapytania, bezpieczne API, właściwe kodowanie wyjścia tam, gdzie dotyczy.
- Uwierzytelnianie i autoryzacja to odrębne obowiązki; sprawdzaj prawo do operacji i zasobu po stronie zaufanej. Nadawaj najmniejsze niezbędne uprawnienia.
- Minimalizuj dane osobowe; określ retencję, dostęp, logowanie i usuwanie. Szyfruj transmisję oraz dane przechowywane zgodnie z ryzykiem.
- Aktualizuj zależności, weryfikuj pochodzenie i licencje. Stosuj skan sekretów i podatności stosownie do projektu. Nie publikuj niesprawdzonych artefaktów.
- Dla wdrożeń: oddziel środowiska, unikaj uprawnień root bez potrzeby, stosuj bezpieczne ustawienia i sprawdzaj odzyskiwanie danych.

## Ustawienia projektu

[Aktywa, granice zaufania, zagrożenia, właściciel ryzyka, mechanizmy kontroli i sposób zgłaszania].

## Przykład (TaskCLI)

Nie wysyłamy lokalnych tytułów zadań do usług zewnętrznych. Dane testowe są fikcyjne. Jeżeli pojawi się synchronizacja, przed wdrożeniem ustalamy uwierzytelnianie, autoryzację, sposób transportu i retencję danych.
