# REST API

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/armstrong/<int:n>")
def armstrong(n):  
    total = 0
    nod = len(str(n))
    copy_n = n

    while (copy_n>0):
        last_digit = copy_n % 10
        total += last_digit ** nod
        copy_n //= 10

    if total == n:
        print(f"{n} is an armstrong number.")
        result = {
            "Number" : n,
            "Armstrong" : True,
            "Server IP" : "1.234.99.987832"
        }
    else:
        result = {
            "Number" : n,
            "Armstrong" : False,
            "Server IP" : "1.234.99.987832"

        }
        
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
