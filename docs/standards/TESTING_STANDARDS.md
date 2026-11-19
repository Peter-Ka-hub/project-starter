# Standardy testowania

Cel: weryfikować zachowanie i zmniejszać ryzyko regresji. Dobieraj rodzaj testu do ryzyka; nie wymuszaj arbitralnego procentu pokrycia.

## Reguły

- Testy jednostkowe dla logiki, integracyjne dla istotnych granic (np. zapis do bazy), end-to-end lub smoke dla krytycznego przepływu.
- Dla naprawy błędu dodaj test regresji, jeśli wykonalne. Testuj poprawne, graniczne i błędne dane; przy uprawnieniach również odmowę dostępu.
- Testy mają być powtarzalne, niezależne od prywatnych danych i produkcji. Izoluj pliki, czas, sieć i stan. Nie zastępuj wszystkich realnych integracji mockami.
- Nie usuwaj nieprzechodzących kontroli bez uzasadnienia. Raportuj odrębnie awarie środowiska i błędy produktu.
- Uruchamiaj adekwatne testy lokalnie i w CI. Opisz rzeczywiste komendy i wymagania w README.

## Ustawienia projektu

[Runner, katalogi, sposób tworzenia danych testowych, wymagane kontrole w CI, ewentualny cel pokrycia uzasadniony ryzykiem].

## Przykład (TaskCLI)

```python
with self.assertRaises(ValueError):
    normalize_title("   ")
```

Testy MVP powinny dodatkowo sprawdzić, czy zapis i odczyt działają po ponownym uruchomieniu. W demonstracji `templates/python-cli/` są tylko testy walidacji i CLI; nie twierdzimy, że trwały zapis istnieje.
