from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to My Flask Application!"

@app.route('/about')
def about():
    return "This is a Flask application for learning CI/CD."

@app.route('/hello')
def hello():
    return "Hello! Flask application is working successfully."

if __name__ == '__main__':
    app.run(debug=True)