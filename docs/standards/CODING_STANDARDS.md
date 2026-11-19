# Standardy kodowania

Cel: spójność i utrzymywalność bez niepotrzebnych abstrakcji. Uzupełnij konkretne narzędzia, wersje i polecenia w README.

## Reguły

- Stosuj natywne konwencje języka, istniejący styl i formatter; preferuj jednoznaczne nazwy, małe spójne funkcje i jasne granice odpowiedzialności.
- Waliduj wejścia; nie ukrywaj wyjątków, nie ignoruj niepowodzeń, nie loguj sekretów. Oddziel logikę od efektów ubocznych, gdy poprawia to testowalność.
- Zależności dodawaj, gdy rozwiązują realny problem; sprawdzaj licencję, utrzymanie i bezpieczeństwo. Wersjonuj manifesty i lockfile zgodnie z ekosystemem.
- Nie twórz abstrakcji wyłącznie dla hipotetycznych funkcji. Nie mieszaj formatowania całego repo ze zmianą funkcjonalną.
- Dokumentuj publiczne kontrakty, nietrywialne decyzje i nieoczywiste ograniczenia; nie powtarzaj komentarzem tego, co mówi kod.

## Projektowe ustawienia

- Formatter i lint: [narzędzie, konfiguracja, komenda]
- Typy / kompilator: [narzędzie, tryb, komenda]
- Konwencje i publiczne API: [reguły właściwe dla stacku]

## Przykład (Python)

```python
def normalize_title(title: str) -> str:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Tytuł nie może być pusty")
    return cleaned
```

Funkcja ma jeden cel, jawne wejście i przewidywalny błąd. Nie wymaga dodatkowej klasy ani biblioteki.
