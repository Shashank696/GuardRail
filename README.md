# GuardRail – AI-Powered Comment Moderation System

## 1. Project Overview

GuardRail is an AI-powered comment moderation system that automatically analyzes user comments to detect toxic content and personally identifiable information (PII).

It uses the `unitary/toxic-bert` model for toxicity detection and regular expressions for PII detection and redaction. Based on the analysis, comments are automatically classified as PUBLISHED, HELD, or BLOCKED.

## 2. Features

- AI-powered toxicity detection using Toxic-BERT.
- Detection of six toxicity categories.
- PII detection for email addresses, phone numbers, and IDs.
- Automatic PII redaction.
- Three-level comment moderation.
- Thread and comment management.
- Manual moderation of held comments.
- MongoDB database integration.
- FastAPI REST API.
- Frontend dashboard with moderation statistics.
- Rate limiting: maximum 5 requests per author per 60 seconds.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PyTorch | AI model execution |
| Hugging Face Transformers | Toxic-BERT model |
| MongoDB | Database |
| PyMongo | MongoDB connection |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Regular Expressions | PII detection |

## 4. Project Structure

```text
GuardRail/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── routers/
│   │   ├── threads.py
│   │   └── moderation.py
│   ├── services/
│   │   ├── moderator.py
│   │   └── rate_limiter.py
│   └── models/
│       └── schemas.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── notebooks/
│   └── PS9_GuardRail_Colab.ipynb
│
├── postman/
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## 5. Installation and Setup

### Step 1: Clone or download the project

Open the project folder in VS Code.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it in Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MongoDB

Make sure MongoDB Server is running.

Create a `.env` file in the project root:

```env
MONGODB_URL=mongodb://localhost:27017
```

### Step 5: Start the backend

Open the terminal in VS Code:

```bash
cd backend
python -m uvicorn main:app --reload
```

The backend will run at:

`http://127.0.0.1:8000`

### Step 6: Open the API documentation

Visit:

`http://127.0.0.1:8000/docs`

FastAPI provides interactive API documentation for testing endpoints.

### Step 7: Run the frontend

Open `frontend/index.html` using the VS Code Live Server extension.

## 6. AI Moderation Logic

GuardRail uses the Hugging Face model:

`unitary/toxic-bert`

The model generates six independent toxicity scores:

- toxic
- severe_toxic
- obscene
- threat
- insult
- identity_hate

The maximum score is used to determine the moderation status.

### Moderation Thresholds

| Maximum Score | Moderation Status |
|---|---|
| Below 0.45 | PUBLISHED |
| 0.45 to 0.75 | HELD |
| Above 0.75 | BLOCKED |

## 7. PII Detection and Redaction

GuardRail detects the following personal information:

| PII Type | Replacement |
|---|---|
| Email | `[REDACTED_EMAIL]` |
| Phone | `[REDACTED_PHONE]` |
| ID | `[REDACTED_ID]` |

Detected information is redacted before the comment is analyzed and stored.

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/threads/` | Create a thread |
| GET | `/threads/` | Get all threads |
| POST | `/threads/{id}/comments` | Submit a comment |
| GET | `/threads/{id}/comments` | Get published comments |
| GET | `/moderation/queue` | Get held comments |
| POST | `/moderation/{id}/decide` | Approve or block a held comment |
| GET | `/moderation/stats` | Get moderation statistics |

## 9. Database

GuardRail uses MongoDB.

Database name:

`guardrail_db`

Collections:

- `threads` – Stores thread information.
- `comments` – Stores sanitized comments, toxicity scores, PII information, moderation status, and timestamps.

## 10. Rate Limiting

The application implements rate limiting to restrict each author to a maximum of 5 requests within 60 seconds.

If the limit is exceeded, the API returns HTTP status code `429 Too Many Requests` and includes a `Retry-After` header.

## 11. Testing

The application was tested using:

- FastAPI Swagger UI.
- Postman for selected API requests.
- Frontend dashboard.
- MongoDB connectivity checks.
- PII redaction checks.
- Toxicity classification checks.
- Moderation queue and decision workflow.

## 12. AI Model Notebook

The project includes a Google Colab notebook:

`notebooks/PS9_GuardRail_Colab.ipynb`

It demonstrates Toxic-BERT loading, toxicity analysis, PII detection, redaction, and moderation classification.

## 13. Future Improvements

- Live comment feed with visible moderation statuses.
- Real-time moderation updates.
- Improved PII detection.
- Authentication and role-based moderator access.
- Persistent distributed rate limiting.

## 14. Conclusion

GuardRail demonstrates how AI-based toxicity detection and PII redaction can be combined with FastAPI and MongoDB to build a comment moderation system.

It provides automated moderation, manual review of held comments, and a frontend dashboard for managing the moderation process.

## AI conversation chat link :
https://chatgpt.com/share/6b25155a-a69c-83ee-92c7-0161c43c3b08
