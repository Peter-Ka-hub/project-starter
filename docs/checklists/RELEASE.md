# Checklista wydania

Cel: kontrolować gotowość MVP i kolejnych wersji. Dostosuj do sposobu dystrybucji i ryzyka.

- [ ] Krytyczne scenariusze oraz kryteria MVP/wydania zweryfikowane.
- [ ] Testy, build, skany i review adekwatne do ryzyka zakończone.
- [ ] Artefakt instalacyjny/pakiet/obraz sprawdzony w docelowym środowisku.
- [ ] Konfiguracja i sekrety produkcyjne bezpiecznie przygotowane; dostęp ograniczony.
- [ ] Migracje, backup i odtwarzanie przetestowane, jeśli projekt przechowuje istotne dane.
- [ ] Strategia wycofania wydania lub naprawy określona; monitoring i alerty tam, gdzie konieczne.
- [ ] Dokumentacja, wersja, changelog, licencja i obowiązki dystrybucyjne zweryfikowane.
- [ ] Publikacja / wdrożenie autoryzowane. Smoke test po wydaniu oraz odpowiedzialność za incydenty ustalone.

Przykład: wydanie TaskCLI wymaga sprawdzenia uruchomienia i odczytu poprzednich danych po aktualizacji. Nie wymaga load balancera ani monitoringu serwera, którego nie ma.
