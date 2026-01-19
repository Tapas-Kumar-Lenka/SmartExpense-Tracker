# Expense Tracker with Chatbot

This project is a web-based Expense Tracker application designed to help users record, manage, and analyze daily expenses efficiently. The application also includes a chatbot feature to assist users with expense-related queries.

--------------------------------------------------

FEATURES

- Add, update, and delete expenses
- Categorize expenses for better tracking
- Track total expenses and balance
- Chatbot integration for user assistance
- Clean and simple user interface
- Modular and scalable backend design

--------------------------------------------------

PROJECT STRUCTURE

app.py
db_handler.py
requirements.txt
routes/
  expense_routes.py
  chatbot_routes.py
services/
  expense_service.py
  reg_chat_service.py
static/
  style/
    style.css
templates/

--------------------------------------------------

DESCRIPTION OF KEY COMPONENTS

app.py
Main application entry point

db_handler.py
Handles database connections and queries

expense_routes.py
Defines routes related to expense operations

chatbot_routes.py
Handles chatbot-related routes

expense_service.py
Contains business logic for expense management

reg_chat_service.py
Implements chatbot service logic

style
Contains CSS files for user interface styling

requirements.txt
Lists required Python dependencies

--------------------------------------------------

TECHNOLOGIES USED

Python  
Flask  
HTML and CSS  
SQLite / Database handler  
RESTful API architecture  

--------------------------------------------------

INSTALLATION AND SETUP

1. Clone the repository
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker

2. Create and activate a virtual environment (optional)
python -m venv venv
source venv/bin/activate

For Windows:
venv\Scripts\activate

3. Install required dependencies
pip install -r requirements.txt

4. Run the application
python app.py

5. Open a web browser and navigate to
http://127.0.0.1:5000/

--------------------------------------------------

USE CASE

This application is suitable for students, beginners learning Flask, and individuals looking for a simple personal expense management system.

--------------------------------------------------

FUTURE ENHANCEMENTS

- User authentication and authorization
- Expense analytics and visualizations
- Budget planning and alerts
- Enhanced chatbot intelligence

--------------------------------------------------

CONTRIBUTING

Contributions are welcome. Please fork the repository and submit a pull request for review.

--------------------------------------------------

LICENSE

This project is intended for educational and personal use.
