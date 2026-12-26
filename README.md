# Powerlifting Competition Manager

A desktop app for running a local powerlifting meet. It was built for the powerlifting association of Sabzevar, Iran. The interface is in Persian (right-to-left).

Developed by [Mostafa Estaji](https://github.com/mostafaestaji85).

![Category scoreboard](docs/category-view.png)

*The screenshot uses sample data.*

## Features

- Create competition categories (age group and weight class)
- Full-screen scoreboard for each category, with the organisers' logos
- Register athletes: lot number, name, club, city, body weight, three attempts and result
- Edit any cell directly on the scoreboard; changes are saved immediately
- Back up categories and athletes to Excel and restore them

Results are entered by the official; the app does not calculate totals or rankings.

## Getting started

Requires Python 3.8 or newer.

```bash
git clone https://github.com/mostafaestaji85/powerlifting-competition-manager.git
cd powerlifting-competition-manager
pip install -r requirements.txt
python main.py
```

## Build a Windows executable

[PyInstaller](https://pyinstaller.org) packages the app into a single `.exe` that runs without Python installed. Build it on Windows, from the project folder:

```bash
pip install -r requirements.txt
pip install pyinstaller
pyinstaller --onefile --windowed --icon=icon.ico --name Powerlifting --add-data "assets;assets" --hidden-import openpyxl main.py
```

The result is `dist/Powerlifting.exe`.

| Option | Purpose |
|---|---|
| `--onefile` | Produce a single executable |
| `--windowed` | Do not open a console window |
| `--icon` | Set the application icon |
| `--name` | Name of the executable |
| `--add-data` | Bundle the logos inside the executable |
| `--hidden-import` | Include the Excel reader used to restore backups |

## Data and backups

`data.db` and `backup.xlsx` are kept next to the executable (or next to the source files). Restoring **replaces** the current data.

## Project structure

```
main.py          Entry point
ui.py            Windows and dialogs
database.py      SQLite storage
excel_backup.py  Excel backup and restore
paths.py         Resource and data locations
assets/          Logos
```

## Built with

Python · PyQt5 · SQLite · pandas · openpyxl

## Notice

The logos in `assets/` belong to their respective organisations.

## Contact

**Mostafa Estaji**

- Email: [mostafa.estaji.85@gmail.com](mailto:mostafa.estaji.85@gmail.com)
- Telegram: [@MostafaEstaji](https://t.me/MostafaEstaji)
- GitHub: [mostafaestaji85](https://github.com/mostafaestaji85)

## AI assistance

This README was written with the help of AI. Elsewhere in the project, AI was used only to a limited extent, for tidying up the code structure and fixing a few bugs.
# powerlifting-competition-manager
