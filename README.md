Portfolio Website
Overview
This is a simple, responsive portfolio website built using Flask, a lightweight Python web framework. It features a clean homepage, a projects showcase, and a contact form for user inquiries. The application is designed for personal portfolios, with easy extensibility for adding more projects or integrating a database/email service.

Features
Homepage: A welcoming landing page with portfolio highlights (render index.html).
Projects Page: Displays a list of projects with titles, descriptions, technologies, and links (render projects.html). Currently includes a sample Todo App project; easily add more via the projects_data list or a database.
Contact Form: Handles GET/POST requests for a simple form submission. Uses Flask's flash for success/error messages. Extend with email integration (e.g., via smtplib or SendGrid).
Flash Messages: User-friendly feedback for form submissions.
Debug Mode: Enabled for development; disable in production.

Tech Stack
Backend: Python 3.x, Flask
Frontend: HTML templates (Jinja2), optional CSS/JS for styling (add Bootstrap or similar)
Database: None (static data for now; integrate SQLAlchemy for persistence)
Deployment: Compatible with Heroku, Vercel, or any WSGI server (e.g., Gunicorn)

Installation
1.Prerequisites:
Python 3.6+ installed.
Git for cloning the repo.

2.Clone the Repository:
git clone https://github.com/yourusername/portfolio-flask.git
cd portfolio-flask

3.Set Up Virtual Environment (Recommended):
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

4.Install Dependencies:
Create a requirements.txt file with:
Flask==3.0.0

Then run:
pip install -r requirements.txt

5.Configure Secret Key:
In app.py, replace 'your_secret_key_here' with a secure random string (e.g., generate via os.urandom(24).hex()).

6.Create Templates Directory:
Ensure a templates/ folder exists with:
index.html: Basic homepage template.
projects.html: Template to loop over projects data.
contact.html: Form with fields for name, email, message.

Usage

1.Run the Application:
python app.py
The server starts at http://127.0.0.1:5000/ in debug mode.

2.Navigate Pages:
Home: /
Projects: /projects
Contact: /contact (submit form to test flash messages).

3.Extending Projects: Edit the projects_data list in app.py to add more entries:
python
{
    'title': 'New Project',
    'description': 'Description here.',
    'tech': 'Tech stack',
    'link': 'https://github.com/...',
},

4.Email Integration (Optional):In the contact() route, add:
python
import smtplib
from email.mime.text import MimeText
# ... (SMTP setup and send logic)

Project Structure

portfolio_site/
├── app.py              # Main Flask application
├── templates/          # HTML templates
│   ├── index.html      # Portfolio homepage
│   └── contact.html    # Contact form page
└── static/             # Static assets
    └── style.css       # CSS styles
    
License
This project is licensed under the MIT License - see the LICENSE file for details.
Contact

Author: [Gadher Mehul]
Email: [gadhermehul7874@gmail.com]
GitHub: @gadhermehul7874-ship-it
