# Opcjonalne szablony techniczne

Cel: praktyczna demonstracja, nie obowiązkowe zależności dla każdego projektu. Kopiuj tylko potrzebne pliki i dostosuj do własnego stacku.

Przykład `python-cli/` jest małym rzeczywistym CLI Python 3.12, z testami standardowej biblioteki oraz opcjonalnymi Dockerfile/Compose i nieaktywnym przykładem CI GitHub Actions. Nie zawiera bazy danych i nie jest pełnym TaskCLI opisanym w dokumentacji. Nie wymaga lockfile, ponieważ nie ma zewnętrznych zależności.

Jeżeli budujesz aplikację Node, Java, .NET, Rust, Go, mobile itp., wybierz właściwy manifest, lockfile (jeśli obsługiwany), polecenia i obrazy. Włącz CI dopiero po skonfigurowaniu prawdziwych kontroli. Nie kopiuj całego katalogu technicznego na ślepo.
