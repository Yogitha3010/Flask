from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"

if __name__ == '__main__': #special variable that Python sets when the script is run directly
    app.run(debug=True)