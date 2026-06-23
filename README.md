# Password Manager

## Project Description

Password Manager is a Python Tkinter-based desktop application that allows users to securely store, manage, search, and retrieve their passwords. The application uses SQLite as the database backend and GitHub for collaborative version control and project management.

## Features

* Secure login using a master password
* Add and save password records
* View stored passwords
* Search passwords by website or category
* Delete password records
* Password generator for strong passwords
* SQLite database integration
* GitHub-based collaborative development

## Technology Stack

### Frontend

* Python Tkinter

### Backend

* Python
* SQLite Database

### Security

* Password Hashing
* Password Encryption/Decryption

### Version Control

* Git
* GitHub

## Project Structure

Password-Manager/

├── main.py

├── database.py

├── security.py

├── password_generator.py

├── app_controller.py

├── screens/

│   ├── login.py

│   ├── dashboard.py

│   └── add_password.py

├── database/

│   └── passwords.db

└── README.md

## Database Schema

Table Name: passwords

Fields:

* id (Primary Key, AUTOINCREMENT)
* website
* username
* password
* category
* date_added

## Installation and Setup

1. Clone the repository
2. Navigate to the project folder
3. Run the application

Commands:

git clone <repository-url>

cd Password-Manager

python main.py

## Team Contributions

### Member 1

* Backend Development
* SQLite Database
* Security Module
* GitHub Repository Management
* Documentation

### Member 2

* Tkinter GUI Development
* Login Screen
* Dashboard Screen
* Add Password Screen

### Member 3

* GUI and Database Integration
* AppController Development
* Password Generator
* Testing and Debugging

## GitHub Workflow

* Feature branches used by all members
* Pull Requests created for code review
* GitHub Issues used for task tracking
* Final code merged into main branch

## Future Improvements

* Multi-Factor Authentication (MFA)
* Password Strength Checker
* Advanced Encryption Methods
