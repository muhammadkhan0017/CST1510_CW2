### COVID-19 Data Explorer

**Streamlit web application for exploring, managing and asking AI powered questions about COVID-19 data.**


## About

COVID 19 Data Explorer is a web application designed to help users explore and manage the COVID 19 statistics from different countries. It provides the user data searching, sorting,  dashboards, record management and an AI chat assistant.
The application uses a COVID 19 dataset stored  as a CSV file and loaded into an SQLite database. The AI assistant uses Groq to answer questions based on the dataset.


## Features
- **Secure login** – user registration and sign in with bcrypt password hashing.
- **SQLite database** – It stores users and COVID-19 records.
- **Data page** – displays, searches and sorts COVID-19 records.
- **Dashboard** – interactive charts and statistics .
- **Manage page** – add, edit and delete database records.
- **AI chat page** – ask questions about COVID-19 data using the Groq AI service.
- **Session management** – protects application pages from unauthorised access.

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Web application | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data processing | pandas |
| AI | Groq API, OpenAI Python library |


## Getting Started

### Prerequisites

- Python 3.11
- Visual Studio Code 
- Git 

### Installation

1. Open the project folder in your terminal.

2. Created a virtual environment:
```bash
python -m venv .venv
```

3. Activate the environment.
Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

4. Install the required packages:
```bash
python -m pip install -r requirements.txt
```

5. Make sure the project data files are present in the `DATA` folder.

6. If the database needs to be populated, run the project's data-loading script:
```bash
python load_data.py
```

7. Start the application:
```bash
streamlit run main.py
```

## Configuration

The AI assistant requires a Groq API key.

A file named `.streamlit/secrets.toml` and add:

AI_API_KEY = "api key"


## Usage

1. **Register:** Create a new user account.
2. **Log in:** Sign in using your account details.
3. **Data:** View, search and sort COVID-19 records.
4. **Dashboard:** Explore statistics and charts using the available filters.
5. **Manage:** Add, edit or delete records.
6. **Ask AI:** Ask questions about the dataset using the chat assistant.
7. **Log out:** End your application securely.

## Project Structure


CST1510_CW2/
├── main.py
├── fetch_data.py
├── load_data.py
├── app_model/
│   ├── __init__.py
│   ├── ai.py
│   ├── db.py
│   ├── schema.py
│   ├── session.py
│   ├── users.py
│   └── records.py
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── DATA/
│   ├── raw.csv
│   └── app.db
├── .streamlit/
│   ├── secrets.toml
│   └── secrets.toml.example
├── practice/
│   ├── practice_app.py
│   └── practice_state.py
├── .venv/
├── .gitignore
├── requirements.txt
└── README.md


## Testing

The application should be tested to check that its main features work correctly.

Suggested manual checks:

- Register a new account and log in.
- Check that incorrect login details are rejected.
- Search and sort COVID-19 records.
- Check the dashboard filters and charts.
- Add, edit and delete a test record.
- Ask the AI assistant questions about the dataset.
- Check that logged-out users cannot access protected pages.


## Security

- Passwords are hashed using bcrypt rather than stored as plain text.
- SQL queries use parameterised values where appropriate.
- API keys are stored privately in `.streamlit/secrets.toml`.
- The real secrets file and database files are excluded through `.gitignore`.
- Protected pages use session checks to restrict access to logged-in users.

## Author

**Muhammad Hamid Khan**  
Student ID: M01111051

Built for **CST1510_CW2 **.

## Acknowledgements

- **Data:** COVID-19 dataset stored in `DATA/raw.csv`.The original dataset `https://disease.sh/v3/covid-19/countries`
- **Streamlit:** https://docs.streamlit.io/
- **pandas:** https://pandas.pydata.org/
- **bcrypt:** https://pypi.org/project/bcrypt/
- **Groq:** https://console.groq.com/
- **OpenAI Python library:** https://pypi.org/project/openai/

**Generative AI:** Groq was integrated as the AI service for answering questions about the COVID-19 dataset.ChatGPT was also used for troubleshooting.
