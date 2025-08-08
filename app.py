from flask import Flask, render_template, jsonify, request, redirect, url_for, abort, session
from flask_cors import CORS
import logging
import numpy as np
from sklearn.linear_model import LinearRegression
import mysql.connector
from flask import Flask, request, jsonify, render_template
import mysql.connector
import numpy as np
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier


app = Flask(__name__)
CORS(app)  # Enable CORS
app.secret_key = 'your_secret_key'  # Required for session management

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Database connection configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Bhargav@200516',
    'database': 'student_performance'
}

# Route for the login page
@app.route('/')
def login():
    return render_template('login.html')

@app.route('/hod')
def hod():
    return render_template('hod.html')

# Route for home page after successful login
@app.route('/home')
def home():
    return render_template('home.html')

# Route for attendance page
@app.route('/icon1')
def attendance():
    return render_template('icon1.html')

# Route for communication skills page (icon2)
@app.route('/icon2')
def communication_skills():
    return render_template('icon2.html')

# Route for examination grades page (icon3)
@app.route('/icon3')
def examination_grades():
    return render_template('icon3.html')

# Route for prediction page (icon4)
@app.route('/icon4')
def icon4():
    return render_template('icon4.html')

# Route for new page (icon5)
@app.route('/icon5')
def icon5():
    return render_template('icon5.html')

# Route for icon6 page
@app.route('/icon6')
def icon6():
    return render_template('icon6.html')

@app.route('/helpdesk')
def helpdesk():
    return render_template('helpdesk.html')

@app.route('/aiassist')
def aiassist():
    return render_template('aiassist.html')

# Route to fetch attendance data based on the selected semester
@app.route('/get_attendance', methods=['GET'])
def get_attendance():
    semester = request.args.get('semester', type=int)

    if not semester:
        abort(400, description="Semester is required")

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT student_id, name, attendance_percentage 
        FROM students 
        WHERE semester = %s
        """
        app.logger.debug(f"Executing query: {query} with semester = {semester}")
        cursor.execute(query, (semester,))
        records = cursor.fetchall()

        cursor.close()
        conn.close()

        if records:
            return jsonify(records)
        else:
            return jsonify({"message": "No attendance records found for this semester."}), 404

    except Exception as e:
        app.logger.error(f"Error fetching attendance data: {str(e)}")
        abort(500, description=f"An error occurred: {str(e)}")

# Route to update attendance data
@app.route('/update_attendance', methods=['POST'])
def update_attendance():
    data = request.json
    student_id = data.get('student_id')
    semester = data.get('semester')
    attendance_percentage = data.get('attendance_percentage')

    if not student_id or not semester or attendance_percentage is None:
        abort(400, description="Invalid request: Missing student_id, semester, or attendance_percentage")

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE students 
            SET attendance_percentage = %s 
            WHERE student_id = %s AND semester = %s
        """, (attendance_percentage, student_id, semester))
        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({'status': 'success', 'message': 'Attendance updated successfully'})

    except Exception as e:
        app.logger.error(f"Error updating attendance data: {str(e)}")
        abort(500, description=f"An error occurred: {str(e)}")

# Route to fetch communication skills
@app.route('/get_communication_skills', methods=['GET'])
def get_communication_skills():
    semester = request.args.get('semester', type=int)

    if not semester:
        abort(400, description="Semester is required")

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT student_id, name, communication_skill 
        FROM students 
        WHERE semester = %s
        """
        cursor.execute(query, (semester,))
        records = cursor.fetchall()

        cursor.close()
        conn.close()

        if records:
            return jsonify(records)
        else:
            return jsonify({"message": "No communication skills records found for this semester."}), 404

    except Exception as e:
        app.logger.error(f"Error fetching communication skills data: {str(e)}")
        abort(500, description=f"An error occurred: {str(e)}")

# Route to fetch examination grades
@app.route('/get_examination_grade', methods=['GET'])
def get_examination_grades():
    semester = request.args.get('semester', type=int)

    if not semester:
        abort(400, description="Semester is required")

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT student_id, name, examination_grade
        FROM students 
        WHERE semester = %s
        """
        cursor.execute(query, (semester,))
        records = cursor.fetchall()

        cursor.close()
        conn.close()

        if records:
            return jsonify(records)
        else:
            return jsonify({"message": "No examination grade records found for this semester."}), 404

    except Exception as e:
        app.logger.error(f"Error fetching examination grades data: {str(e)}")
        abort(500, description=f"An error occurred: {str(e)}")

