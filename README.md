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

- Fetching earthquake data from an external source
- Saving earthquake data to CSV
- Loading CSV records into SQLite
- Registering users
- Secure password hashing using bcrypt
- User login and logout
- Protected Streamlit dashboard
- Displaying earthquake records
- Creating new earthquake records
- Reading individual earthquake records
- Updating existing earthquake records
- Deleting earthquake records with confirmation
- Earthquake magnitude distribution chart
- Average earthquake depth statistics
- Maximum earthquake depth statistics
- Automated unit testing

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
## CRUD Functionality

The application supports four CRUD operations.
## Earthquake Data Visualisation

The Streamlit dashboard provides visualisations
and statistics to help users explore earthquake data.

### Magnitude Distribution

A bar chart displays the distribution of earthquake
magnitudes across different magnitude ranges.

Pandas is used to process numerical magnitude values
and calculate the frequency within each range.

### Earthquake Depth Statistics

The dashboard displays:

- Average earthquake depth in kilometres
- Maximum earthquake depth in kilometres

These statistics are calculated using Pandas.

The charts and statistics currently use the records
loaded into the dashboard's data preview, which
is limited to the first 100 records.
### Create

Authenticated users can add new earthquake records
to the SQLite database.

### Read

Users can retrieve individual earthquake records
using their unique Record ID.

### Update

Users can modify existing earthquake records
using their Record ID.

### Delete

Users can remove earthquake records using their
Record ID and a confirmation checkbox.

These operations are implemented using Python
functions in app_model/records.py.
## Running Automated Tests

The application uses Python's unittest framework
for automated testing.

Run all tests from the project directory:

    python -m unittest discover -s tests -v

The project contains eight automated tests.

### Authentication Tests

1. Empty username validation
2. Correct password verification
3. Password hashing with random salts
4. Short password validation
5. Duplicate username validation

### Database Tests

6. SQLite users table creation
7. CSV data loading

### CRUD Test

8. Creating and retrieving an earthquake record

### Testing Results

All eight automated tests passed successfully.

Result: Ran 8 tests - OK

The database tests use temporary files or
in-memory SQLite databases to avoid modifying
the original earthquake dataset.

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

The application currently supports:

- External earthquake data collection
- CSV data storage
- SQLite database integration
- Secure user authentication
- Protected Streamlit dashboard
- Create, Read, Update and Delete operations
- Earthquake magnitude distribution visualisation
- Earthquake depth statistics
- Eight passing automated tests

The core application features have been
implemented and tested.
## Author

CST1510 Coursework 2