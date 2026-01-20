import os
from flask import Flask, render_template, request, redirect, url_for
from models import db, Event

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    events = Event.query.order_by(Event.timestamp.desc()).all()
    return render_template('index.html', events=events)

@app.route('/add', methods=['GET', 'POST'])
def add_event():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        new_event = Event(title=title, description=description)
        try:
            db.session.add(new_event)
            db.session.commit()
            return redirect(url_for('index'))
        except Exception as e:
            return f"There was an issue adding your event: {e}"
    return render_template('add_event.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
