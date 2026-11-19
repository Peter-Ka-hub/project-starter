# Skrypty pomocnicze (opcjonalnie)

Cel: powtarzalne automatyzacje, których nie zapewnia już narzędzie budowania. Opisz argumenty, wymagania, skutki uboczne i kody wyjścia. Domyślnie nie wykonuj destrukcyjnych operacji.

Przykład: skrypt `check.sh` mógłby uruchamiać `python -m unittest discover -s tests -v` i kończyć się kodem testów (`exec python -m unittest discover -s tests -v`). Nie twórz go, jeśli bezpośrednia komenda wystarcza. Usuń katalog, jeśli zbędny.
