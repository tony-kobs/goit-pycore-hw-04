# goit-pycore-hw-04

Набір виконаних завдань модуля Python Core. Нижче описано, як відкрити проєкт і запустити кожне завдання в VS Code на Windows.

## Відкриття проєкту

1. Відкрийте VS Code.
2. Натисніть **File > Open Folder...**.
3. Виберіть папку `goit-pycore-hw-04`.
4. Відкрийте термінал: **Terminal > New Terminal**.
5. Перейдіть до кореня проєкту:

   ```powershell
   cd "E:\Desktop\Python Exp\goit-pycore-hw-04"
   ```

   Шлях може відрізнятися, якщо проєкт розміщено в іншій папці.

Кожне завдання знаходиться в окремій папці `task01`–`task04`.

## Завдання 1 — статистика заробітних плат

Файл програми: `task01/main.py`.

Запуск із кореня проєкту:

```powershell
cd "E:\Desktop\Python Exp\goit-pycore-hw-04"
python .\task01\main.py
```

Або відкрийте `task01/main.py` у VS Code і натисніть **Run Python File** у правому верхньому куті редактора.

Програму можна також запустити з папки завдання:

```powershell
cd "E:\Desktop\Python Exp\goit-pycore-hw-04\task01"
python main.py
```

Програма читає сусідній файл `salary_stats.txt` і виводить загальну та середню заробітні плати.

## Завдання 2 — інформація про котів

Файл програми: `task02/main.py`.

Запуск із кореня проєкту:

```powershell
cd "E:\Desktop\Python Exp\goit-pycore-hw-04"
python .\task02\main.py
```

Або відкрийте `task02/main.py` і запустіть файл через кнопку **Run Python File**.

Програма читає сусідній файл `cats_info.txt` і виводить відформатований список словників з даними котів.

## Завдання 3 — візуалізація структури папки

Файл програми: `task03/hw03.py`.

Перейдіть до папки завдання:

```powershell
cd "E:\Desktop\Python Exp\goit-pycore-hw-04\task03"
```

Створіть ізольоване віртуальне середовище:

```powershell
python -m venv .venv
```

Активуйте його в PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Якщо Windows блокує активацію, дозвольте виконання лише для поточного сеанса термінала:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Встановіть залежності:

```powershell
python -m pip install -r requirements.txt
```

Запустіть скрипт із поточної папки:

```powershell
python hw03.py .
```

Для перегляду іншої папки передайте абсолютний або відносний шлях:

```powershell
python hw03.py "..\task01"
python hw03.py "E:\Desktop\Python Exp\goit-pycore-hw-04\task02"
```

Для запуску без активації середовища також можна використати його Python напряму:

```powershell
.\.venv\Scripts\python.exe hw03.py .
```

## Завдання 4 — консольний бот-помічник

Файл програми: `task04/main.py`.

Запуск із кореня проєкту:

```powershell
cd "E:\Desktop\Python Exp\goit-pycore-hw-04"
python .\task04\main.py
```

Або відкрийте `task04/main.py` і натисніть **Run Python File**.

Після запуску вводьте команди в інтерактивний термінал:

```text
hello
add John 1234567890
phone John
change John 0987654321
all
exit
```

Команди `exit` або `close` завершують роботу бота.

## Запуск через інтерпретатор VS Code

Якщо натискання **Run Python File** запускає не той інтерпретатор:

1. Натисніть `Ctrl+Shift+P`.
2. Виберіть **Python: Select Interpreter**.
3. Для завдань 1, 2 і 4 виберіть встановлений системний інтерпретатор Python.
4. Для завдання 3 виберіть `task03\.venv\Scripts\python.exe`, якщо потрібно запускати його через VS Code.

Віртуальне середовище `.venv` не варто додавати до репозиторію: його має ігнорувати `.gitignore`.
