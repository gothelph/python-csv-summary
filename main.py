"""Посчитать простую статистику по числовому столбцу CSV."""

import argparse
import csv
import math
from pathlib import Path
from statistics import mean


def read_values(path: Path, column: str, delimiter: str) -> list[float]:
    values = []
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, delimiter=delimiter)
        if column not in (reader.fieldnames or []):
            raise ValueError(f"Столбец «{column}» не найден.")

        for row in reader:
            value = (row[column] or "").strip()
            if not value:
                continue
            try:
                number = float(value.replace(",", "."))
            except ValueError as exc:
                raise ValueError(f"Строка {reader.line_num}: ожидалось число, получено {value!r}.") from exc
            if not math.isfinite(number):
                raise ValueError(f"Строка {reader.line_num}: число должно быть конечным.")
            values.append(number)
    return values


def main() -> None:
    parser = argparse.ArgumentParser(description="Статистика по числовому столбцу CSV")
    parser.add_argument("file", type=Path, help="CSV-файл в UTF-8")
    parser.add_argument("column", help="название столбца из первой строки")
    parser.add_argument("--delimiter", choices=(",", ";"), default=",", help="разделитель столбцов")
    args = parser.parse_args()

    try:
        values = read_values(args.file, args.column, args.delimiter)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"{exc}\n")
    if not values:
        parser.exit(1, "В столбце нет чисел.\n")

    print(f"Значений: {len(values)}")
    print(f"Минимум: {min(values):g}")
    print(f"Максимум: {max(values):g}")
    print(f"Среднее: {mean(values):g}")


if __name__ == "__main__":
    main()
