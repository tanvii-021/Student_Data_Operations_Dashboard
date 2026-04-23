import os
import logging
from flask import Flask, render_template, request, redirect, url_for, jsonify
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- STRUCTURED LOGGING CONFIGURATION ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('app.log')
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# --- DATABASE CONFIGURATION ---
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'student_db')
}

def get_db_connection():
    """
    Establishes and returns a connection to the MySQL database.
    Includes robust error logging for connection failures.
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            logger.info("Successfully connected to MySQL database.")
            return connection
    except Error as e:
        logger.error(f"Critical Error: Database connection failed. {e}")
        return None

# --- ROUTES ---

@app.route('/')
def index():
    """
    GET /: Fetch all student records and display them on the dashboard.
    """
    conn = get_db_connection()
    students = []
    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM students ORDER BY id DESC")
            students = cursor.fetchall()
            cursor.close()
            conn.close()
            logger.info(f"Retrieved {len(students)} student records.")
        except Error as e:
            logger.error(f"Error fetching students: {e}")
    else:
        logger.warning("Rendering index page without database connection.")
    
    return render_template('index.html', students=students)

@app.route('/add', methods=['POST'])
def add_student():
    """
    POST /add: Insert a new student record into the database.
    Accepts JSON data for production-grade API interaction.
    """
    data = request.get_json() if request.is_json else request.form
    name = data.get('name')
    email = data.get('email')
    course = data.get('course')

    if not name or not email or not course:
        logger.warning("Add attempt failed: Missing required fields.")
        return jsonify({"status": "error", "message": "All fields are required."}), 400

    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            query = "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, email, course))
            conn.commit()
            cursor.close()
            conn.close()
            logger.info(f"Successfully added student: {name} ({email})")
            return jsonify({"status": "success", "message": "Student record created."}), 201
        except Error as e:
            logger.error(f"Failed to add student: {e}")
            return jsonify({"status": "error", "message": str(e)}), 500
    
    return jsonify({"status": "error", "message": "Database connection unavailable."}), 503

@app.route('/update', methods=['POST'])
def update_student():
    """
    POST /update: Update details for an existing student record.
    Accepts JSON data.
    """
    data = request.get_json() if request.is_json else request.form
    student_id = data.get('id')
    name = data.get('name')
    email = data.get('email')
    course = data.get('course')

    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            query = "UPDATE students SET name=%s, email=%s, course=%s WHERE id=%s"
            cursor.execute(query, (name, email, course, student_id))
            conn.commit()
            cursor.close()
            conn.close()
            logger.info(f"Successfully updated student ID: {student_id}")
            return jsonify({"status": "success", "message": "Student record updated."})
        except Error as e:
            logger.error(f"Failed to update student ID {student_id}: {e}")
            return jsonify({"status": "error", "message": str(e)}), 500
            
    return jsonify({"status": "error", "message": "Database connection unavailable."}), 503

@app.route('/delete', methods=['POST'])
def delete_student():
    """
    POST /delete: Remove a student record from the database.
    Accepts JSON data.
    """
    data = request.get_json() if request.is_json else request.form
    student_id = data.get('id')
    
    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
            conn.commit()
            cursor.close()
            conn.close()
            logger.info(f"Successfully deleted student ID: {student_id}")
            return jsonify({"status": "success", "message": "Student record deleted."})
        except Error as e:
            logger.error(f"Failed to delete student ID {student_id}: {e}")
            return jsonify({"status": "error", "message": str(e)}), 500

    return jsonify({"status": "error", "message": "Database connection unavailable."}), 503

if __name__ == '__main__':
    logger.info("Starting Student Data Operations Dashboard server...")
    app.run(debug=True, port=5000)
