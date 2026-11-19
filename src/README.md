# Kod źródłowy

Cel: kod produktu według natywnej struktury języka/frameworka. Zmień lub usuń katalog, jeśli ekosystem używa innej konwencji. Nie twórz sztucznych warstw.

Przykład: `src/app.py` może zawierać punkt wejścia prostego CLI, a później `src/storage.py` trwały zapis. W większym systemie podział może być według funkcjonalności. Działający przykład jest w `templates/python-cli/`.
