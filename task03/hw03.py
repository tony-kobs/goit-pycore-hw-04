import sys
from pathlib import Path

from colorama import Fore, Style, init


init(autoreset=True)


def print_directory_tree(directory: Path, prefix: str = "") -> None:
    try:
        entries = sorted(directory.iterdir(), key=lambda entry: entry.name.lower())
    except OSError as error:
        print(f"{prefix}{Fore.RED}[Немає доступу: {error}]{Style.RESET_ALL}")
        return

    for index, entry in enumerate(entries):
        is_last = index == len(entries) - 1
        branch = "┗" if is_last else "┣"
        child_prefix = "    " if is_last else "┃   "

        if entry.is_dir():
            print(f"{prefix}{branch} {Fore.BLUE}{entry.name}{Style.RESET_ALL}")
            print_directory_tree(entry, f"{prefix}{child_prefix}")
        else:
            print(f"{prefix}{branch} {Fore.GREEN}{entry.name}{Style.RESET_ALL}")


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Використання: python {Path(sys.argv[0]).name} <шлях_до_директорії>")
        return 1

    directory = Path(sys.argv[1]).expanduser()
    try:
        directory = directory.resolve(strict=True)
    except (FileNotFoundError, OSError):
        print(f"{Fore.RED}Шлях не існує: {directory}{Style.RESET_ALL}")
        return 1

    if not directory.is_dir():
        print(f"{Fore.RED}Зазначений шлях не є директорією: {directory}{Style.RESET_ALL}")
        return 1

    print(f"{Fore.BLUE}{directory.name}{Style.RESET_ALL}")
    print_directory_tree(directory)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
