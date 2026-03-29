"""
User Dashboard Project Readme
===========================

A simple user dashboard application built with Flask.

"""
__version__ = '1.0.0'

"""
Requirements
------------

* Python 3.8+
* Flask 2.0.2
* Flask-SQLAlchemy 2.5.1
* Flask-WTF 1.0.0
* Flask-Login 0.5.0
* Flask-Migrate 3.0.0

"""
requirements = [
    'Flask==2.0.2',
    'Flask-SQLAlchemy==2.5.1',
    'Flask-WTF==1.0.0',
    'Flask-Login==0.5.0',
    'Flask-Migrate==3.0.0',
    'python-dotenv==0.19.2'
]

"""
Installation
------------

First, install the required packages:
```
pip install -r requirements.txt
```
Then, create a .env file in the root directory and add your environment variables:
```
FLASK_APP=app.py
FLASK_DEBUG=1
SQLALCHEMY_DATABASE_URI=sqlite:///user_dashboard.db
```
Finally, run the application:
```
flask run
```
"""