# from flask import Flask
# app=Flask(__name__)
# def f1():
#     return "This is route function "
# app.add_url_rule("/s1",view_func=f1)
# app.run(debug=True)
from flask import Flask
app = Flask(__name__)

def f1():
    return "This is route function with the help of add_url_rule "

app.add_url_rule("/s1", view_func=f1)

if __name__ == "__main__":
    app.run(debug=True,port=5002)
