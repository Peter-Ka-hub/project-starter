# Checklista fundamentu projektu

Cel: kontrola gotowości do rozbudowy funkcjonalności. Nie jest wymogiem, aby wszystkie czynności poprzedzały eksperyment lub prototyp. Zaznacz N/A dla elementów nieadekwatnych.

- [ ] Cel, główny scenariusz, MVP i kryteria akceptacji ustalone.
- [ ] Stack, wersje runtime, minimalna architektura i ryzyka ustalone.
- [ ] Git, .gitignore, README, kopia zdalna lub backup przygotowane.
- [ ] Zależności i lockfile (jeśli obsługiwany), konfiguracja oraz sekrety obsłużone.
- [ ] Świeży klon uruchamia się według README.
- [ ] Minimalny test/smoke działa; kontrole jakości i CI skonfigurowane odpowiednio do projektu.
- [ ] Docker, magazyn danych, migracje i autoryzacja przygotowane, jeśli potrzebne na tym etapie.
- [ ] Pierwszy przepływ end-to-end działa; dopiero teraz rozbudowujemy funkcjonalności.

Przykład: lokalny TaskCLI bez sieci nie potrzebuje serwera, Redis ani autoryzacji online; potrzebuje działającego CLI i testów. Trwały zapis jest wymaganiem MVP i powinien pojawić się wraz z odpowiednim przepływem, nie jako infrastruktura na zapas.
