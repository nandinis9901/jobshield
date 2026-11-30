from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to JobShield!</h1>
    <h2>AI-Powered Fake Job and Internship Detection System</h2>
    <p>Protect yourself from fake job offers.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)