# app.py (vulnerable Python code for testing)
from flask import Flask, request

app = Flask(__name__)

@app.route('/greet')
def greet():
    name = request.args.get('name')
    # Vulnerable to XSS
    return f"Hello {name}"

if __name__ == '__main__':
    app.run(debug=True)
