from flask import Flask, request, jsonify, render_template, session
import requests
import re

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret key

responses = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there!",
    "can you help me?": "Yes, I can help. What do you need?",
}

def get_status(request_id):
    try:
        response = requests.get(f"http://localhost:8080/api/status/{request_id}")
        if response.status_code == 200:
            return response.text
        else:
            return "Error retrieving status"
    except:
        return "Unable to connect to server"

def get_employee(emp_id):
    try:
        response = requests.get(f"http://localhost:8080/api/employee/{emp_id}")
        if response.status_code == 200:
            emp = response.json()
            return f"Employee ID: {emp['id']}\n Name: {emp['name']}\n Work Location: {emp['workLocation']}\nJoining Date: {emp['joiningDate']}"
            
        else:
            return "Employee not found"
    except:
        return "Unable to connect to server"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_input = data['message'].strip().lower()

    if 'asking_id' in session and session['asking_id']:
        # This is the ID response for status
        request_id = user_input.strip()
        if request_id.isdigit():
            status = get_status(request_id)
            if status == "Request not found":
                response = "Request not found. Please provide a valid request ID."
            else:
                response = f"Your request status is {status}"
                session['asking_id'] = False
        else:
            response = "Please provide a valid request ID (numbers only)."
    elif 'asking_emp_id' in session and session['asking_emp_id']:
        # This is the ID response for employee
        emp_id = user_input.strip()
        if emp_id.isdigit():
            emp_details = get_employee(emp_id)
            if emp_details == "Employee not found":
                response = "Employee not found. Please provide a valid employee ID."
            else:
                response = f"{emp_details}"
                session['asking_emp_id'] = False
        else:
            response = "Please provide a valid employee ID (numbers only)."
    else:
        if "status" in user_input:
            response = "Please provide valid request ID."
            session['asking_id'] = True
        elif "employee" in user_input or "emp" in user_input:
            response = "Please provide valid employee ID."
            session['asking_emp_id'] = True
        elif user_input in responses:
            response = responses[user_input]
        else:
            response = "I'm sorry, I don't understand."

    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)