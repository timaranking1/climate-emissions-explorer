# Climate Emissions Explorer

[![Python Application Tests](https://github.com/timaranking1/climate-emissions-explorer/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/timaranking1/climate-emissions-explorer/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)

A database-driven web application for exploring and comparing
global CO₂ emissions, built with Python, Flask and SQLite.

The project combines backend development, relational database
design, automated testing and application security.

[Security Review](SECURITY_REVIEW.md) |
[Automated Tests](tests/test_app.py) |
[Source Code](app.py)

## Application Preview

![Climate Emissions Dashboard](docs/screenshots/overview-1440.png)

<details>
<summary>View country comparison</summary>

![Country Comparison](docs/screenshots/comparison-1440.png)

</details>

<details>
<summary>View historical country records</summary>

![Country Details](docs/screenshots/country-1440.png)

</details>

<details>
<summary>View mobile interface</summary>

<img src="docs/screenshots/overview-390.png" width="300" alt="Mobile dashboard">

</details>

## Project Overview

Climate Emissions Explorer processes a subset of 5,000
emissions records from Our World in Data, allowing users
to explore historical emissions and compare countries.

I developed the application as part of my MSc in Information
Technology with Cybersecurity at the University of Aberdeen
and subsequently extended it through an independent
application security review.

## Key Features

- Interactive country search and filtering
- Historical CO₂ emissions exploration
- Side-by-side country comparisons
- Relational database integration
- Input validation and custom error handling
- HTTP security headers
- Automated regression testing

## Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| Backend | Flask |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| Frontend | HTML, CSS, Jinja |
| Data Processing | Pandas |
| Testing | pytest |
| Dependency Auditing | pip-audit |
| Version Control | Git and GitHub |

## Application Security

I conducted an internal security review and implemented
improvements across several areas.

| Security Control | Status |
|---|---|
| Server-side input validation | Implemented |
| HTML output escaping | Verified |
| Clickjacking protection | Implemented |
| MIME sniffing protection | Implemented |
| Content Security Policy | Implemented |
| Secure debug configuration | Implemented |
| Dependency vulnerability remediation | Verified locally |

The automated test suite expanded from 6 to 18 passing
tests. The final dependency audit on 18 December 2026
reported no known vulnerabilities in the assessed environment.

[Read the full application security review](SECURITY_REVIEW.md)

## Data Source

The application uses the
[Our World in Data CO₂ dataset](https://github.com/owid/co2-data).

The data processing pipeline:

- Filters records between 2000 and 2023.
- Excludes records without ISO codes or CO₂ values.
- Selects the first 5,000 qualifying records.
- Converts missing numerical values to database nulls.
- Stores processed records in SQLite.

The selected subset does not represent complete global coverage.

## Database Design

The application uses two relational tables connected through
a one-to-many relationship.

| Table | Purpose |
|---|---|
| countries | Stores country names and ISO codes |
| emission_records | Stores annual emissions, population and GDP |

Each emission record references a country through a foreign key.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/timaranking1/climate-emissions-explorer.git
cd climate-emissions-explorer
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

macOS and Linux:

```bash
source venv/bin/activate
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Initialise the database

The required CSV dataset is included in the repository.

```bash
python init_db.py
```

> **Warning:** This command drops and recreates the application
> database tables. Existing application data will be lost.

### 6. Run the application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Debug mode is disabled by default.

## Testing

The application includes 18 automated tests covering:

- Application routes and page rendering
- Country searches and comparisons
- Invalid and nonexistent country IDs
- Input length validation
- Boundary conditions
- HTML output escaping
- HTTP security headers

Run the test suite:

```bash
python -m pytest -v
```

Tests use a temporary SQLite database to isolate test data
from the application database.

## Dependency Security

Install and run the dependency auditing tool:

```bash
python -m pip install pip-audit
python -m pip_audit
```

## Future Improvements

- Interactive emissions visualisations
- Expanded dataset coverage
- Automated dependency monitoring
- Production deployment

## Author

**Emmanuel Effa**

MSc Information Technology with Cybersecurity  
University of Aberdeen

[GitHub Profile](https://github.com/timaranking1)