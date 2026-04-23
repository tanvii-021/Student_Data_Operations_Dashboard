# 🎓 Student Data Operations Dashboard

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Framework-Flask-black.svg)
![MySQL](https://img.shields.io/badge/Database-MySQL-orange.svg)
![Status](https://img.shields.io/badge/Status-Production_Ready-success.svg)

An enterprise-grade, lightweight CRUD application engineered for seamless student record management. Designed with an "Industrial Professional" aesthetic, this dashboard prioritizes operational efficiency, data integrity, and modern API standards.

---

## 📑 Executive Summary

This project demonstrates a fully functional, end-to-end web application without relying on heavy frontend frameworks. By utilizing **Vanilla JavaScript (Fetch API)** and a **RESTful Python/Flask Backend**, it achieves lightning-fast performance and serves as a perfect blueprint for intermediate-to-advanced software engineering interviews.

---

## ⚡ Core Features

*   **Asynchronous Operations**: All data mutations (Add, Update, Delete) are handled via asynchronous JSON payloads, eliminating jarring page reloads.
*   **Industrial Aesthetic**: A high-contrast UI utilizing custom CSS tokens (`Dark Slate` and `White`) for maximum readability in professional environments.
*   **Data Integrity Shields**: Built-in deletion confirmations prevent accidental data loss.
*   **Safe Data Passing**: Eliminates Cross-Site Scripting (XSS) risks by passing backend variables to the frontend via HTML5 `data-*` attributes rather than inline JSON parsing.
*   **Defensive DB Architecture**: Application gracefully handles MySQL connection failures without crashing, logging errors and returning structured `503 Service Unavailable` JSON responses.

---

## 🛠 Technology Stack

### Backend
*   **Language**: Python 3.x
*   **Web Framework**: Flask
*   **Database Driver**: `mysql-connector-python`
*   **Environment Management**: `python-dotenv`

### Frontend
*   **Markup**: HTML5 (Semantic Structure)
*   **Styling**: Vanilla CSS3 (Flexbox, CSS Variables, Modal Overlays)
*   **Logic**: Vanilla JavaScript (ES6+, Promises, Fetch API)

### Database
*   **Engine**: MySQL 8.0+

---

## 🏗 Architecture & Design Patterns

To ensure interview-readiness and production quality, the following patterns were implemented:

1.  **Structured Logging**: A dedicated `logging` block routes standard operations (`INFO`) and exceptions (`ERROR`) to both the console output and a persistent `app.log` file.
2.  **RESTful JSON Handshakes**: The backend is agnostic to form-data. It actively seeks `application/json` payloads via `request.get_json()`, ensuring the API can be consumed by external services or mobile apps in the future.
3.  **Single Responsibility UI**: The `index.html` file utilizes a single, dynamic modal for both creating and updating records, reducing DOM bloat and maintaining DRY (Don't Repeat Yourself) principles.

---

## 🗄️ Database Schema

The system relies on a unified `students` table within the `student_db` database.

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique identifier for the student. |
| `name` | `VARCHAR(100)` | `NOT NULL` | Full legal name. |
| `email` | `VARCHAR(100)` | `NOT NULL`, `UNIQUE` | Contact email address. |
| `course` | `VARCHAR(100)` | `NOT NULL` | Enrolled module or degree. |
| `created_at` | `TIMESTAMP` | `DEFAULT CURRENT_TIMESTAMP` | Audit trail timestamp. |

---

## 🚀 Installation & Setup Guide

### 1. Repository Setup
```bash
git clone https://github.com/tanvii-021/Student_Data_Operations_Dashboard.git
cd Student_Data_Operations_Dashboard
```

### 2. Database Initialization
Log into your MySQL terminal as root or a privileged user:
```sql
SOURCE schema.sql;
```

### 3. Environment Configuration
Create a secure `.env` file in the root directory. **Do not commit this file to version control.**
```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=student_db
```

### 4. Dependency Installation
Activate your virtual environment (recommended) and install the requirements:
```bash
pip install -r requirements.txt
```

### 5. Launch the Server
```bash
python app.py
```
*The dashboard will be accessible locally at `http://127.0.0.1:5000`.*

---

## 📡 API Reference Map

| HTTP Method | Endpoint | Payload Format | Description |
| :--- | :--- | :--- | :--- |
| **`GET`** | `/` | *None* | Renders the dashboard and fetches all records. |
| **`POST`** | `/add` | `JSON` | Validates and inserts a new student record. |
| **`POST`** | `/update`| `JSON` | Modifies an existing record based on `id`. |
| **`POST`** | `/delete`| `JSON` | Permanently removes a record based on `id`. |

---
*Developed with AI-Augmented Software Engineering Best Practices.*
