from flask import Flask,render_template
app=Flask(__name__)
@app.route("/sa")
def x1():
    return render_template("f1.html") 
app.run(debug=True,port=5001)