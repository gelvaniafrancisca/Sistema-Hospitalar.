from flask import Flask
app = Flask(__name__)
@app.routr("/")
def home():
    return{"menssage": "Backend funcionando"}
if __name__ == "__main__":
    app.run(debug=True)