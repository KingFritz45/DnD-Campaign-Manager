# D&D Campaign Manager

![Version](https://img.shields.io/github/v/release/KingFritz45/DnD-Campaign-Manager)
![License](https://img.shields.io/github/license/KingFritz45/DnD-Campaign-Manager)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Database](https://img.shields.io/badge/Database-SQLite-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![Tests](https://github.com/KingFritz45/DnD-Campaign-Manager/actions/workflows/tests.yml/badge.svg)
![Status](https://img.shields.io/badge/Status-Active%20Development-green)

## Project Overview

D&D Campaign Manager is an open-source desktop application designed to help Dungeon Masters and players organize and manage Dungeons & Dragons campaigns.

The application provides a centralized system for managing campaigns, players, characters, character health, game sessions, and campaign reports through a dark and gold graphical interface.

This project was originally developed as a database application project at Valencia College using Python and Microsoft SQL Server. After completing the original project, I decided to continue developing it independently and transform it into a cross-platform application that could be accessed by other users.

Version 2.0 introduces SQLite as the primary database, removing the dependency on Microsoft SQL Server, ODBC drivers, and Windows Authentication.

The project is actively being developed as part of my software development portfolio.

---

## Table of Contents

- [Project Objectives](#project-objectives)
- [Features](#features)
- [Application Screenshots](#application-screenshots)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Database Design](#database-design)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Database Management](#database-management)
- [Testing and Validation](#testing-and-validation)
- [Development History](#development-history)
- [Development Challenges and Failures](#development-challenges-and-failures)
- [Known Limitations](#known-limitations)
- [Development Roadmap](#development-roadmap)
- [Skills Demonstrated](#skills-demonstrated)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## Project Objectives

The primary objectives of this project are to:

- Develop a functional relational database application.
- Provide an organized system for managing D&D campaigns.
- Implement complete CRUD operations.
- Apply object-oriented programming principles.
- Maintain database integrity through constraints and relationships.
- Develop an intuitive graphical user interface.
- Separate database operations from application logic.
- Support multiple operating systems.
- Eliminate unnecessary software dependencies.
- Implement automated testing and continuous integration.
- Make the application accessible through GitHub.
- Continue improving the application beyond its original academic requirements.

---

## Features

### Dashboard

The dashboard provides an overview of the information stored in the application.

- Total campaigns
- Total players
- Total characters
- Total recorded sessions
- Campaign overview
- Dungeon Master information
- Campaign start dates
- Campaign status

### Campaign Management

Create and organize multiple D&D campaigns.

- Create campaigns
- Edit campaign information
- Delete campaigns
- Assign Dungeon Masters
- Record campaign descriptions
- Set campaign start dates
- Track campaign status
- Search campaign records

### Player Management

Maintain information about players participating in campaigns.

- Add new players
- Edit player information
- Remove players
- Store player names
- Store email addresses
- Associate players with characters
- Search player records

### Character Management

Manage playable characters and their attributes.

- Create and edit characters
- Assign characters to players
- Assign characters to campaigns
- Record character names
- Select character races
- Record character classes
- Track character levels
- Track maximum hit points
- Track current hit points
- Calculate health percentages
- Display character health conditions
- Filter characters by campaign

### Character Health System

The application automatically calculates character health using current and maximum hit points.

| Health Percentage | Condition |
|---|---|
| 100% | Full Health |
| Above 50% and below 100% | Healthy |
| Above 25% through 50% | Injured |
| Above 0% through 25% | Critical |
| 0% | Unconscious |

### Session Management

Maintain a history of campaign sessions.

- Create session records
- Assign sessions to campaigns
- Record session titles
- Record session dates
- Store session notes
- Edit existing sessions
- Delete session records
- Review previous sessions

### Campaign Reports

Review campaign information and party statistics through the reporting interface.

### Data Validation

The application uses form validation and database constraints to prevent invalid records.

- Character levels must remain between 1 and 20.
- Current hit points cannot exceed maximum hit points.
- Current hit points cannot be negative.
- Maximum hit points must be positive.
- Player email addresses must be unique.
- Characters must reference valid players and campaigns.
- Sessions must reference valid campaigns.
- Referenced parent records are protected from invalid deletion.

---

## Application Screenshots

The application uses a dark interface with gold accents inspired by the fantasy theme of Dungeons & Dragons.

The interface consists of six primary pages:

| Page | Purpose |
|---|---|
| Dashboard | Application overview and database statistics |
| Campaigns | Campaign creation and management |
| Players | Player information management |
| Characters | Character attributes and health tracking |
| Sessions | Session history and notes |
| Reports | Campaign and party statistics |

Application screenshots will be maintained in the `docs/screenshots/` directory as they are added to the repository.

The Windows graphical interface has been successfully launched and verified using the SQLite database.

---

## Technology Stack

### Current Version

| Technology | Purpose |
|---|---|
| Python 3.13 | Primary programming language |
| CustomTkinter | Graphical user interface |
| Tkinter / ttk | Interface components and tables |
| SQLite | Local relational database |
| sqlite3 | Python database connectivity |
| Dataclasses | Object-oriented data models |
| unittest | Automated integration testing |
| Git | Version control |
| GitHub | Source code hosting |
| GitHub Actions | Continuous integration |
| PyInstaller | Experimental executable packaging |
| Draw.io | Entity relationship modeling |
| PowerShell | Windows development and testing |
| Bash | macOS and Linux application launchers |
| Markdown | Project documentation |

### Original Version

| Technology | Purpose |
|---|---|
| Microsoft SQL Server | Relational database management |
| T-SQL | Database queries and schema development |
| pyodbc | Python database connectivity |
| ODBC Driver 18 | SQL Server database driver |
| Windows Authentication | Database authentication |
| DataGrip | Database development |
| PyCharm | Python development |

The original SQL Server implementation remains available in the `legacy/sqlserver/` directory.

---

## System Architecture

The application uses a modular architecture that separates the graphical interface, data models, database operations, and application startup.

```mermaid
flowchart TD
    A[User] --> B[CustomTkinter GUI]
    B --> C[Repository Layer]
    B --> D[Data Models]
    C --> D
    C --> E[Database Connection]
    E --> F[(SQLite Database)]
    G[Database Schema] --> E
    H[Optional Sample Data] --> E
```

### Application Entry Point

`main.py`

Responsible for starting the application and launching the graphical interface.

### Graphical User Interface

`gui.py`

Responsible for displaying the application pages, forms, navigation, tables, search functionality, filters, reports, and user interactions.

### Data Models

`models.py`

Defines the object-oriented data models used throughout the application.

- Campaign
- Player
- Character
- Session

The models also provide calculated properties such as character health percentages, character summaries, player full names, and formatted session dates.

### Repository Layer

`repository.py`

Responsible for communication between the application and the database.

The repository layer implements:

- Create operations
- Read operations
- Update operations
- Delete operations
- Parameterized SQL queries
- Database transactions
- Transaction rollback
- Dashboard statistics

### Database Layer

`database.py`

Responsible for establishing SQLite connections, initializing the database, enabling foreign key enforcement, and managing local database storage.

### Database Schema

`schema.sql`

Defines the tables, primary keys, foreign keys, constraints, and relationships used by the SQLite database.

### Sample Data

`sample_data.sql`

Provides optional demonstration records for testing and exploring the application.

---

## Database Design

The database uses four interconnected relational tables.

### Entity Relationship Diagram

![Entity Relationship Diagram](docs/ERD.png)

The original editable diagram is available in:

[ERD.drawio](docs/ERD.drawio)

The original ERD represents the SQL Server implementation. Version 2.0 preserves the same core entities and relationships while adapting the database types and SQL syntax for SQLite.

### Database Tables

| Table | Primary Key | Foreign Keys |
|---|---|---|
| Campaigns | CampaignID | None |
| Players | PlayerID | None |
| Characters | CharacterID | PlayerID, CampaignID |
| Sessions | SessionID | CampaignID |

### Campaigns Table

| Column | SQLite Data Type |
|---|---|
| CampaignID | INTEGER |
| CampaignName | TEXT |
| DungeonMaster | TEXT |
| Description | TEXT |
| StartDate | TEXT |
| Status | TEXT |

### Players Table

| Column | SQLite Data Type |
|---|---|
| PlayerID | INTEGER |
| FirstName | TEXT |
| LastName | TEXT |
| Email | TEXT |

### Characters Table

| Column | SQLite Data Type |
|---|---|
| CharacterID | INTEGER |
| PlayerID | INTEGER |
| CampaignID | INTEGER |
| CharacterName | TEXT |
| Race | TEXT |
| CharacterClass | TEXT |
| CharacterLevel | INTEGER |
| MaxHitPoints | INTEGER |
| CurrentHitPoints | INTEGER |

### Sessions Table

| Column | SQLite Data Type |
|---|---|
| SessionID | INTEGER |
| CampaignID | INTEGER |
| SessionTitle | TEXT |
| SessionDate | TEXT |
| SessionNotes | TEXT |

### Database Relationships

```mermaid
erDiagram
    CAMPAIGNS ||--o{ CHARACTERS : contains
    CAMPAIGNS ||--o{ SESSIONS : contains
    PLAYERS ||--o{ CHARACTERS : controls

    CAMPAIGNS {
        INTEGER CampaignID PK
        TEXT CampaignName
        TEXT DungeonMaster
        TEXT Description
        TEXT StartDate
        TEXT Status
    }

    PLAYERS {
        INTEGER PlayerID PK
        TEXT FirstName
        TEXT LastName
        TEXT Email
    }

    CHARACTERS {
        INTEGER CharacterID PK
        INTEGER PlayerID FK
        INTEGER CampaignID FK
        TEXT CharacterName
        TEXT Race
        TEXT CharacterClass
        INTEGER CharacterLevel
        INTEGER MaxHitPoints
        INTEGER CurrentHitPoints
    }

    SESSIONS {
        INTEGER SessionID PK
        INTEGER CampaignID FK
        TEXT SessionTitle
        TEXT SessionDate
        TEXT SessionNotes
    }
```

The database follows a relational structure that reduces unnecessary duplication and maintains referential integrity.

A campaign can contain multiple characters and sessions. A player can control multiple characters. Each character belongs to one player and one campaign. Each session belongs to one campaign.

---

## Project Structure

```text
DnD-Campaign-Manager/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── docs/
│   ├── ERD.drawio
│   ├── ERD.png
│   └── Final_Client_Project.pdf
│
├── legacy/
│   └── sqlserver/
│       ├── 01_Database_Setup.sql
│       ├── 02_Database_Queries.sql
│       ├── 03_Database_Testing.sql
│       ├── database.py
│       ├── gui.py
│       ├── main.py
│       ├── models.py
│       ├── repository.py
│       ├── requirements.txt
│       ├── test_crud.py
│       └── README.md
│
├── .gitignore
├── LICENSE
├── README.md
├── Launch-Windows.bat
├── Launch-Unix.sh
├── database.py
├── gui.py
├── main.py
├── models.py
├── repository.py
├── requirements.txt
├── schema.sql
├── sample_data.sql
└── test_crud.py
```

---

## Quick Start

### Requirements

- Python 3.13 recommended
- Internet connection for initial dependency installation
- Windows, macOS, or Linux
- Tkinter support

Microsoft SQL Server, DataGrip, PyCharm, and ODBC drivers are no longer required.

### Download

Download the latest available release:

[GitHub Releases](https://github.com/KingFritz45/DnD-Campaign-Manager/releases)

If a release has not yet been published, select **Code → Download ZIP** from the main repository page.

### Windows

1. Download and extract the application.
2. Install Python if it is not already installed.
3. Ensure Python is available from the command line.
4. Double-click `Launch-Windows.bat`.

The launcher creates a virtual environment, installs the required dependencies, and starts the application.

### macOS and Linux

1. Download and extract the application.
2. Install Python 3 with Tkinter support.
3. Open a terminal inside the extracted folder.
4. Run:

```bash
bash Launch-Unix.sh
```

The launcher creates a virtual environment, installs dependencies, and starts the application.

### Manual Installation

Developers can also clone the repository and run the application directly.

```bash
git clone https://github.com/KingFritz45/DnD-Campaign-Manager.git
cd DnD-Campaign-Manager
```

#### Windows PowerShell

Create a virtual environment:

```powershell
python -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Launch the application:

```powershell
.\.venv\Scripts\python.exe main.py
```

#### macOS and Linux

Create a virtual environment:

```bash
python3 -m venv .venv
```

Install dependencies:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

Launch the application:

```bash
.venv/bin/python main.py
```

#### Ubuntu and Debian Dependencies

Some Linux distributions do not include Tkinter or virtual environment support by default.

Install the required packages using:

```bash
sudo apt update
sudo apt install python3-tk python3-venv
```

### Supported Development Environments

The application is not restricted to a specific development environment.

Compatible tools include:

- Visual Studio Code
- PyCharm
- DataGrip
- DBeaver
- DB Browser for SQLite
- Windows PowerShell
- macOS Terminal
- Linux Terminal

An integrated development environment is not required to use the application.

---

## Database Management

### Automatic Database Initialization

The application automatically creates its SQLite database and required tables when needed.

No separate database server or authentication configuration is required.

### Database Storage

The database is stored in the user's home directory.

```text
~/.dnd-campaign-manager/campaigns.db
```

#### Windows

```text
%USERPROFILE%\.dnd-campaign-manager\campaigns.db
```

#### macOS and Linux

```text
~/.dnd-campaign-manager/campaigns.db
```

Campaign data is stored locally and remains available after restarting the application.

### Loading Sample Data

The application includes optional demonstration records.

For Windows:

```powershell
.\.venv\Scripts\python.exe database.py --demo
```

For macOS and Linux:

```bash
.venv/bin/python database.py --demo
```

The demonstration dataset contains:

| Record Type | Quantity |
|---|---:|
| Campaigns | 3 |
| Players | 5 |
| Characters | 6 |
| Sessions | 5 |
| Total Records | 19 |

Sample data is intended for demonstration and testing. New users do not need to load it to use the application.

### Database Backups

To manually back up campaign information:

1. Close the application.
2. Navigate to the database storage directory.
3. Copy `campaigns.db` to a secure backup location.

To restore a backup, close the application and replace the current database with the backup copy. Preserve a copy of the current database before replacing it.

Automated backup and restoration functionality is planned for a future version.

### Data Privacy

User databases are stored locally and are not automatically uploaded to GitHub.

The application does not currently require online accounts or cloud storage.

Users should avoid publishing database files containing real player names, email addresses, or private campaign information.

---

## Testing and Validation

### Automated Integration Testing

The project uses Python's built-in `unittest` framework to verify database operations and constraints.

| Test | Result |
|---|---|
| Campaign CRUD | Passed |
| Player CRUD | Passed |
| Character CRUD | Passed |
| Session CRUD | Passed |
| Dashboard record counts | Passed |
| Invalid character level protection | Passed |
| Invalid hit point protection | Passed |
| Foreign key protection | Passed |

The tests use isolated temporary SQLite databases to avoid modifying personal campaign records.

### Running Tests Locally

#### Windows

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_crud
```

#### macOS and Linux

```bash
.venv/bin/python -m unittest -v test_crud
```

### Continuous Integration

GitHub Actions automatically executes the database integration tests across multiple operating systems when supported repository events occur.

```mermaid
flowchart TD
    A[Git Push or Pull Request] --> B[GitHub Actions]
    B --> C[Windows]
    B --> D[macOS]
    B --> E[Ubuntu Linux]
    C --> F[Database Integration Tests]
    D --> F
    E --> F
    F --> G[Test Results]
```

### Cross-Platform Testing Results

The first successful cross-platform GitHub Actions workflow was completed on December 7, 2026.

| Operating System | Result | Execution Time |
|---|---|---:|
| Windows | Passed | 18 seconds |
| macOS | Passed | 11 seconds |
| Ubuntu Linux | Passed | 9 seconds |

All three GitHub Actions checks completed successfully.

### Platform Compatibility

| Platform | Automated Tests | GUI Verification |
|---|---|---|
| Windows | Passed | Launch verified |
| macOS | Passed | Pending |
| Ubuntu Linux | Passed | Pending |

Passing database tests does not automatically establish full graphical interface compatibility. Additional manual testing is required.

### Manual Testing Checklist

- [x] Windows graphical interface launches.
- [x] Dashboard displays database statistics.
- [x] Demonstration data loads successfully.
- [ ] Complete manual campaign management testing.
- [ ] Complete manual player management testing.
- [ ] Complete manual character management testing.
- [ ] Complete manual session management testing.
- [ ] Verify all report functionality.
- [ ] Verify search and filtering across all pages.
- [ ] Verify application behavior on different screen resolutions.
- [ ] Verify Windows launcher functionality.
- [ ] Verify macOS launcher functionality.
- [ ] Verify Linux launcher functionality.
- [ ] Verify standalone executable functionality.

View automated testing results:

[GitHub Actions](https://github.com/KingFritz45/DnD-Campaign-Manager/actions)

---

## Development History

### Phase 1: Original Database Application

The project began as a database application assignment at Valencia College.

The original objective was to design and implement a relational database system that could manage Dungeons & Dragons campaigns and their associated records.

The initial implementation used Microsoft SQL Server, Python, PyCharm, and DataGrip.

Development included:

- Database planning
- Entity relationship modeling
- Table creation
- Primary and foreign key implementation
- SQL constraints
- Sample data creation
- SQL queries
- Database testing
- Python database connectivity
- Object-oriented data models
- Repository development
- Graphical interface development
- Project documentation

The original implementation is preserved for educational and historical reference.

### Phase 2: Application Development

The database was integrated into a Python desktop application.

The application was organized into separate modules for database connections, data models, repository operations, and the graphical interface.

The graphical interface introduced a centralized dashboard and dedicated pages for campaigns, players, characters, sessions, and reports.

### Phase 3: Cross-Platform Migration

After completing the original project, I wanted to make the application accessible to users who did not have Microsoft SQL Server, DataGrip, or PyCharm.

The original SQL Server architecture required additional database configuration and relied on Windows Authentication.

SQLite was selected as the replacement database because it is lightweight, portable, and supported directly through Python.

### SQL Server to SQLite Migration

| Original Implementation | Current Implementation |
|---|---|
| Microsoft SQL Server | SQLite |
| pyodbc | sqlite3 |
| ODBC Driver 18 | Built-in Python database support |
| Windows Authentication | Local database access |
| Separate database server | Local database file |
| IDENTITY primary keys | INTEGER primary keys |
| VARCHAR columns | TEXT columns |
| SQL Server DATE columns | ISO-formatted date storage |
| SQL Server-specific SQL | SQLite-compatible SQL |
| Manual database setup | Automatic database initialization |

The migration preserved the four original database tables, their relationships, application architecture, and graphical interface.

### Phase 4: GitHub Publication

The project was reorganized into a GitHub repository containing the current application, original SQL Server implementation, database diagrams, project documentation, and automated tests.

Git was configured for version control, and the project was published under the MIT License.

### Phase 5: Continuous Integration

GitHub Actions was introduced to automatically test the application across Windows, macOS, and Ubuntu Linux.

The first cross-platform workflow completed successfully on all three operating systems.

### Phase 6: Application Distribution

PyInstaller was introduced to investigate standalone application packaging.

A Windows executable was successfully generated. However, Windows Smart App Control prevented the unsigned executable from launching.

Source-based application launchers were introduced as an alternative distribution approach while standalone packaging remains under development.

---

## Development Challenges and Failures

This section documents the technical problems encountered throughout development, how they were investigated, and the solutions or alternatives implemented.

Documenting these challenges is important because software development involves more than producing working code. It also requires troubleshooting, testing, researching limitations, and adapting to unexpected problems.

### Challenge 1: SQL Server Dependency

**Problem**

The original application depended on Microsoft SQL Server and ODBC drivers.

Users needed to install and configure additional database software before launching the application.

**Impact**

- Increased installation complexity.
- Limited portability.
- Additional database configuration.
- Greater difficulty distributing the application.

**Solution**

Migrated the database to SQLite while preserving the existing relational database structure.

**Status:** Resolved.

### Challenge 2: Windows Authentication

**Problem**

The original database connection relied on Windows integrated authentication.

This introduced operating system-specific configuration requirements.

**Solution**

Replaced the SQL Server connection with Python's built-in SQLite connectivity.

**Status:** Resolved.

### Challenge 3: SQL Syntax Compatibility

**Problem**

The original SQL Server scripts contained database-specific syntax that could not be executed directly in SQLite.

Examples included:

- IDENTITY
- VARCHAR(MAX)
- GO
- USE
- dbo schemas
- OUTPUT INSERTED

**Solution**

Converted the database schema and repository queries to SQLite-compatible syntax.

The original SQL Server scripts were preserved separately.

**Status:** Resolved.

### Challenge 4: Database Initialization

**Problem**

The original application required the database schema to be created before the application could connect successfully.

**Solution**

Implemented automatic SQLite database initialization.

Users no longer need to manually create the database tables through DataGrip or another database management application.

**Status:** Resolved.

### Challenge 5: Git Command Not Recognized

**Problem**

During the initial GitHub publication, PowerShell returned:

```text
git : The term 'git' is not recognized as the name of a cmdlet,
function, script file, or operable program.
```

**Cause**

Git was not available through the Windows command-line environment.

**Solution**

Installed and configured Git for Windows, restarted PowerShell, and verified that Git commands were available.

**Status:** Resolved.

### Challenge 6: GitHub Authentication

**Problem**

Git required browser-based authentication before allowing the repository to be uploaded.

The authentication process initially appeared to stall on a local browser callback page.

**Solution**

Retried the GitHub push operation and completed authentication.

**Status:** Resolved.

### Challenge 7: Git Push Rejected

**Problem**

The initial Git push returned:

```text
! [rejected] main -> main (fetch first)
error: failed to push some refs
```

**Cause**

The remote GitHub repository already contained a commit that was not present in the local repository.

The remote commit contained the project's license file.

**Solution**

Merged the local and remote repository histories using:

```bash
git pull origin main --allow-unrelated-histories --no-rebase --no-edit
```

The merge completed successfully without conflicts.

The application was then uploaded to GitHub.

**Status:** Resolved.

### Challenge 8: Local and Remote Repository Synchronization

**Problem**

A later push containing the cross-platform application launchers was rejected because the remote repository contained newer changes.

**Recommended Solution**

Synchronize the local repository before pushing additional changes.

```bash
git pull --rebase origin main
git push origin main
```

This preserves remote changes and reapplies local commits.

**Lesson Learned**

Changes made directly through GitHub should be synchronized with the local development environment before additional commits are pushed.

### Challenge 9: Windows Smart App Control

**Problem**

PyInstaller successfully generated a Windows executable, but Windows prevented the application from launching.

```text
Program 'DnD-Campaign-Manager.exe' failed to run:
An Application Control policy has blocked this file.
```

**Investigation**

The executable was inspected using PowerShell.

```powershell
Get-Item .\dist\DnD-Campaign-Manager\DnD-Campaign-Manager.exe
```

The executable was successfully generated with a size of 2,279,123 bytes.

Digital signature verification was performed using:

```powershell
Get-AuthenticodeSignature .\dist\DnD-Campaign-Manager\DnD-Campaign-Manager.exe
```

The signature status returned:

```text
NotSigned
```

Windows Code Integrity logs were then examined.

```powershell
Get-WinEvent -LogName "Microsoft-Windows-CodeIntegrity/Operational" -MaxEvents 15 | Format-List TimeCreated,Id,Message
```

The following events were identified:

| Event ID | Description |
|---|---|
| 3118 | Smart App Control block |
| 3077 | Code integrity policy enforcement |
| 3033 | Signing requirements not satisfied |
| 3089 | Digital signature information |

**Cause**

Windows Smart App Control rejected the unsigned executable because it did not meet the required trust or signing conditions.

**Current Solution**

The application remains available through Python source-based installation.

Windows security protections were not disabled.

Application launchers were developed to simplify installation and execution without requiring users to manually enter Python commands each time.

**Status:** Diagnosed. Trusted standalone executable distribution remains under development.

### Challenge 10: Graphical Interface Scaling

**Problem**

During Windows graphical interface testing, the application window appeared larger than the visible display area.

**Potential Cause**

Window sizing, minimum dimensions, display resolution, or operating system scaling settings.

**Planned Solution**

- Improve responsive window sizing.
- Review minimum window dimensions.
- Improve table resizing behavior.
- Test different display resolutions.
- Test high-DPI scaling.
- Verify graphical compatibility across operating systems.

**Status:** Under investigation.

---

## Troubleshooting

### Python Is Not Recognized

Verify that Python is installed:

```bash
python --version
```

On macOS and Linux:

```bash
python3 --version
```

If Python is unavailable, install it from:

https://www.python.org/downloads/

### CustomTkinter Module Not Found

Install the application dependencies using the virtual environment's Python interpreter.

Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS and Linux:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

### Git Is Not Recognized

Install Git:

https://git-scm.com/downloads

Restart the terminal and verify the installation:

```bash
git --version
```

### Git Push Rejected

Synchronize the local repository:

```bash
git pull --rebase origin main
git push origin main
```

Resolve any reported merge conflicts before continuing.

### Windows Executable Is Blocked

Windows Smart App Control may block unsigned executables.

Use the supported Python source installation or Windows launcher instead.

Disabling operating system security protections is not recommended.

### Application Does Not Display Sample Records

Sample data is optional and is not required for normal application operation.

Run the database initialization command with the `--demo` argument to load demonstration records.

---

## Known Limitations

- Python is currently required.
- Standalone Windows executable functionality has not been verified.
- Unsigned executables may be blocked by Windows Smart App Control.
- macOS graphical interface testing remains pending.
- Linux graphical interface testing remains pending.
- Cross-platform launcher testing remains incomplete.
- Graphical interface scaling requires additional testing.
- Online multiplayer and shared campaigns are not supported.
- User authentication is not implemented.
- Cloud synchronization is not implemented.
- Automatic database backups are not implemented.
- Existing personal SQL Server records are not automatically migrated.
- The application currently uses local database storage.
- The application is not intended to serve as a production multi-user database service.

---

## Development Roadmap

### Version 1.0 — Original SQL Server Application

- [x] Relational database design
- [x] Entity relationship diagram
- [x] Microsoft SQL Server implementation
- [x] Python database connectivity
- [x] Object-oriented data models
- [x] Campaign management
- [x] Player management
- [x] Character management
- [x] Session management
- [x] Dashboard
- [x] Campaign reports
- [x] Database constraints
- [x] Academic project documentation

### Version 2.0 — Cross-Platform Source Edition

- [x] SQLite database migration
- [x] Remove ODBC dependency
- [x] Remove Windows Authentication dependency
- [x] Automatic database initialization
- [x] Convert sample data
- [x] Preserve original graphical interface
- [x] Create GitHub repository
- [x] Add MIT License
- [x] Preserve original SQL Server implementation
- [x] Implement automated database tests
- [x] Configure GitHub Actions
- [x] Pass Windows automated tests
- [x] Pass macOS automated tests
- [x] Pass Linux automated tests
- [x] Verify Windows graphical interface launch
- [x] Create Windows application launcher
- [x] Create macOS and Linux application launcher
- [ ] Complete launcher verification
- [ ] Add application screenshots
- [ ] Publish official v2.0.0 release

### Version 2.1 — Standalone Desktop Distribution

- [x] Generate experimental Windows executable
- [x] Investigate Windows executable security restrictions
- [ ] Verify standalone Windows application
- [ ] Investigate trusted code signing
- [ ] Build macOS application package
- [ ] Build Linux application package
- [ ] Implement automated application builds
- [ ] Improve graphical interface scaling
- [ ] Add application icons
- [ ] Publish downloadable application packages
- [ ] Improve installation experience

### Version 2.2 — Gameplay Expansion

- [ ] Dice rolling system
- [ ] Inventory management
- [ ] Equipment management
- [ ] Combat tracking
- [ ] Initiative tracker
- [ ] Character ability scores
- [ ] Character sheets
- [ ] Spell management
- [ ] Experience point tracking
- [ ] Level progression
- [ ] NPC management
- [ ] Quest tracking
- [ ] Campaign notes
- [ ] Automated database backups
- [ ] Import and export functionality

### Version 3.0 — Web Application

- [ ] Browser-based graphical interface
- [ ] Python web backend
- [ ] User registration
- [ ] User authentication
- [ ] Dungeon Master permissions
- [ ] Player permissions
- [ ] Shared campaigns
- [ ] Online session management
- [ ] Mobile-friendly interface
- [ ] Cloud database integration
- [ ] Secure deployment

Future features are subject to change as the project continues to develop.

---

## Skills Demonstrated

This project demonstrates practical experience in several areas of software development.

### Programming

- Python programming
- Object-oriented programming
- Modular application development
- Exception handling
- Input validation
- Dataclasses
- Application debugging

### Database Development

- Relational database design
- Entity relationship modeling
- Microsoft SQL Server
- SQLite
- SQL and T-SQL
- Primary keys
- Foreign keys
- Database constraints
- Referential integrity
- Parameterized queries
- Database transactions
- Database migration
- CRUD operations

### User Interface Development

- Tkinter
- CustomTkinter
- Desktop application development
- Form development
- Dashboard development
- Data visualization through application statistics
- Interface navigation
- Search and filtering

### Software Engineering

- Separation of concerns
- Repository design pattern
- Version control
- Git
- GitHub
- Continuous integration
- Automated testing
- Cross-platform development
- Application packaging
- Technical documentation
- Software maintenance

### Troubleshooting

- Database connectivity
- SQL compatibility
- Operating system dependencies
- Git authentication
- Repository synchronization
- Windows security policies
- Code-signing requirements
- Application distribution

---

## Original Project Documentation

The original academic project documentation is preserved in the repository.

[Final Client Project Portfolio](docs/Final_Client_Project.pdf)

[Entity Relationship Diagram](docs/ERD.png)

[Editable Entity Relationship Diagram](docs/ERD.drawio)

[Original SQL Server Implementation](legacy/sqlserver/)

These files demonstrate the project's progression from an academic relational database application to an independently maintained cross-platform software project.

---

## Contributing

Contributions, suggestions, bug reports, and feature requests are welcome.

### Reporting Issues

If you encounter a problem, create an issue containing:

- Operating system
- Python version
- Application version
- Description of the problem
- Steps to reproduce the problem
- Expected behavior
- Actual behavior
- Relevant error messages

Do not include private campaign records or personal player information.

[Report an Issue](https://github.com/KingFritz45/DnD-Campaign-Manager/issues)

### Contributing Code

1. Fork the repository.
2. Create a feature branch.
3. Make the required changes.
4. Run the automated tests.
5. Commit the changes.
6. Push the feature branch.
7. Submit a pull request.

```bash
git checkout -b feature/new-feature
```

```bash
git add .
git commit -m "Add new feature"
git push origin feature/new-feature
```

Contributions should maintain compatibility with the existing application architecture and database relationships.

---

## License

This project is distributed under the MIT License.

Users may use, modify, and distribute the software in accordance with the terms of the license.

See the [LICENSE](LICENSE) file for additional information.

---

## Disclaimer

D&D Campaign Manager is an independent, unofficial project created for educational and personal use.

This project is not affiliated with, endorsed by, or sponsored by Wizards of the Coast.

Dungeons & Dragons and associated trademarks belong to their respective owners.

The MIT License applies to the project's original software and does not grant rights to third-party intellectual property.

---

## Author

**Fritznel Serdon**

Valencia College

Bachelor of Applied Science in Computing Technology & Software Development

Software Development | Database Development | Information Technology

GitHub: [KingFritz45](https://github.com/KingFritz45)

---

## Project Reflection

D&D Campaign Manager began as an academic database application and developed into a larger independent software engineering project.

The original implementation helped me strengthen my understanding of relational databases, SQL, object-oriented programming, graphical interface development, and application architecture.

Continuing the project beyond its original academic requirements introduced additional challenges involving database migration, cross-platform compatibility, automated testing, version control, software distribution, and operating system security.

Not every development attempt was successful. Several issues required troubleshooting and changes to the original approach. These challenges provided opportunities to understand how software behaves outside its initial development environment.

My goal is to continue improving this application while making it more accessible to other users and expanding my experience in software engineering.

This repository documents both the working application and the development process behind it.

---

**Project Status: Active Development**

**Current Development Version: 2.0.0**

**Originally developed using Microsoft SQL Server. Redesigned for cross-platform compatibility using SQLite.**
