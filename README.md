# Crowdfunding Console App

A console-based crowdfunding platform built with Python and MySQL.

## Project Overview

A crowdfunding management system that allows users to create, manage, and search for crowdfunded projects. The application features user authentication, email and phone validation, and project CRUD operations.

## Features

- User registration and login with bcrypt password encryption
- Email validation (standard email format)
- Egyptian phone number validation (01X-XXXXXXXXX)
- Create, read, update, and delete projects
- Search projects by date range
- MySQL database integration
- Colorized console interface with colorama

## Requirements

- Python 3.7+
- MySQL Server
- Dependencies from `requirment.txt`

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/crowdfunding-consoleapp.git
cd crowdfunding-consoleapp/crwf
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install -r requirment.txt
```

4. Configure environment variables:
```bash
Copy .env.example to .env and update database credentials
```

5. Run the application:
```bash
python view.py
```

## Project Structure

```
crwf/
├── auth.py          - User authentication and registration
├── database.py      - Database connection handler
├── project.py       - Project management operations
├── view.py          - Main console interface
├── requirment.txt   - Project dependencies
├── .env             - Environment variables (not in Git)
├── .env.example     - Template for .env file
├── .gitignore       - Git exclusion rules
└── README.md        - This file
```

## Usage

### Register
- Select option 1 from main menu
- Provide first name, last name, email, password, and Egyptian phone number

### Login
- Select option 2 from main menu
- Enter credentials to access project dashboard

### Manage Projects
After login, you can:
- Create new projects with title, details, target amount, and date range
- View all projects in the system
- Edit your own projects
- Delete your projects
- Search projects by date

## Security

- Passwords are encrypted with bcrypt
- Email format validation
- Phone number format validation
- Environment variables stored in .env (excluded from version control)

## License

MIT License - See LICENSE file for details
