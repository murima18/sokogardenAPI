from flask import *

# initialize flask
app=Flask(__name__)

# create a root/end point
@app.route("/api/home")
def home():
    return jsonify({"Message":"welcome to home api"})

# create a route for products 

@app.route("/api/product")
def product():
    return jsonify({"Message":"welcome to products api"})

# create route for services

@app.route("/api/services")
def services():
    return jsonify({"Message":"welcome to our services api"})

# post method

@app.route("/api/calc",methods=["POST"])
def calc():
    # request user input
    num1=request.form["num1"]
    num2=request.form["num2"]

    sum=int(num1)+int(num2)
    
    return jsonify({"answer":sum})

@app.route("/api/multiply",methods=["POST"])
def multiply():
    # request user input
    num1=request.form["num1"]
    num2=request.form["num2"]

    ans=int(num1)*int(num2)
    
    return jsonify({"answer":ans})

@app.route("/api/message")
def message():
    return jsonify({"Message":"Welcome to modcom"})
   












app.run(debug=True)