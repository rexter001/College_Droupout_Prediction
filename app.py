from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Khaja@123",
    database="dropout_prediction"
)

cursor = db.cursor()

# Home page
@app.route('/')
def home():
    return render_template("index.html")

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():

    name = request.form['name']
    attendance = int(request.form['attendance'])
    marks = int(request.form['marks'])

    # Simple prediction logic
    if attendance < 60 or marks < 50:
        risk = "High Risk"
    else:
        risk = "Low Risk"

    # Store student data in database
    cursor.execute(
        "INSERT INTO Student(name, age, class, school_name, location) VALUES(%s,%s,%s,%s,%s)",
        (name, 16, '10', 'Demo School', 'Chennai')
    )

    db.commit()

    return render_template("result.html", risk=risk)

if __name__ == "__main__":
    app.run(debug=True)
