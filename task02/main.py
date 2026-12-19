from pathlib import Path
from pprint import pprint

file_path = Path(__file__).with_name("cats_info.txt")


def get_cats_info(path):
    cats_info = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip("\n\r")
                if not line:
                    continue

                fields = line.split(",")
                if len(fields) != 3:
                    raise ValueError(
                        f"Некоректний формат даних у рядку {line_number}"
                    )

                cat_id, name, age = fields
                cats_info.append({"id": cat_id, "name": name, "age": age})
    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return []
    except UnicodeDecodeError:
        print("Файл має некоректне кодування UTF-8")
        return []
    except ValueError as error:
        print(f"Помилка формату даних: {error}")
        return []
    except OSError as error:
        print(f"Помилка читання файлу: {error}")
        return []

    if not cats_info:
        print("Файл порожній або не містить даних")
        return []

    return cats_info


if __name__ == "__main__":
    pprint(get_cats_info(file_path), sort_dicts=False)