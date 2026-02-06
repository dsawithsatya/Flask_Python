# from flask import *
# app=Flask(__name__)
# @app.route("/login",methods=['GET'])
# def x1():
#     name=request.args.get("uname")
#     pas=request.args.get('upass')
#     if name=="satya" and pas=="satya":  
#         return "you entered the correct uname andpassword "
#     else:
#         return "you entered the wrong uname or password"
# app.run(debug=True,port=5001)


from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("f1.html")

@app.route("/login", methods=["POST"])
def login():
    name = request.form.get("username")
    password = request.form.get("password")

    if name == "satya" and password == "satya":
        return "Login Successful"
    else:
        return "Invalid Username or Password"

app.run(debug=True)
