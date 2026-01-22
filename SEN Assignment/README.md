Name: Okolie Uchechukwu Fidelis

Matric No:24/15922

Dept: Cybersecurity

Course Code:SEN201

PROJECT TITLE

Student Course Registration System (SCRS – Simple Python Version)

1. SOFTWARE DEVELOPMENT LIFE CYCLE (SDLC)

We still use the Waterfall Model, just simplified.

1.1 Requirement Analysis
Functional Requirements

Admin can add courses

Student can register for a course

System stores and displays registrations

Non-Functional Requirements

Python-only

Simple command-line interface

Persistent storage using SQLite

Single-file execution

1.2 System Design
Architecture

Single-file Monolithic Python Application

User Interface → Console

Business Logic → Python Functions

Data Storage → SQLite

Database Design

Table: students

id (INTEGER, Primary Key)

name (TEXT)

matric_number (TEXT)

Table: courses

id (INTEGER, Primary Key)

course_code (TEXT)

course_title (TEXT)

Table: registrations

id (INTEGER, Primary Key)

student_id (INTEGER)

course_id (INTEGER)

1.3 Implementation
2. PROJECT IMPLEMENTATION (SINGLE PYTHON FILE)
2.1 Project Structure
SCRS/
│
└── main.py
1.4 Testing
Sample Tests

Add course → stored in database

Register student → linked to course

View registrations → displays correct output

1.5 Deployment

Run using:

python main.py

1.6 Maintenance

Add validation

Add admin login

Export data to file