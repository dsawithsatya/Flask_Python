from flask import Flask
app=Flask(__name__)   #It is used to create the appliction
@app.route("/satya")    #it is used route the data from python file to web page
def x():
    return "<h1>This is my first flask application</h1><br><h2>This is my 2nd tag</h2><form>User_name<input type='text' placeholder='username'><br><br>password<input type='password' placeholder='Password'><br><br><input style='background:blue;color:white;' type='submit' value='SUBMIT'></form>"

app.run(debug=True)