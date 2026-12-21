# SalonFlow

SalonFlow is a console-based salon management system written in Python and MySQL.

## Features

- Customer management
- Staff management
- Salon service management
- Product and stock management
- Appointment booking
- Bills and bill items
- Payments
- Expenses
- Daily and monthly reports
- Low-stock reports

## Project Structure

The project uses simple layered architecture:

- `main.py` - console menus and user input
- `model/` - entity classes
- `service/` - input validation and business logic
- `dao/` - parameterized MySQL queries
- `database/` - MySQL connection

## Requirements

- Python 3.10 or newer
- MySQL server
- MySQL Python connector

Install the connector:

```powershell
python -m pip install mysql-connector-python
```

## Database Configuration

The application uses environment variables for database settings. If the
password variable is not set, SalonFlow asks for the password securely at
startup (the typed password is not displayed).

To save the password for your Windows user so it is not requested each time,
run this once in PowerShell and enter the password when prompted:

```powershell
$password = Read-Host "MySQL password"
[Environment]::SetEnvironmentVariable("SALONFLOW_DB_PASSWORD", $password, "User")
Remove-Variable password
```

Restart VS Code after setting it, then run `python main.py` as usual. This keeps
the password out of the project source files.

```powershell
$env:SALONFLOW_DB_HOST = "localhost"
$env:SALONFLOW_DB_PORT = "3306"
$env:SALONFLOW_DB_USER = "root"
$env:SALONFLOW_DB_NAME = "salonflow"
```

The database must already contain the existing `salonflow` tables.
If the entered password is incorrect, SalonFlow displays a short message
explaining the problem before showing the menus.

## Run

From the project folder:

```powershell
python main.py
```

Use the numbered menus to manage salon records.
