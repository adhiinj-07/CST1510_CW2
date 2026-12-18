# CST1510_CW2

## Project Overview

This project is a Python application developed for CST1510 Coursework 2.

It collects external data, stores information using SQLite,
provides user authentication and displays data through a Streamlit
dashboard.

## Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- bcrypt
- Requests

## Project Features

- Fetching data from an external source
- Saving data to a CSV file
- Loading CSV records into SQLite
- Registering users
- Secure password hashing using bcrypt
- User login and logout
- Protected Streamlit dashboard
- Displaying database records
- Automated testing

## Project Structure

CST1510_CW2/
- main.py
- fetch_data.py
- auth.py
- load_data.py
- requirements.txt
- README.md
- .gitignore
- DATA/
  - raw.csv
- app_model/
  - db.py
  - records.py
  - schema.py
  - users.py
- tests/
  - test_auth.py
  - test_database.py

## Installation

1. Download or clone this GitHub repository.

2. Open the project folder in VS Code.

3. Create a virtual environment:

```powershell
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Install the required packages:

```powershell
python -m pip install -r requirements.txt
```

## Preparing the Database

The SQLite database is stored locally and is not included
in the GitHub repository.

To create the database and load the supplied CSV data,
run:

```powershell
python load_data.py
```

The application uses DATA/app.db to store its records
and registered users.

## Running the Application

Start the Streamlit dashboard using:

```powershell
python -m streamlit run main.py
```

Open the local URL provided in the terminal.

## User Authentication

The application supports user authentication.

Passwords are hashed with bcrypt before storage.

Users must log in to access the protected dashboard.

The logout button ends the current login session.

For initial terminal-based registration, run:

```powershell
python auth.py
```

The terminal authentication program uses a local users.txt
file. Existing users can be transferred to SQLite using
the database-loading program.

## Running Automated Tests

The project includes automated tests using Python unittest.

Run:

```powershell
python -m unittest discover -s tests -v
```

The tests cover:

1. Correct password verification
2. Incorrect password rejection
3. Password hashing and salting
4. Empty username validation
5. Short password validation
6. Duplicate username validation
7. SQLite users table creation
8. CSV data loading

## Security

- Passwords are stored as bcrypt hashes.
- SQL queries use parameter placeholders where appropriate.
- The application validates registration inputs.
- Dashboard access requires authentication.
- Local database and user credential files are excluded
  from Git using .gitignore.

## Development Tools

The project was developed using Python, VS Code,
Git and GitHub.

AI assistance was used to support debugging and
understanding implementation steps. The project code
should be understood and verified by its author.

## Project Status

The application currently supports data loading,
authentication and a protected data dashboard.

Additional functionality and documentation may be
developed as part of the coursework.

## Author

CST1510 Coursework 2