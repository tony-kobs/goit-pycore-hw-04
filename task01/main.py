import math
from pathlib import Path

file_path = Path(__file__).with_name("salary_stats.txt")


def calculate_salary_stats(file_path):
    salaries = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue

                if "," not in line:
                    raise ValueError(
                        f"Некоректний формат даних у рядку {line_number}"
                    )

                name, salary_text = line.split(",", 1)
                if not name.strip():
                    raise ValueError(
                        f"Не вказано ім'я розробника у рядку {line_number}"
                    )

                salary = float(salary_text.strip())
                if not math.isfinite(salary):
                    raise ValueError(
                        f"Некоректна заробітна плата у рядку {line_number}"
                    )
                salaries.append(salary)
    except FileNotFoundError:
        print(f"Файл не знайдено: {file_path}")
        return 0.0, 0.0
    except UnicodeDecodeError:
        print("Файл має некоректне кодування UTF-8")
        return 0.0, 0.0
    except ValueError as error:
        print(f"Помилка формату даних: {error}")
        return 0.0, 0.0
    except OSError as error:
        print(f"Помилка читання файлу: {error}")
        return 0.0, 0.0

    if not salaries:
        print("Файл порожній або не містить даних")
        return 0.0, 0.0

    total_salary = sum(salaries)
    average_salary = total_salary / len(salaries)
    return total_salary, average_salary


def format_salary(value):
    return str(int(value)) if value.is_integer() else str(value)


if __name__ == "__main__":
    total_salary, average_salary = calculate_salary_stats(file_path)
    print(
        f"Загальна сума заробітної плати: {format_salary(total_salary)}, "
        f"Середня заробітна плата: {format_salary(average_salary)}"
    )