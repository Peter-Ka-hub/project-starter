# Project Playbook — standard budowania projektów od zera

> Uniwersalny przewodnik planowania, inicjalizacji, implementacji, testowania, wdrażania i utrzymania oprogramowania. Domyślny standard dla projektów indywidualnych i zespołowych, niezależnie od języka programowania.

## Spis treści

1. [Zasady nadrzędne](#1-zasady-nadrzędne)
2. [Optymalna kolejność prac](#2-optymalna-kolejność-prac)
3. [Etapy i kryteria ukończenia](#3-etapy-i-kryteria-ukończenia)
4. [Struktura repozytorium](#4-struktura-repozytorium)
5. [Standardy techniczne](#5-standardy-techniczne)
6. [Docker — kiedy i jak wdrażać](#6-docker--kiedy-i-jak-wdrażać)
7. [Dostosowanie do rodzaju projektu](#7-dostosowanie-do-rodzaju-projektu)
8. [Czego nie wdrażać przedwcześnie](#8-czego-nie-wdrażać-przedwcześnie)
9. [Checklisty kontrolne](#9-checklisty-kontrolne)
10. [Szablony i przykłady](#10-szablony-i-przykłady)

## 1. Zasady nadrzędne

Celem fundamentu technicznego jest przyspieszenie rozwoju produktu, a nie tworzenie infrastruktury dla samej infrastruktury. Nie istnieje jeden zestaw narzędzi optymalny dla każdego projektu. Istnieje natomiast powtarzalny proces podejmowania decyzji oraz minimalny standard jakości.

### Klasyfikacja wymagań

- **MUST** — obowiązkowy standard dla utrzymywanego projektu; wyjątki wymagają świadomej decyzji.
- **SHOULD** — zalecane w typowym projekcie; można uprościć w prototypie lub małym narzędziu.
- **IF NEEDED** — wdrażane, gdy wynika to z wymagań produktu, ryzyka lub sposobu uruchamiania.
- **LATER** — dopiero po pojawieniu się uzasadnionej potrzeby.

### Reguły podejmowania decyzji

- **KISS:** wybieraj najprostsze rozwiązanie spełniające wymagania.
- **YAGNI:** nie implementuj funkcji i infrastruktury na zapas.
- **DRY:** unikaj powielania tej samej wiedzy biznesowej; nie wymuszaj abstrakcji dla przypadkowo podobnego kodu.
- **Separation of concerns:** rozdzielaj odpowiedzialności, nie mnożąc niepotrzebnych warstw.
- **Secure by design:** bezpieczeństwo, prywatność i zarządzanie sekretami uwzględniaj od początku.
- **Reproducibility:** inny programista i CI powinni móc odtworzyć środowisko projektu.
- **Small batches:** wprowadzaj małe, testowalne i odwracalne zmiany.
- **Evolutionary architecture:** zaczynaj od minimalnej architektury i rozwijaj ją na podstawie rzeczywistych potrzeb.
- **Measure before optimizing:** optymalizuj na podstawie pomiarów, nie przypuszczeń.

**Najważniejsza reguła:** im droższa i trudniejsza do odwrócenia decyzja, tym wcześniej należy ją przeanalizować. Im łatwiejsza do zmiany, tym mniej warto ją projektować na zapas.

## 2. Optymalna kolejność prac

| Etap | Zakres | Rezultat |
| --- | --- | --- |
| 0 | Cel, użytkownicy, zakres i ograniczenia | Krótki brief projektu |
| 1 | Technologie, architektura, ryzyka | Minimalny plan techniczny |
| 2 | Repozytorium, zależności, konfiguracja | Powtarzalne uruchomienie |
| 3 | Jakość kodu, testy i CI | Automatyczna weryfikacja zmian |
| 4 | Pierwszy działający przepływ end-to-end | Walking skeleton |
| 5 | Fundamenty domenowe i budowa MVP | Produkt realizujący główny cel |
| 6 | Stabilizacja i gotowość do wydania | Bezpieczny, testowalny release |
| 7 | Wdrożenie lub dystrybucja | Produkt dostępny dla odbiorców |
| 8 | Utrzymanie i rozwój | Systematyczna poprawa produktu |

```mermaid
flowchart TD
    A[0. Cel i zakres] --> B[1. Decyzje techniczne]
    B --> C[2. Repozytorium i środowisko]
    C --> D[3. Testy i CI]
    D --> E[4. Pierwszy przepływ end-to-end]
    E --> F[5. MVP: małe iteracje]
    F --> G[6. Gotowość do wydania]
    G --> H[7. Wdrożenie lub dystrybucja]
    H --> I[8. Utrzymanie i feedback]
    I --> F
    E -. Weryfikacja założeń .-> B
```

Etapy opisują preferowaną kolejność zależności, nie sztywny proces waterfall. Testowanie, bezpieczeństwo, dokumentowanie i integracja trwają przez cały cykl. W projekcie o wysokim ryzyku konieczne mogą być dodatkowe analizy, formalne przeglądy i niezależna walidacja przed implementacją lub wydaniem.

## 3. Etapy i kryteria ukończenia

### Etap 0 — Cel i zakres

**Zanim zaczniesz implementację, ustal:**

- MUST: jaki problem rozwiązujesz i dla kogo;
- MUST: jeden główny scenariusz użycia oraz kryterium sukcesu;
- MUST: zakres pierwszej użytecznej wersji i świadomie wykluczone funkcje;
- SHOULD: wymagania niefunkcjonalne — bezpieczeństwo, prywatność, dostępność, wydajność, koszt;
- IF NEEDED: ograniczenia prawne, licencyjne, branżowe i wymagania dotyczące danych;
- SHOULD: największe niewiadome i sposób ich sprawdzenia.

**Rezultat:** `README.md` lub krótki `docs/PROJECT_BRIEF.md` i uporządkowany backlog. W małym projekcie wystarczy kilka akapitów. Jeżeli najważniejszą niewiadomą jest wykonalność techniczna, wykonaj ograniczony eksperyment (spike) i nie traktuj jego kodu automatycznie jako podstawy produkcyjnej.

**Kryterium przejścia:** potrafisz wyjaśnić, po co powstaje projekt, co ma zrobić pierwsza wersja i jak sprawdzisz, że działa.

### Etap 1 — Technologie i minimalna architektura

- MUST: wybierz język, środowisko uruchomieniowe, narzędzie budowania i menedżer zależności.
- SHOULD: wybierz dojrzałe biblioteki i framework adekwatny do skali oraz kompetencji zespołu.
- SHOULD: określ granice modułów, przepływ danych i zewnętrzne integracje.
- IF NEEDED: wybierz bazę danych, sposób przechowywania plików, model uwierzytelniania i uprawnień.
- IF NEEDED: określ platformę docelową, konteneryzację, ograniczenia sprzętowe i strategię wdrażania.
- SHOULD: zapisz trudne do odwrócenia decyzje jako ADR (Architecture Decision Record).
- IF NEEDED: przeprowadź modelowanie zagrożeń i sprawdź możliwość spełnienia krytycznych wymagań.

Domyślnie dla aplikacji biznesowej wybierz jeden wdrażalny moduł lub modularny monolit. Mikroserwisy wprowadzaj, jeśli ich niezależne wdrażanie i utrzymanie daje konkretną korzyść. Dla biblioteki, aplikacji mobilnej czy prostego skryptu zastosuj właściwy dla nich model architektury.

**Rezultat:** zwięzły opis architektury, opcjonalnie diagram i ADR. Nie projektuj szczegółowo wszystkich przyszłych funkcji.

**Kryterium przejścia:** wiadomo, jak uruchomić projekt, gdzie będzie działał i jak podzielona będzie odpowiedzialność kodu. Ryzyka blokujące są sprawdzone albo jawnie zapisane.

### Etap 2 — Inicjalizacja repozytorium i środowiska

| Element | Priorytet | Cel |
| --- | --- | --- |
| Git i pierwszy commit | MUST | Historia zmian i możliwość ich cofnięcia |
| `.gitignore` przed pierwszym commitem | MUST | Wykluczenie sekretów, cache i artefaktów |
| `README.md` | MUST | Cel, wymagania, instrukcja uruchomienia |
| Manifest zależności i narzędzie budowania | MUST, jeśli występują | Przewidywalny proces instalacji i budowania |
| Lockfile lub równoważny mechanizm | MUST, jeśli obsługiwany | Powtarzalne rozwiązywanie zależności |
| Wersja środowiska uruchomieniowego | MUST | Zgodność środowisk |
| Zdalne repozytorium lub równoważny backup | SHOULD | Odzyskiwanie kodu i współpraca |
| `.env.example` lub opis konfiguracji | IF NEEDED | Jawna lista wymaganych parametrów, bez sekretów |
| `.editorconfig` | SHOULD | Spójne podstawowe ustawienia edytora |
| `Dockerfile`, `compose.yaml`, `.dockerignore` | IF NEEDED | Powtarzalne środowisko kontenerowe |
| `LICENSE` / informacja o prawach | MUST przed dystrybucją | Jasne warunki korzystania z kodu |

Ustal proste komendy instalacji, uruchomienia, testowania, sprawdzania jakości i budowania. Mogą to być natywne polecenia ekosystemu albo `make`, `just` lub skrypty, jeśli faktycznie ułatwiają pracę. Nie wprowadzaj dodatkowego runnera wyłącznie dla jednolitego wyglądu poleceń.

**Rezultat:** repozytorium z minimalną uruchamialną aplikacją, nawet jeśli na razie wyświetla tylko komunikat startowy.

**Kryterium przejścia:** świeży klon repozytorium da się uruchomić zgodnie z README, bez nieudokumentowanych kroków i ręcznych zmian kodu.

### Etap 3 — Automatyczna kontrola jakości

| Mechanizm | Priorytet | Minimalny zakres |
| --- | --- | --- |
| Formatter | SHOULD | Automatyczne formatowanie kodu |
| Linter | SHOULD | Reguły dopasowane do języka |
| Kontrola typów / kompilacja | SHOULD | Statyczna weryfikacja, jeśli dostępna |
| Test runner | MUST | Co najmniej jeden sensowny test lub smoke test |
| CI | SHOULD; MUST w projekcie zespołowym lub wydawanym regularnie | Czysta instalacja, analiza, testy i build, jeśli dotyczy |
| Skan sekretów i zależności | SHOULD | Wczesne wykrywanie wycieków i znanych podatności |
| Pre-commit hooks | IF NEEDED | Szybka lokalna informacja zwrotna |
| Ochrona głównej gałęzi | IF NEEDED | Wymagane testy i review przed scaleniem |

Minimalny CI powinien wykonywać te same polecenia, które działają lokalnie. Nie duplikuj reguł w kilku niezależnych skryptach. Pipeline dla niezaufanych zmian nie powinien mieć dostępu do sekretów produkcyjnych ani zbędnych uprawnień.

**Rezultat:** łatwo sprawdzić, czy zmiana spełnia podstawowe standardy, jeszcze przed jej scaleniem.

**Kryterium przejścia:** celowo wprowadzony błąd w teście powoduje niepowodzenie kontroli jakości; poprawny commit przechodzi w czystym środowisku.

### Etap 4 — Walking skeleton: pierwszy pionowy przepływ

Zaimplementuj najprostszy fragment, który przechodzi przez rzeczywiste granice aplikacji. Nie buduj najpierw całego backendu, potem całej bazy, a dopiero na końcu interfejsu.

Przykład aplikacji webowej:

```text
Interfejs użytkownika → API → logika biznesowa → baza danych
                      ← odpowiedź i obsługa błędu ←
```

Dla CLI będzie to polecenie z wejściem, przetwarzaniem i wynikiem. Dla biblioteki — publiczna funkcja użyta przez przykładowego konsumenta. Dla projektu danych — pobranie małej próbki, transformacja i walidacja wyniku.

- MUST: pierwszy użyteczny przepływ działa end-to-end.
- IF NEEDED: skonfiguruj bazę danych i pierwszą migrację, konfigurację usług, podstawowe logowanie i obsługę błędów.
- IF NEEDED: wdroż uwierzytelnianie oraz autoryzację przed udostępnieniem chronionych funkcji lub danych.
- SHOULD: automatyczny test najważniejszego przepływu.
- SHOULD: wcześnie sprawdź próbny build i docelowy sposób uruchamiania lub dystrybucji.

**Rezultat:** pierwsza działająca wersja techniczna, nie pełne MVP.

**Kryterium przejścia:** można zademonstrować przepływ i wykryć awarię na jego najważniejszej granicy.

### Etap 5 — Implementacja MVP

MVP to najmniejsza wersja produktu wystarczająca do sprawdzenia jego głównej wartości. Nie oznacza pominięcia krytycznych zasad bezpieczeństwa.

Dla każdej funkcjonalności stosuj pętlę:

1. Określ przypadek użycia i kryteria akceptacji.
2. Zaprojektuj tylko potrzebny kontrakt, model danych i interfejs.
3. Wprowadź migracje i zmiany konfiguracji, jeżeli są potrzebne.
4. Dodaj testy zachowania (przed implementacją lub podczas niej).
5. Zaimplementuj najmniejszy kompletny fragment funkcji.
6. Sprawdź przypadki błędne, uprawnienia, granice i regresje.
7. Uruchom kontrolę jakości, uzupełnij dokumentację i scal zmianę.
8. Zweryfikuj wartość z użytkownikiem lub na podstawie ustalonych kryteriów.

**Definition of Done dla funkcji:**

- działa zgodnie z kryteriami akceptacji;
- testy najważniejszych zachowań przechodzą;
- nie zawiera znanych blokujących błędów ani wycieków sekretów;
- obsługuje istotne błędy i nie narusza granic uprawnień;
- zmiany konfiguracji, kontraktów i danych są udokumentowane;
- spełnia uzgodnione wymagania dotyczące review oraz CI.

**Kryterium MVP:** odbiorca może zrealizować główny scenariusz użycia od początku do końca.

### Etap 6 — Stabilizacja i gotowość do wydania

- MUST: przetestuj krytyczne ścieżki i regresje oraz popraw blokujące błędy.
- MUST: zweryfikuj produkcyjną konfigurację i zależności; nie używaj ustawień debugowania publicznie.
- MUST: sprawdź bezpieczeństwo odpowiednie do ryzyka (sekrety, uprawnienia, walidacja, podatności).
- IF NEEDED: zadbaj o TLS, limity żądań, politykę retencji danych i ochronę prywatności.
- IF NEEDED: wykonaj testy migracji, kopii zapasowej i odtworzenia danych.
- IF NEEDED: sprawdź wymagania wydajnościowe, dostępnościowe i kompatybilność platform.
- SHOULD: przygotuj wersjonowany artefakt, instrukcję release oraz listę zmian.
- SHOULD: przygotuj sposób wycofania wydania lub naprawy do przodu; cofnięcie kodu nie zawsze cofa migrację danych.
- IF NEEDED: zbuduj minimalny monitoring i alerty dla krytycznych awarii.

Testy akceptacyjne wykonaj na środowisku lub artefakcie reprezentatywnym dla wydania. Osobne środowisko staging jest opcjonalne dla małych projektów, ale wskazane przy istotnym ryzyku.

**Kryterium przejścia:** artefakt jest odtwarzalny, najważniejsze ryzyka są obsłużone, a procedura reakcji na nieudane wydanie jest znana.

### Etap 7 — Wdrożenie lub dystrybucja

- Aplikacja serwerowa: wdroż wersjonowany artefakt, skonfiguruj sekrety i zależności, wykonaj migracje według ustalonego planu, sprawdź zdrowie i krytyczny przepływ po wdrożeniu.
- Biblioteka / CLI: opublikuj pakiet lub binaria, udokumentuj instalację, kompatybilność i sposób aktualizacji.
- Desktop / mobile: przygotuj właściwy pakiet, podpisywanie, kanał dystrybucji i test instalacji na wspieranych platformach.
- Projekt danych: opublikuj wersjonowany pipeline, model lub wyniki wraz z instrukcją odtworzenia i wymaganiami dotyczącymi danych.

Automatyzuj dostarczanie stopniowo. CI jest kontrolą integracji; CD może oznaczać automatyczne przygotowanie wydania albo automatyczne wdrożenie — to odrębne decyzje.

**Kryterium przejścia:** odbiorca ma dostęp do produktu, a podstawowy scenariusz działa w docelowym środowisku.

### Etap 8 — Utrzymanie i rozwój

- Zbieraj feedback oraz metryki powiązane z celem produktu.
- Aktualizuj zależności i środowisko uruchomieniowe w kontrolowany sposób.
- Usuwaj podatności zgodnie z ryzykiem i utrzymuj procedury odzyskiwania danych.
- Analizuj błędy, awarie i koszty; priorytetyzuj techniczny dług na podstawie wpływu.
- Rozwijaj architekturę, gdy obecna przestaje spełniać mierzalne wymagania.
- Aktualizuj README, kontrakty i ADR, gdy zmieniają się założenia.
- Planuj wygaszanie funkcji, migracje i zakończenie wsparcia w razie potrzeby.

## 4. Struktura repozytorium

### 4.1. Minimalna struktura

```text
project/
├── src/                 # Kod źródłowy; nazwa zależna od ekosystemu
├── tests/               # Testy, chyba że konwencja przewiduje testy przy kodzie
├── .gitignore
├── README.md
├── [manifest]           # Manifest zależności / konfiguracja budowania
└── [lockfile]           # Jeżeli ekosystem go obsługuje i projekt go wymaga
```

Do tego dodaj konfigurację formatowania, lintera i testów zgodną z ekosystemem. Nawiasy kwadratowe oznaczają symboliczne nazwy, a nie pliki do utworzenia dosłownie.

### 4.2. Rozszerzona struktura aplikacji

```text
project/
├── src/
│   ├── modules/                 # Funkcje / obszary domenowe
│   │   └── example/
│   │       ├── ...              # Logika, interfejsy, testy wg potrzeby
│   ├── shared/                  # Rzeczy rzeczywiście współdzielone
│   └── ...                      # Punkt wejścia i składanie aplikacji
├── tests/
│   ├── integration/             # Granice usług, baza, adaptery
│   └── e2e/                     # Krytyczne scenariusze
├── docs/
│   ├── ARCHITECTURE.md
│   └── adr/
│       └── 0001-initial-architecture.md
├── scripts/                     # Powtarzalne zadania projektowe
├── config/                      # Konfiguracja jawna, bez sekretów
├── migrations/                  # Gdy używasz bazy z migracjami
├── .github/
│   └── workflows/
│       └── ci.yml               # Przykład dla GitHub Actions
├── .editorconfig
├── .gitignore
├── .env.example                 # Jeśli aplikacja korzysta z konfiguracji środowiska
├── .dockerignore                # Jeśli konteneryzacja
├── Dockerfile                   # Jeśli konteneryzacja
├── compose.yaml                 # Jeśli potrzebna koordynacja usług
├── README.md
├── LICENSE                     # Jeśli projekt ma przyjęte warunki licencyjne
└── CHANGELOG.md                 # Gdy utrzymujesz historię wydań
```

Manifest i lockfile oraz konfiguracje narzędzi z wariantu minimalnego nadal obowiązują. Powyższe katalogi są opcjonalnymi miejscami na realne elementy — nie twórz pustych `shared/`, `docs/`, `scripts/` czy `config/` bez potrzeby.

Preferuj istniejące konwencje frameworka zamiast narzucania mu własnej struktury. Grupuj pliki według funkcji, kiedy moduły stanowią naturalne granice; przy małej aplikacji prosty podział według warstw może być wystarczający. Nie zmuszaj każdej funkcji do posiadania osobnego kontrolera, serwisu, repozytorium i zestawu interfejsów.

### 4.3. Monorepo — gdy kilka części rozwija się wspólnie

```text
project/
├── apps/
│   ├── web/
│   └── api/
├── packages/
│   ├── contracts/               # Rzeczywiście współdzielone kontrakty
│   └── ...
├── docs/
├── scripts/
├── .github/workflows/
├── compose.yaml                 # Jeśli potrzebny lokalny zestaw usług
├── .gitignore
└── README.md
```

Każda aplikacja lub pakiet ma konfigurację potrzebną do niezależnego budowania; manifesty i lockfile mogą być wspólne albo osobne zgodnie z przyjętym narzędziem workspace. Monorepo nie oznacza mikroserwisów. Osobne repozytoria wybieraj, gdy uzasadniają je niezależne cykle wydawnicze, uprawnienia lub własność zespołów.

### 4.4. Co trzymać w Git

| W repozytorium | Poza repozytorium |
| --- | --- |
| Kod, testy, dokumentacja | Prawdziwe klucze API, hasła, tokeny, klucze prywatne |
| Manifesty, odpowiednie lockfile | Lokalne środowiska i katalogi zależności |
| Jawna konfiguracja i szablony | Prywatne konfiguracje zawierające sekrety |
| Migracje i schematy | Zrzuty produkcyjnych baz oraz prywatne dane |
| Konfiguracja CI i budowania | Cache, logi, typowe artefakty buildów |
| Małe, legalne i nieszkodliwe dane testowe | Duże artefakty, modele i dane w odpowiednim magazynie |

Wyjątki dotyczą np. świadomie wersjonowanego kodu generowanego lub vendoringu. Nie ignoruj automatycznie lockfile. Jeżeli sekret trafił do Git, samo jego skasowanie z ostatniego commitu nie wystarczy — unieważnij lub obróć sekret i podejmij odpowiednie działania dotyczące historii oraz kopii repozytorium.

## 5. Standardy techniczne

### 5.1. Konfiguracja i sekrety

- Oddziel kod od konfiguracji zależnej od środowiska.
- Przechowuj wyłącznie przykładowe, nieszkodliwe wartości w `.env.example`.
- Waliduj wymaganą konfigurację podczas startu aplikacji, nie dopiero w chwili awarii funkcji.
- Korzystaj z bezpiecznego magazynu sekretów lub mechanizmu platformy wdrożeniowej w środowisku produkcyjnym.
- Stosuj minimalne uprawnienia oraz osobne dane dostępowe dla różnych środowisk.
- Nie umieszczaj sekretów w kodzie, obrazach kontenerowych, logach ani artefaktach CI.

### 5.2. Zależności i budowanie

- Korzystaj z jednego uzgodnionego menedżera zależności dla danego ekosystemu.
- Zapisz wspieraną wersję języka oraz narzędzi; użyj mechanizmów ekosystemu do jej odtwarzania.
- W instalacji aplikacji i CI respektuj lockfile. Dla publicznych bibliotek deklaruj kompatybilny zakres wersji zgodnie z konwencjami ekosystemu.
- Dodawaj zależności tylko wtedy, kiedy koszt ich utrzymania jest mniejszy niż koszt alternatywy.
- Aktualizuj zależności regularnie i weryfikuj aktualizacje testami.
- Buduj wersjonowane artefakty z kontrolowanego źródła; w miarę możliwości promuj ten sam artefakt między środowiskami.

### 5.3. Testy

| Rodzaj | Co sprawdza | Kiedy stosować |
| --- | --- | --- |
| Jednostkowe | Logikę i reguły biznesowe w izolacji | Od pierwszej istotnej logiki |
| Integracyjne | Współdziałanie z bazą, API, plikami i adapterami | Od pierwszej integracji |
| End-to-end | Najważniejsze scenariusze użytkownika | Od pierwszego kompletnego przepływu |
| Smoke | Czy aplikacja startuje i podstawowy przepływ odpowiada | Od pierwszej uruchamialnej wersji |
| Wydajnościowe / bezpieczeństwa | Konkretne ryzyka i wymagania | Zależnie od ryzyka, przed krytycznymi wydaniami |

Testuj zachowanie, nie szczegóły implementacji. Priorytetyzuj reguły biznesowe, uprawnienia, dane, operacje nieodwracalne i miejsca wcześniejszych awarii. Pokrycie kodu jest wskaźnikiem pomocniczym, a nie gwarancją jakości. Nie narzucaj arbitralnego celu 100%. Testy powinny być powtarzalne i nie korzystać z prawdziwych danych produkcyjnych.

### 5.4. Błędy i obserwowalność

- Ustal wspólny sposób raportowania błędów na granicach aplikacji.
- Rozróżniaj błędy użytkownika, spodziewane błędy domenowe i awarie systemu.
- Nie ujawniaj wewnętrznych szczegółów wyjątków publicznym klientom.
- W usługach stosuj logi z poziomami ważności i kontekstem; nie zapisuj haseł, tokenów ani nadmiarowych danych osobowych.
- W CLI rozdzielaj wynik od diagnostyki i stosuj odpowiednie kody wyjścia.
- Dodawaj identyfikatory żądań, metryki, śledzenie rozproszone, alerty lub inne narzędzia tylko tam, gdzie odpowiadają na potrzeby diagnostyczne.

### 5.5. Dane i bezpieczeństwo

- Waliduj niezaufane dane na granicach systemu; stosuj parametryzowane zapytania do bazy i bezpieczne API bibliotek.
- Egzekwuj autoryzację po stronie zaufanej, również na poziomie konkretnych zasobów; uwierzytelnienie to nie autoryzacja.
- Korzystaj z dojrzałych mechanizmów kryptograficznych zamiast tworzyć własne.
- Jeśli posiadasz bazę danych, wersjonuj jej schemat i migracje od pierwszej zmiany.
- Definiuj ograniczenia integralności danych oraz transakcje adekwatne do operacji.
- Jeśli dane są istotne, określ retencję, procedurę backupu i testuj odtwarzanie; sam backup nie gwarantuje odzyskania danych.
- Minimalizuj zakres zbieranych danych i ekspozycję usług.
- Ustal model zagrożeń, wymagania i kryteria blokujące wydanie odpowiednie do ryzyka aplikacji.

### 5.6. Git, współpraca i wydania

Domyślny model dla małego zespołu to główna gałąź `main`, krótkotrwałe gałęzie robocze, małe pull requesty i regularna integracja. W projekcie indywidualnym dopuszczalne są bezpośrednie commity do `main`, o ile kontrola jakości i możliwość cofnięcia zmian pozostają zachowane.

Stosuj czytelne komunikaty commitów i nie łącz niepowiązanych zmian. Conventional Commits, SemVer, automatyczny changelog i release automation są przydatne, ale nie muszą być wdrożone we wszystkich projektach. SemVer ma sens szczególnie wtedy, gdy produkt udostępnia wersjonowany publiczny kontrakt.

### 5.7. Dokumentacja

README powinien być punktem wejścia do projektu. Zawiera cel, wymagania, instrukcję uruchomienia, polecenia testów, potrzebną konfigurację i odnośniki do dokumentacji szczegółowej. Nie duplikuj informacji, które mają inne wiarygodne źródło w repozytorium.

Dokumentuj kontrakty, uzasadnienia nieoczywistych decyzji oraz procedury, których nie da się łatwo odczytać z kodu. Aktualizuj dokumentację w tym samym pull requeście, który zmienia opisywane zachowanie.

## 6. Docker — kiedy i jak wdrażać

Jeśli wiesz, że Docker będzie częścią docelowego procesu uruchamiania, wdroż jego minimalny wariant podczas etapu 2, a nie dopiero po MVP. Jeśli potrzebę konteneryzacji dopiero rozważasz, nie dodawaj go automatycznie.

| Etap | Zalecane działania |
| --- | --- |
| Fundament | Minimalny `Dockerfile`, `.dockerignore`, Compose przy kilku usługach, jawne wersje środowiska |
| Walking skeleton | Sprawdzenie sieci usług, gotowości zależności, migracji i trwałości danych |
| MVP | Wygodny lokalny workflow, testy, szybkie budowanie, hot reload jeśli przydatny |
| Przed wydaniem | Produkcyjny artefakt, minimalne uprawnienia, kontrola podatności, sekrety, healthchecki gdy potrzebne |
| Utrzymanie | Aktualizacje obrazów, backupy danych, pomiary wydajności, optymalizacja kosztów |

Od początku unikaj kopiowania sekretów do obrazu, nieuzasadnionego uruchamiania jako root i niepotrzebnego wystawiania portów. Wieloetapowy build zastosuj od razu, jeśli upraszcza poprawne oddzielenie zależności budowania od uruchomieniowych; nie jest obowiązkowy dla każdego obrazu.

Dobre domyślne podejście do aplikacji webowej: umożliwiaj lokalne uruchomienie kodu natywnie, a bazę danych i pozostałe zależne usługi uruchamiaj w Dockerze, jeżeli to ułatwia rozwój. Pełny Compose jest wartościowy, gdy pozwala całemu zespołowi odtworzyć stos aplikacji. Nie utrzymuj dwóch metod uruchamiania, jeśli nie ma z nich korzyści.

Przykładowe polecenia dla projektu z Compose (wymagają rzeczywistej, dopasowanej konfiguracji):

```bash
docker compose up --build
docker compose logs -f
docker compose down
```

`docker compose down -v` może usunąć wolumeny zarządzane przez Compose i zapisane w nich dane. Nie traktuj go jako standardowej komendy zatrzymywania aplikacji. Pamiętaj, że kontenery, obrazy i wolumeny nie zastępują kopii zapasowych.

## 7. Dostosowanie do rodzaju projektu

| Typ projektu | Szczególnie ważne od początku | Zwykle niepotrzebne na starcie |
| --- | --- | --- |
| Skrypt / CLI | Powtarzalne uruchomienie, argumenty, obsługa błędów, testy, dystrybucja | Docker, baza, serwer, rozbudowane CI/CD |
| Frontend | Menedżer pakietów, lockfile, build, dostępność, kontrakty API | Własny backend, Docker dla statycznego hostingu |
| Backend / API | Walidacja, autoryzacja jeśli wymagana, testy integracji, kontrakt API | Mikroserwisy, rozproszony tracing, broker zdarzeń |
| Full-stack | Pierwszy przepływ UI–API–dane, migracje, spójne środowisko | Kubernetes, wiele niezależnych repozytoriów bez uzasadnienia |
| Desktop / mobile | Docelowe platformy, cykl budowania, instalacja, uprawnienia | Konteneryzacja aplikacji końcowej dla odbiorcy |
| Biblioteka / SDK | Publiczne API, kompatybilność, testy, przykłady użycia, pakowanie | Baza, infrastruktura serwerowa |
| Data / ML / AI | Pochodzenie i wersje danych, powtarzalne eksperymenty, metryki, ewaluacja, prywatność | Rozbudowana platforma MLOps bez potwierdzonej potrzeby |
| Embedded / IoT | Sprzęt, ograniczenia pamięci i czasu, testy na platformie, bezpieczne aktualizacje | Typowy webowy stos narzędzi jako domyślny fundament |
| System krytyczny lub regulowany | Analiza ryzyka, śledzenie wymagań, walidacja, procedury i zgodność | Ogólny proces MVP jako jedyne kryterium gotowości |

Dla projektu AI uwzględnij również rozdzielenie danych treningowych i ewaluacyjnych, wersjonowanie modelu, promptów i parametrów, jeśli są istotne, oraz sposób pomiaru jakości odpowiedzi. W systemach niedeterministycznych oprócz klasycznych testów potrzebne mogą być zbiory ewaluacyjne i tolerancje wyników.

## 8. Czego nie wdrażać przedwcześnie

| Rozwiązanie | Uzasadniony moment wdrożenia |
| --- | --- |
| Mikroserwisy | Niezależne wdrażanie, skalowanie lub odpowiedzialność zespołów daje mierzalną korzyść |
| Kubernetes | Rzeczywiste wymagania orkiestracji przewyższają koszt utrzymania platformy |
| Redis / cache | Pomiary lub wymagania ujawniają konkretne zastosowanie cache, sesji lub kolejek |
| Kafka / broker zdarzeń | Wymagania asynchroniczności, trwałości i przepustowości uzasadniają rozwiązanie |
| CQRS / Event Sourcing | Złożoność domeny i wymagania dotyczące odczytu lub historii uzasadniają koszt |
| Osobny silnik wyszukiwania | Mechanizmy obecnego magazynu nie spełniają potrzeb wyszukiwania |
| Zaawansowane IaC | Infrastruktura wymaga powtarzalnego i kontrolowanego zarządzania |
| Rozbudowany monitoring | Większa liczba usług lub wymagania operacyjne uzasadniają kolejne narzędzia |
| Własny framework | Istniejące mechanizmy nie rozwiązują powtarzalnego, rzeczywistego problemu |
| Wielowarstwowe abstrakcje | Rozdział odpowiedzialności lub możliwość wymiany adaptera przynosi realną korzyść |

Nie odkładaj podstaw bezpieczeństwa, ochrony danych ani testów krytycznych operacji pod pretekstem YAGNI. Odkładaj zbędną złożoność, a nie odpowiedzialność.

## 9. Checklisty kontrolne

### A. Przed rozpoczęciem właściwej implementacji

- [ ] Cel projektu, odbiorca i zakres pierwszej wersji są określone.
- [ ] Wybrano technologie, platformę i minimalną architekturę.
- [ ] Największe ryzyka zostały zidentyfikowane; niewiadome blokujące są sprawdzone.
- [ ] Git jest zainicjalizowany, a `.gitignore` gotowy przed dodaniem plików.
- [ ] README zawiera wymagania oraz instrukcję instalacji i uruchomienia.
- [ ] Wersje narzędzi i zależności są odtwarzalne (lockfile, jeśli dotyczy).
- [ ] Konfiguracja i sekrety są rozdzielone od kodu, jeśli projekt ich używa.
- [ ] Istnieje działający punkt wejścia do aplikacji.
- [ ] Projekt ma prostą strukturę zgodną z ekosystemem.
- [ ] Formatter, linter i kontrola typów są skonfigurowane, jeśli właściwe dla stosu.
- [ ] Test runner wykonuje przynajmniej jeden sensowny test.
- [ ] CI działa w czystym środowisku, jeśli wymagany.
- [ ] Docker jest skonfigurowany, jeśli jest częścią uzgodnionego sposobu uruchamiania.
- [ ] Zdalne repozytorium lub inna kopia kodu jest dostępna.

**Bramka startowa:** świeży klon daje się uruchomić, a podstawową jakość można sprawdzić powtarzalnym poleceniem. Nie czekaj z pierwszym działającym kodem na ukończenie wszystkich zalecanych elementów.

### B. Przed uznaniem MVP za gotowe

- [ ] Główny scenariusz użytkownika działa end-to-end.
- [ ] Kryteria akceptacji MVP są spełnione.
- [ ] Istotna logika biznesowa oraz krytyczne integracje są przetestowane.
- [ ] Walidacja, obsługa błędów i uprawnienia działają odpowiednio do ryzyka.
- [ ] Schemat i migracje danych są odtwarzalne, jeśli dotyczy.
- [ ] Proces budowania i uruchamiania jest udokumentowany.
- [ ] Znane ograniczenia i dalsze priorytety są zapisane.
- [ ] Nie ma znanych blokujących błędów lub nieakceptowalnych ryzyk.

### C. Przed produkcją lub publicznym wydaniem

- [ ] Artefakt wydania został zbudowany z kontrolowanej wersji kodu.
- [ ] Testy i kontrole jakości przechodzą.
- [ ] Konfiguracja produkcyjna nie ujawnia sekretów ani wewnętrznych błędów.
- [ ] Sprawdzono zależności, uprawnienia i istotne zagrożenia.
- [ ] Przetestowano instalację lub wdrożenie na platformie docelowej.
- [ ] Przetestowano backup i odtworzenie, jeśli projekt utrzymuje istotne dane.
- [ ] Procedura migracji i wycofania wydania lub naprawy jest znana.
- [ ] Monitoring, logi i alerty odpowiadają wymaganiom utrzymania, jeśli dotyczy.
- [ ] Spełniono wymagania dotyczące licencji, prywatności i innych ograniczeń, jeśli dotyczy.
- [ ] Ustalono, kto reaguje na problemy po wydaniu.

### D. Dla każdej zmiany

- [ ] Zmiana ma jasno określony cel i kryteria akceptacji.
- [ ] Kod jest możliwie prosty i nie wprowadza nieuzasadnionych zależności.
- [ ] Testy obejmują istotne zachowania i regresje.
- [ ] Nie dodano sekretów, nadmiarowych uprawnień ani nowych ryzyk bez ich oceny.
- [ ] Zaktualizowano dokumentację, konfigurację i migracje, jeśli potrzebne.
- [ ] Kontrole jakości przechodzą, a review zostało wykonane, jeśli wymagane.

## 10. Szablony i przykłady

### 10.1. Minimalny README

````markdown
# Nazwa projektu

Krótki opis problemu, odbiorcy i celu.

## Wymagania

- Język i wspierana wersja środowiska
- Narzędzia oraz zależne usługi

## Szybki start

1. Sklonuj repozytorium.
2. Zainstaluj zależności według lockfile lub instrukcji projektu.
3. Przygotuj konfigurację lokalną, jeśli potrzebna.
4. Uruchom zależne usługi i migracje, jeśli potrzebne.
5. Uruchom aplikację.

Podaj rzeczywiste polecenia dla tego projektu, platformy i stosu.

## Rozwój

- Uruchamianie:
- Testy:
- Lint / format / typecheck:
- Build:

## Konfiguracja

Opis wymaganych parametrów, wartości domyślnych i bezpiecznej obsługi sekretów.

## Architektura

Krótki opis modułów i odnośnik do dokumentacji, jeśli istnieje.

## Wydanie / wdrożenie

Sposób przygotowania i uruchomienia wersji docelowej.

## Licencja

Warunki korzystania z projektu, jeśli zostały określone.
````

### 10.2. Przykładowy `.gitignore`

Dostosuj do języka, narzędzi i zasad zespołu. To nie jest uniwersalny komplet wzorców.

```gitignore
# Konfiguracja lokalna i potencjalne sekrety
.env
.env.*
!.env.example

# Lokalna diagnostyka i artefakty
*.log
.DS_Store

# Przykładowe środowiska i katalogi zależności (jeśli dotyczy)
.venv/
__pycache__/
node_modules/

# Typowe wyniki budowania (jeśli nie są celowo wersjonowane)
dist/
build/
coverage/
```

### 10.3. Przykładowy `.env.example`

```dotenv
APP_ENV=development
APP_PORT=8080
# Wartość użytkownik konfiguruje lokalnie; nigdy nie wpisuj prawdziwego sekretu.
EXTERNAL_API_TOKEN=
```

Dodaj wyłącznie zmienne rzeczywiście obsługiwane przez projekt. Dla różnych środowisk używaj jawnych, bezpiecznych ustawień domyślnych. Powyższe nazwy są przykładowe.

### 10.4. Szablon ADR

```markdown
# ADR-0001: Tytuł decyzji

- Status: proponowana / zaakceptowana / zastąpiona
- Data: YYYY-MM-DD

## Kontekst
Jaki problem rozwiązujemy i jakie mamy ograniczenia?

## Rozważane opcje
Rozwiązanie A, B oraz istotne kompromisy.

## Decyzja
Co wybieramy i dlaczego?

## Konsekwencje
Korzyści, koszty, ryzyka oraz warunki ponownego rozważenia decyzji.
```

### 10.5. Kontrakt poleceń projektowych

Poniższe nazwy oznaczają zadania, nie faktycznie istniejące polecenia. Zmapuj je na narzędzia projektu i opisz w README.

| Zadanie | Oczekiwane działanie |
| --- | --- |
| `setup` | Odtworzenie lokalnych zależności i przygotowanie środowiska |
| `dev` | Uruchomienie trybu programistycznego |
| `test` | Uruchomienie uzgodnionego zestawu automatycznych testów |
| `lint` | Statyczne sprawdzenie kodu |
| `format` | Formatowanie kodu według uzgodnionych reguł |
| `check` | Kontrole jakości (bez nieoczekiwanych zmian w plikach) |
| `build` | Przygotowanie artefaktu do uruchomienia lub dystrybucji |
| `start` | Uruchomienie gotowego artefaktu w trybie docelowym |
| `migrate` | Zastosowanie migracji danych zgodnie z przyjętą procedurą |

Nie każdy projekt potrzebuje każdego zadania. CI powinien korzystać z tych samych mechanizmów testowania i budowania co programiści.

---

## Podsumowanie: co naprawdę jest niezbędne?

W najprostszym utrzymywanym projekcie wystarczą: jasny cel, Git, czytelna struktura, instrukcja uruchomienia, odtwarzalne zależności, podstawowa weryfikacja poprawności i bezpieczne zarządzanie konfiguracją, jeśli jest potrzebna. Docker, CI, baza danych, monitoring i inne komponenty wynikają ze sposobu pracy, wymagań i ryzyka.

**Domyślna kolejność:** cel → minimalna architektura → repozytorium i środowisko → kontrola jakości → pierwszy działający przepływ → iteracyjne MVP → stabilizacja → wydanie → utrzymanie.

**Standard końcowy:** projekt powinien być możliwie łatwy do uruchomienia, zrozumienia, weryfikacji, zmiany i bezpiecznego wydania. Fundament ma wspierać budowę produktu — nie zastępować jej.
