# D&D Campaign Manager

A Python desktop application for organizing tabletop role-playing campaigns, players, characters, and session notes. Developed as a database application project at Valencia College.

## Features

- Dashboard with live database record counts and campaign overview.
- Create, read, update, and delete campaigns, players, characters, and sessions.
- Search records and filter characters by campaign.
- Track character levels, current and maximum hit points, and health status.
- View campaign reports and party statistics.
- Validate form inputs and preserve database relationships using SQL Server constraints.

## Technology stack

| Component | Technology |
| --- | --- |
| Language | Python 3.13 |
| Desktop interface | Tkinter / ttk |
| Database | Microsoft SQL Server |
| Database connectivity | pyodbc 5.5.0 / ODBC Driver 18 |
| Development tools | PyCharm and DataGrip |
| Testing | Python unittest |

## Project structure

```text
DnDCampaignManager/
├── database.py       # Database connection and connection test
├── models.py         # Campaign, Player, Character, Session dataclasses
├── repository.py     # Parameterized SQL and CRUD operations
├── gui.py            # Desktop interface, forms, filters and reports
├── main.py           # Application entry point
├── test_crud.py      # Database integration tests
├── requirements.txt  # Python dependency
└── README.md         # Project documentation
```

## Database design

The application uses the `DnDCampaignDB` database and four related tables.

| Table | Primary key | Foreign keys | Purpose |
| --- | --- | --- | --- |
| Campaigns | CampaignID | — | Campaign details and status |
| Players | PlayerID | — | Player names and contact details |
| Characters | CharacterID | PlayerID, CampaignID | Character attributes and hit points |
| Sessions | SessionID | CampaignID | Session dates, titles and notes |

A campaign can have zero or more characters and sessions. A player can have zero or more characters. Each character belongs to one player and one campaign; each session belongs to one campaign.

## Installation and setup

1. Install Python 3.13 with Tkinter, Microsoft SQL Server, and Microsoft ODBC Driver 18 for SQL Server on Windows.
2. Create the `DnDCampaignDB` database using the project's SQL schema script in DataGrip or SQL Server Management Studio. The Python application does not create the schema automatically. Obtain the schema script separately if it is not included with the project files.
3. Open PowerShell in the project folder. Create a virtual environment if one does not already exist:

   ```powershell
   python -m venv .venv
   ```

4. Install dependencies using the virtual environment's Python:

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

5. Confirm the connection settings in `database.py`: server `localhost`, database `DnDCampaignDB`, driver `ODBC Driver 18 for SQL Server`. The application uses Windows integrated authentication. Adjust the server if your SQL Server instance differs.
6. Verify the database connection and launch the application:

   ```powershell
   .\.venv\Scripts\python.exe database.py
   .\.venv\Scripts\python.exe main.py
   ```

## Application architecture

The entry point starts the GUI. The GUI uses repository classes to read and write data, and model classes to represent records. The repositories share connection and transaction logic through `BaseRepository`. SQL statements use parameters rather than concatenating user input.

## Testing

Run the integration tests against a development database only:

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_crud
```

The suite contains eight tests covering CRUD for all four tables, dashboard counts, invalid character levels, invalid hit points, and foreign key protection. Tests create temporary records and attempt to clean them up afterward. Identity values may increase even when records are removed.

Manually verify all six GUI pages, including search, filters, form validation, and add/edit/delete operations. Confirm database changes using DataGrip. The refactored application and integration suite still require local verification; no passing test results are claimed here.

## Security and limitations

This is a local educational desktop application, not a production multi-user service. It uses Windows authentication and parameterized SQL. The local connection trusts the server certificate; production deployments should use a properly trusted certificate. Do not publish real player contact information or include the virtual environment in source control.
