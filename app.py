from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a random secret in production

@app.route('/')
def index():
    """Serve the main portfolio page."""
    return render_template('index.html')

@app.route('/projects')
def projects():
    """Serve the projects page."""
    # Sample projects data (pass to template; extend with DB if needed)
    projects_data = [
        {
            'title': 'Todo App',
            'description': 'A Flask-based task manager with user authentication and real-time updates.',
            'tech': 'Flask, SQLAlchemy, JavaScript',
            'link': 'https://github.com/gadhermehul7874-ship-it/To-Do-List-Application-Console-based-'
        },
    ]
    return render_template('projects.html', projects=projects_data)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Serve and handle the contact form."""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # For demo: Flash a success message. Extend with email sending (e.g., via smtplib).
        if name and email and message:
            flash(f'Thanks, {name}! We received your message from {email}: "{message}".', 'success')
        else:
            flash('Please fill out all fields.', 'error')
        
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
