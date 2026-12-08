# D&D Campaign Manager

A Python desktop application for managing tabletop campaigns, players, characters and session notes. Originally developed by Fritznel Serdon as a database application project at Valencia College.

![Database ERD](docs/ERD.png)

## Version 2.0 — portable development release

The SQLite edition removes the SQL Server, ODBC and Windows authentication requirements. The original project is preserved in `legacy/sqlserver/`. No IDE is required. Windows, macOS and Linux are target platforms; GUI compatibility has not yet been verified on all three.

## Features

- CRUD for campaigns, players, characters and sessions
- Dark and gold CustomTkinter interface, dashboard and reports
- Search and campaign filtering
- Character health, level and hit point tracking
- Parameterized queries and relational constraints
- Automatic local database creation

## Run from source

Install Python 3.13 with Tk support. Download this repository using GitHub's Code > Download ZIP, extract it and open a terminal in the extracted directory. Alternatively clone the repository using its actual GitHub URL.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

On Ubuntu, install `python3-tk` and `python3-venv` if needed. On macOS use a Python distribution with Tk support.

## Database

The application creates `~/.dnd-campaign-manager/campaigns.db` automatically. It starts empty. To load fictional demo records before using the application, run `python database.py --demo` using your virtual environment's Python. Demo loading refuses previously used databases. Back up the database while the application is closed. Existing SQL Server data is not migrated automatically.

The original four tables and relationships are retained. SQLite uses ISO date strings, integer primary keys, foreign keys and CHECK constraints. Email uniqueness is case-insensitive for ASCII characters. SQLite's typing and collation differ from SQL Server. You can inspect the database with DB Browser for SQLite, DBeaver or DataGrip. Do not publish personal databases or real player information.

## Source structure

| File | Purpose |
|---|---|
| main.py | Application entry point |
| gui.py | Desktop interface |
| models.py | Dataclasses and character health logic |
| repository.py | CRUD and reports |
| database.py | SQLite connection and initialization |
| schema.sql | SQLite schema |
| sample_data.sql | Optional fictional demo records |
| test_crud.py | Isolated database integration tests |
| legacy/sqlserver/ | Original Python and SQL Server project |
| docs/ | Original ERD and project portfolio |

## Testing

Run `python -m unittest -v test_crud` using the virtual environment's Python. All eight converted integration tests passed in a Linux development environment. GitHub Actions is configured to run them on Windows, macOS and Linux after upload. GUI testing and packaged releases remain pending.

### Development Challenge: Windows Smart App Control

During the transition from a Python source application to a standalone executable, PyInstaller successfully generated the Windows application. However, Windows Smart App Control prevented the unsigned executable from launching.

The issue was investigated using PowerShell, Authenticode signature verification, and Windows Code Integrity event logs. Events 3118, 3077, and 3033 identified the application control and signing restrictions.

This experience highlighted the importance of code signing, operating system security policies, and software distribution requirements when developing cross-platform applications.

The project will continue supporting source-based installation while trusted executable distribution is investigated.

## Development history

The original project used SQL Server, DataGrip, PyCharm, pyodbc and Windows authentication. During development, editing a character initially created duplicate records; the edit workflow was corrected and checked against the database. The CustomTkinter redesign also required troubleshooting startup and table readability. The original portfolio records these challenges and AI-assisted development decisions.

## Roadmap

- Verify GUI behavior across operating systems
- Package standalone releases
- Add backup/import/export tools and SQL Server migration
- Add inventory and combat tracking
- Explore browser access, user accounts and shared campaigns

## License and publication

No license has been selected yet. The author should choose a license before inviting reuse. Review the original portfolio and sample data before public upload. This is an unofficial fan project, not affiliated with Wizards of the Coast. Local desktop use only; no shared online database or user authentication is implemented.
