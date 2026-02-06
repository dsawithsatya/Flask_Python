from flask import Flask
from flask_restful import Api,Resource 
app=Flask(__name__)
v1=Api(app)
x1={
    1:{"name":"satya"},
    2:{"name":"siva"},
    3:{"name":"Kaja"}
}
class x(Resource):
    def get(self,x):
        return x1[x]
v1.add_resource(x,"/<int:x>")
app.run(debug=True)
