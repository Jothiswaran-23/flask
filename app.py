from flask import Flask,render_template,redirect,url_for,request
import sqlite3 as sql
# import mysql.connector
from flask_sqlalchemy import SQLALCHEMY
app=Flask(__name__)
# @app.route("/")
# def home():
#     # return "<h1> HELLO FLASK</h1>"
#     return render_template("./home.html")
# @app.route("/contact")
# def contact():
#     return "<h2> contact details</h2>"  
# @app.route("/contact/Account") 
# def account():
#     return"<h1>Account details"
# @app.route("/login/<name>/<int:age>")
# def login(name,age):
#     return f"thename is{name},and age is{age}"
#     if age>=18:
#      return redirect(url_for("account"))
#     else:
#      return redirect ("/contact")
# @app.route("/variable")
# def variable():
#     name="john"
#     return render_template("home.html",name=name)
@app.route('/f_types/<int:a>')
def f_types(a):
    return f"the types of{a}"
@app.route("/s_types/<string:a>") 
def s_types(a):
    return f"the types of {a}"
@app.route("/p_types/<float:a>")
def p_types(a):
    return f"the types of {a}"
@app.route("/admin/<name>")
def admin(name):
   return f"<h2>welcome admin {name}</h2>"
@app.route("/manager/<name>")
def manager(name):
   return  f"<h2>welcome manager{name}</h1>"
@app.route("/user/<name>")
def user(name):
   return f"<h1> welcome user{name}</h1>"
@app.route("/teamleader/<name>")
def teamleader(name):
   return f"<h1> welcome teamleader{name}</h1>"
@app.route("/input/<roll>/<name>")
def input(roll,name):
   if roll=="manager":
      return redirect(url_for("manager",name=name))
   elif roll=="user":
      return redirect(url_for("user",name=name))
   elif roll=="admin":
      return redirect(url_for("admin",name=name))
   elif roll=="teamleader":
      return redirect(url_for("teamleader",name=name))
   else:
      return"<h2> Enter the valid name"
@app.route("/new")
def new():
 new = {
    "1": {
        # "name": "Arul",
        # "age": 24,
        "tamil": 90,
        "english": 70,
        "maths": 90,
        "science": 95,
        "social": 89,

    }
    # "2": {
    #     "name": "Balu",
    #     "age": 22,
    #     "tamil": 50,
    #     "english": 80,
    #     "maths": 70,
    #     "science": 85,
    #     "social": 79,
    #     "Average":85
       
    # }
}
 return render_template("flow_control.html",new=new)



@app.route("/accounts")
def accounts():
   return render_template("accounts.html")
@app.route("/base")
def base():
   return render_template("base.html")
@app.route("/contacts")
def contacts():
   return render_template("contacts.html")
@app.route("/aboutus")
def aboutus():
   return render_template("aboutus.html")
# @app.route("/")
# @app.route("/login")
# def login():
#    return render_template("registerpage.html")

# @app.route("/registerpage",methods=["POST"])
# def registerpage():
#     name=request.form["username"] #Error
#     password=request.form.get("pass") #No
#     confirm_password=request.form.get("c_psw")
#     email=request.form.get("email")
#     if not name or not password or not confirm_password or not email:
#        return "❌ All Values are Required"
#     if len(name)<=3:
#        return "❌ Your Name must be 3 characters"
#     if len(password)<=3:
#        return "❌ The Password is must be 4 values"
#     if password!=confirm_password:
#        return "❌ The Password is mismatch"
#     if "@" not in email or "." not in email:
#        return "❌ Enter Valid Email"
#     return render_template("forms.html",name=name,password=password,confirm_password=confirm_password,email=email)
  
# @app.route("/end")
# def end():
#    return render_template("end.html")

# @app.route("/") 
@app.route("/index")
def index():
   return render_template("index.html")
@app.route("/registerpage1",methods=["post"])
def registerpage1():
   name=request.form.get("username")
   password=request.form.get("pass")
   #sql connectiion code
   conn=sql.connect("studentstable.db")
   cur=conn.cursor()
   cur.row_factory=sql.Row
   cur.execute("insert into students(name,password) values (?,?)",(name,password))
   cur.execute("select * from students")
   rows=cur.fetchall()
   conn.commit()
   conn.close()
   return render_template("end.html",rows=rows)
   
   # sql code 
   # conn=sql.connect("studentstable.db")
   # cur=conn.cursor()
   # cur.execute("select * from students")
   # rows=cur.fetchall()
   # conn.commit()
   # conn.close()
# @app.route("/")  
@app.route("/layout")
def layout():
   con=sql.connect("studentstable.db")
   con.row_factory=sql.Row
   cur=con.cursor()
   cur.execute("select * from user")
   data=cur.fetchall()
   con.commit()
   return render_template("layout.html",datas=data)

@app.route("/get")
def get():
   return render_template("add_user.html")
@app.route("/add",methods=["POST"])
def add(): 
   if request.method=="POST":
      name=request.form.get("username")
      email=request.form.get("email")
   

      con=sql.connect("studentstable.db")
      con.row_factory=sql.Row
      cur=con.cursor()
      cur.execute("insert into user(username,email) values(?,?)",(name,email))
      con.commit()
      # con.close()
      # return render_template("layout.html")
      return redirect("/layout")
   
@app.route("/getedit/<int:id>",methods=["post","GET"])
def getedit(id):
      
         con=sql.connect("studentstable.db")
         con.row_factory=sql.Row
         cur=con.cursor()
         cur.execute("select * from user where uid=?",(id,))
         data=cur.fetchone()
         con.commit()
         return render_template("edit.html",datas=data)




@app.route("/update/<id>",methods=["post"])
def update(id):
      name=request.form.get("username")
      email=request.form.get("email")

      con=sql.connect("studentstable.db")
      con.row_factory=sql.Row
      cur=con.cursor()
      cur.execute("UPDATE USER set username=?,email=? where uid=?",(name,email,id))
      con.commit()
      return redirect("/layout")

@app.route("/delete/<id>")
def delete(id):
      
      con=sql.connect("studentstable.db")
      con.row_factory=sql.Row
      cur=con.cursor()
      cur.execute("DELETE from user  where uid=?",(id,))
      con.commit()
      return redirect("/layout")

# login and register page task
# @app.route("/")
def a():
    return render_template("userregister.html")





@app.route("/userlogin",methods=["POST"])
def userlogin():
      if request.method=="POST":
          password=request.form.get("pass")
          confirmpassword=request.form.get("c_psw")
          if password==confirmpassword:
              return render_template("userklogin.html") 
          else:
              return "you are not login"
@app.route("/end")
def end():
    return render_template("end.html")

# connecting mysql and flask


@app.route("/")
@app.route("/create")
def create_table():
   conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="chennai"
    )
   cur=conn.cursor()
   cur.execute("create table if not exists politician(id int auto_increment primary key,name varchar(100),mark int)" )
   conn.commit()
   conn.close()   
   return "table created successfully..."




if __name__=="__main__":
    app.run(debug=True)
   #  app.run(host='0.0.0.0',port=9000)

