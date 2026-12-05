Phase 1 collects weather data from Open-Meteo for at least three urban locations and loads an approved mobility dataset.
It cleans and enriches both sources, then loads them into the `CityPulse_Warehouse` PostgreSQL database and validates the results.

## Prerequisites

According to the assignment, Phase 1 uses Open-Meteo, a public or instructor-approved mobility dataset, PostgreSQL, Python, and SQLAlchemy. The work must include weather, mobility, and location data; documented cleaning operations; related warehouse tables; and repeatable loading that avoids duplicate records.

**Suggested setup, not specified by the assignment:** Python 3.10 or newer, Git, and Jupyter Notebook for running the submitted notebook. Follow the Python version used by the project if its files specify one.

## Set up a local copy

1. Install Python and PostgreSQL. During PostgreSQL setup, store your local password securely; do not put it in this README or submitted files.
2. Copy the project files to your computer and open a terminal in the project folder containing `requirements.txt`.
3. Create a separate virtual environment for this project:

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, install the packages listed for the project:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If `requirements.txt` does not include Jupyter and you need it to run the notebook, install it:

```bash
python -m pip install jupyter
```

> Package names and versions should come from the project's `requirements.txt`. The assignment does not specify a package list or versions.

## Set up PostgreSQL

Start PostgreSQL, then create the required database. You can run this in `psql` or in the pgAdmin Query Tool:

```sql
CREATE DATABASE "CityPulse_Warehouse";
```

**Suggestion:** Create a dedicated local user for the project and grant it access to this database, instead of using the administrator account for routine work. The exact commands for creating a user and granting permissions depend on your PostgreSQL installation. Do not share that user's password.

## Configure the connection securely

Connect from Python through SQLAlchemy, and keep credentials outside the notebook and repository. Set local environment variables, adjusting their names to match those read by the project code.

**Windows PowerShell — current terminal session only**

```powershell
$env:DB_HOST = "localhost"
$env:DB_PORT = "5432"
$env:DB_NAME = "CityPulse_Warehouse"
$env:DB_USER = "your_local_username"
$env:DB_PASSWORD = "your_local_password"
```

**macOS / Linux — current terminal session only**

```bash
export DB_HOST="localhost"
export DB_PORT="5432"
export DB_NAME="CityPulse_Warehouse"
export DB_USER="your_local_username"
export DB_PASSWORD="your_local_password"
```

A SQLAlchemy PostgreSQL connection URL commonly has this form. Substitute your local values, and do not publish the URL if it contains a password:

```text
postgresql+psycopg2://<USER>:<PASSWORD>@<HOST>:<PORT>/CityPulse_Warehouse
```

**Suggested detail:** Using `psycopg2` or a `.env` file requires the appropriate package in `requirements.txt` and code that reads it. The assignment does not require a particular PostgreSQL driver or configuration method, but it does prohibit putting credentials in submitted files. If you use Git, add local configuration files to `.gitignore`.

## Run Phase 1

After activating the environment and setting the connection variables, run commands from the project folder. The notebook or project entry point should perform weather and mobility extraction, transformation and validation, and then load the data into PostgreSQL.

If the submission is a Jupyter `.ipynb` notebook, open it and run the cells in order:

```bash
jupyter notebook
```

**The run command depends on the project files:** The assignment does not specify Python filenames or a standard command to start the pipeline, so use the notebook or entry point included in your project copy. Document the data sources, periods, and fields. After loading, compare source and target row counts and check for null values and duplicates.

## Phase 1 documentation checklist

- List at least three urban locations and their coordinates, the required weather fields, and the mobility data source, period, and field meanings.
- Document at least six meaningful cleaning or transformation operations in total, with at least three for each source, and explain why they are appropriate.
- Describe the weather, locations, and mobility trips or demand tables, including their relationships and suitable keys.
- Include validation results for row counts, null values, and duplicates after loading.

Source: the attached `Data_Engineering_Project (1).pdf`, **Part 1: Multi-Source ETL and Data Warehouse** and the submission requirements.
