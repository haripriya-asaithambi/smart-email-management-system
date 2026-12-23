# Smart Email Management System

An intelligent email management application that processes emails, automatically categorizes them, generates concise summaries, identifies actionable tasks, detects deadlines, and assigns priority levels.

The application provides a Streamlit dashboard connected to a FastAPI backend, with SQLite for data storage.

## 1. Features

- **Email Management:** Add and view individual emails.
- **Bulk Upload:** Import emails using CSV and JSON files.
- **Automatic Categorization:** Classify emails into categories such as Work, Personal, and Other.
- **Email Summarization:** Generate concise summaries of email content.
- **Task Extraction:** Identify actionable tasks from email messages.
- **Deadline Detection:** Extract deadlines when dates are explicitly mentioned.
- **Priority Detection:** Assign priority levels based on email content and urgency.
- **Task Management:** Track tasks and update their status.
- **Duplicate Detection:** Prevent duplicate emails from being stored.
- **Email Details:** View complete email information and associated tasks.
- **AI Integration:** Support Google Gemini for AI-powered email analysis, with rule-based fallback.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Data Validation | Pydantic |
| AI Integration | Google Gemini |
| API Communication | REST API |
| Testing | Pytest |

## 3. Project Structure

```text
smart-email-management/
│
├── app.py
├── requirements.txt
├── README.md
├── pytest.ini
├── .env.example
├── .gitignore
│
├── backend/
│   ├── __init__.py
│   ├── config.py
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── data/
│   ├── sample_emails.csv
│   ├── sample_emails.json
│   └── .gitkeep
│
├── tests/
│   └── test_setup.py
│
└── smart-email-single-file/
```

## 4. Installation and Setup

### Prerequisites

- Python 3.11 or later
- Visual Studio Code or another code editor
- PowerShell or terminal

### Step 1: Open the project directory

```powershell
cd "C:\Users\harip\Downloads\smart-email-phase1\smart-email-management"
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create your `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Configure the required environment variables in `.env`.

## 5. Running the Application

The application uses two separate processes.

### Terminal 1: Start the FastAPI backend

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

Backend URL:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### Terminal 2: Start the Streamlit frontend

```powershell
.\.venv\Scripts\python.exe -m streamlit run frontend/app.py --server.port 8503
```

Application URL:

http://localhost:8503

Keep both processes running while using the application.

## 6. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/emails` | Create and analyze an email |
| GET | `/emails` | Retrieve all emails |
| GET | `/emails/{email_id}` | Retrieve email details |
| POST | `/emails/upload` | Upload CSV or JSON email files |
| GET | `/tasks` | Retrieve extracted tasks |
| PATCH | `/tasks/{task_id}?status=Completed` | Update task status |
| GET | `/health` | Check backend health |

## 7. AI Integration

The application supports Google Gemini for AI-powered email analysis.

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Without a configured API key, the application uses rule-based demo mode.

In AI mode, email content is sent to Google for processing. Do not submit confidential or sensitive email content when using an external AI service.

## 8. Demo Mode

The application supports rule-based analysis without requiring an AI API key.

Demo mode provides:
- Keyword-based email categorization.
- Rule-based email summarization.
- Actionable task extraction.
- Deadline identification from recognized date formats.
- Priority classification.

Sample email loading uses rule-based analysis.

## 9. Database

The application uses SQLite with SQLAlchemy.

Email records and their associated tasks are stored in the database. Duplicate detection uses a content hash to prevent repeated email entries.

## 10. Testing

Run the automated tests:

```powershell
.\.venv\Scripts\python.exe -m pytest app.py -v
```

The test suite covers:
- Email creation and duplicate detection.
- Email analysis and task extraction.
- Input validation.
- Sample email processing.
- Demo mode.
- Mocked Gemini integration.
- API functionality.

## 11. Current Limitations

- Rule-based analysis relies on predefined keywords and patterns.
- Rule-based processing is primarily designed for English emails.
- Task extraction may not identify every action expressed in natural language.
- Deadline detection depends on recognized date formats.
- The API currently does not include user authentication.
- Gemini analysis requires a valid API key and internet connectivity.

## 12. Future Enhancements

- User authentication and role-based access.
- Improved natural language processing.
- Support for additional languages.
- Email integration with Gmail and Outlook.
- Advanced analytics and reporting.
- Automated reminders for approaching deadlines.

---

**Project:** Smart Email Management System  
**Architecture:** Streamlit + FastAPI + SQLite  
**AI Support:** Google Gemini with rule-based fallback