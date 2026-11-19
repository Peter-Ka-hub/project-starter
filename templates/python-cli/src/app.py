"""Przykładowy punkt wejścia CLI; demonstruje walidację i kod wyjścia.

Przykład: python -m src.app "Kupić mleko"
Bez trwałego zapisu — funkcja tylko potwierdza przyjęcie tytułu.
"""
import argparse


def normalize_title(title: str) -> str:
    """Zwróć oczyszczony tytuł; odrzuć pusty tekst."""
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Tytuł nie może być pusty")
    return cleaned


def main() -> None:
    parser = argparse.ArgumentParser(description="Przykładowe CLI zadań")
    parser.add_argument("title", help="Tytuł zadania")
    args = parser.parse_args()
    try:
        title = normalize_title(args.title)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Przyjęto tytuł: {title}")


if __name__ == "__main__":
    main()
