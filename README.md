# Student Data Operations Dashboard

A production-grade, minimalist CRUD application for managing student records. Designed with an "Industrial Professional" aesthetic, this dashboard provides a clean interface for data entry, retrieval, and management.

## 🚀 Overview

This project serves as a robust template for student data management. It leverages Python (Flask) for a RESTful backend and MySQL for reliable data persistence. The UI is built with vanilla HTML/CSS/JS to ensure maximum performance and zero dependency bloat.

### Key Features
- **Industrial Design**: High-contrast, clean-line theme suitable for professional environments.
- **RESTful API Architecture**: Follows best practices for data operations.
- **Structured Logging**: Comprehensive tracking of database connections and operational events.
- **Operational Safety**: Built-in error handling for database failures.

## 🛠 Tech Stack
- **Backend**: Python 3.x, Flask
- **Database**: MySQL 8.0+
- **Frontend**: HTML5, Vanilla CSS3 (Custom Tokens), JavaScript (ES6)
- **Security**: Environment variable configuration via `python-dotenv`

## 📋 Prerequisites
- Python 3.8 or higher
- MySQL Server installed and running
- `pip` (Python package manager)

## ⚙️ Installation & Setup

### 1. Clone & Navigate
```bash
git clone <repository-url>
cd student_operation_dash
```

### 2. Database Initialization
Log into your MySQL terminal and run:
```sql
SOURCE schema.sql;
```
This creates the `student_db` database and the `students` table.

### 3. Environment Configuration
Create a `.env` file in the root directory:
```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=student_db
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python app.py
```
Access the dashboard at `http://127.0.0.1:5000`.

## 📡 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Displays the main dashboard with all student records. |
| `POST` | `/add` | Registers a new student record. |
| `POST` | `/update` | Modifies an existing student's details. |
| `POST` | `/delete` | Removes a student record permanently. |

## 📝 Logging & Debugging
The application uses a structured logging block. Logs are output to:
1. **Console**: Real-time operational feedback.
2. **`app.log`**: Persistent log file for historical debugging.

Check `app.log` if you encounter database connection issues or server errors.

---
*Built with AI-Augmented Development best practices by Antigravity.*
# Student_Data_Operations_Dashboard