# Route to fetch student blood groups
@app.route('/students_blood_groups', methods=['GET'])
def get_student_blood_groups():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT ID, Name, blood_group
        FROM combined_student_info
        """
        cursor.execute(query)
        students = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify(students)

    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500

# Login validation
@app.route('/validate_login', methods=['POST'])
def validate_login():
    email = request.form.get('email')
    password = request.form.get('password')

    fixed_email = "CSEB@RECORD"
    fixed_password = "CSEB@RECORDENTRY"

    if email == fixed_email and password == fixed_password:
        return redirect(url_for('home'))
    else:
        return render_template('login.html', error="Invalid credentials. Please try again.")

# Route to fetch student details
@app.route('/students', methods=['GET'])
def get_students():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = "SELECT ID, Name, sport, programming_language FROM combined_student_info"
        cursor.execute(query)
        students = cursor.fetchall()
        cursor.close()
        conn.close()

        return jsonify(students)

    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500

# Route to fetch student contacts
@app.route('/students/contact', methods=['GET'])
def get_contact_students():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT ID, Name, FatherName, FatherMobile, StudentMobile, StudentEmail, course, DATE(dob) as dob, address, fee_status FROM combined_student_info")
        rows = cursor.fetchall()
        
        students = [{
            'Id': row['ID'],
            'Name': row['Name'],
            'FatherName': row['FatherName'],
            'FatherMobile': row['FatherMobile'],
            'StudentMobile': row['StudentMobile'],
            'StudentEmail': row['StudentEmail'],
            'course': row['course'],
            'dob': row['dob'],  # Date part only
            'address': row['address'],
            'fee_status': row['fee_status']
        } for row in rows]

        cursor.close()
        conn.close()

        return jsonify(students)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Fetching data from MySQL database for prediction model



# Mapping of letter grades to numerical labels
grade_map = {'A': 0, 'B': 1, 'C': 2}
reverse_grade_map = {0: 'A', 1: 'B', 2: 'C'}

# Fetch data from the database
def fetch_data_from_db():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT ID, Name, SEM1, SEM2, SEM3 FROM combined_student_info")
        rows = cursor.fetchall()
        
        data = {}
        for row in rows:
            student_id = row['ID']
            grades = [row['SEM1'], row['SEM2'], row['SEM3']]
            data[student_id] = {'name': row['Name'], 'grades': grades}

        cursor.close()
        conn.close()

        return data
    except Exception as e:
        app.logger.error(f"Error fetching data from database: {str(e)}")
        return {}

data = fetch_data_from_db()

# Prepare data
def prepare_data(data):
    X = []
    y = []

    for student_id, student_info in data.items():
        grades = student_info['grades']
        numerical_grades = [grade_map.get(grade, 2) for grade in grades]
        
        X.append(numerical_grades[:-1])  # SEM1, SEM2
        y.append(numerical_grades[-1])   # SEM3 (target)

    return np.array(X), np.array(y)

X, y = prepare_data(data)

# Get model
def get_model(model_name):
    if model_name == 'random_forest':
        return RandomForestClassifier()
    elif model_name == 'logistic_regression':
        return LogisticRegression(max_iter=1000)
    elif model_name == 'decision_tree':
        return DecisionTreeClassifier()
    elif model_name == 'knn':
        return KNeighborsClassifier()
    elif model_name == 'gradient_boosting':
        return GradientBoostingClassifier()
    elif model_name == 'linear_regression':
        return LinearRegression()
    else:
        return RandomForestClassifier()

# Predict helper
def predict_grade(model, grades, model_name):
    numerical_grades = [grade_map.get(grade, 2) for grade in grades]

    if model_name == 'linear_regression':
        # Special handling for Linear Regression
        predicted_value = model.predict([numerical_grades[:-1]])[0]
        predicted_value = round(predicted_value)

        # Ensure within valid range [0, 2]
        predicted_value = max(0, min(2, predicted_value))
    else:
        predicted_value = model.predict([numerical_grades[:-1]])[0]

    return reverse_grade_map.get(int(predicted_value), 'C')



# Prediction API
@app.route('/predict', methods=['POST'])
def predict():
    student_id = int(request.form['student_id'])
    model_name = request.form.get('model_name', 'random_forest')

    if student_id in data:
        student_info = data[student_id]
        grades = student_info['grades']

        temp_model = get_model(model_name)
        temp_model.fit(X, y)

        predicted_grade = predict_grade(temp_model, grades, model_name)

        return jsonify(student_name=student_info['name'], predicted_grade=predicted_grade)
    else:
        return jsonify(error="Student ID not found")




@app.route('/detained')
def detained():
    return render_template('detained.html')

def get_students_at_risk():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT student_id, name, 
            COALESCE(AVG(attendance_percentage), 0) AS average_attendance
        FROM students
        WHERE semester <= 3
        GROUP BY student_id, name
        HAVING average_attendance < 80;
        """
        cursor.execute(query)
        students = cursor.fetchall()
        cursor.close()
        conn.close()

        at_risk_students = [
            {
                "student_id": row["student_id"], 
                "name": row["name"], 
                "average_attendance": float(row["average_attendance"]) if row["average_attendance"] is not None else 0
            }
            for row in students
        ]

        return at_risk_students
    except Exception as e:
        app.logger.error(f"Error fetching at-risk students: {str(e)}")
        return []

@app.route('/students_at_risk')
def students_at_risk():
    try:
        students = get_students_at_risk()
        return jsonify({"at_risk_students": students})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Route for student login
@app.route('/loginstudent', methods=['GET', 'POST'])
def loginstudent():
    if request.method == 'POST':
        user_id = request.form['id']
        dob = request.form['dob']

        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM combined_student_info WHERE ID = %s AND dob = %s"
        cursor.execute(query, (user_id, dob))
        user = cursor.fetchone()

        if user:
            session['user_id'] = user_id
            query_students = "SELECT communication_skill, attendance_percentage, examination_grade FROM students WHERE semester = 3 AND student_id = %s"
            cursor.execute(query_students, (user_id,))
            student_data = cursor.fetchone()

            cursor.close()
            conn.close()

            return render_template('dashboard.html', user=user, student=student_data)
        else:
            cursor.close()
            conn.close()
            return "Invalid ID or DOB. Please try again."

    return render_template('loginstudent.html')

# Route for dashboard
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('loginstudent'))

    user_id = session['user_id']
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM combined_student_info WHERE ID = %s"
    cursor.execute(query, (user_id,))
    user = cursor.fetchone()

    query_students = "SELECT communication_skill, attendance_percentage, examination_grade FROM students WHERE student_id = %s"
    cursor.execute(query_students, (user_id,))
    student_data = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template('dashboard.html', user=user, student=student_data)

# Logout Route
@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)