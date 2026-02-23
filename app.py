from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    Name: Ishtiyaq Noorani<br>
    AppID: 12345
    """

if __name__ == '__main__':
    app.run(port=5000)
