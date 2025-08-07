from flask import Flask,render_template,redirect,url_for,request
from flask_mail import Mail, Message

app=Flask(__name__)

app.config['MAIL_SERVER']='smtp.gmail.com'
app.config['MAIL_PORT']=587
app.config['MAIL_USERNAME']='autojothis@gmail.com'
app.config['MAIL_PASSWORD']='pxybefbdzfmrmncb'
app.config['MAIL_USE_TLS']= True
app.config['MAIL_DEFAULT_SENDER'] = 'autojothis@gmail.com'



mail=Mail(app)

@app.route("/")
@app.route("/send",methods=["GET","POST"])
def sendmail():
    if request.method=="POST":
        get_mail_id=request.form.get("senderemail")
        get_info=request.form.get("receipentemail")
        car=request.form.get("message")

        msg=Message('subject',sender=get_mail_id,recipients=[get_info])
        msg.body= car
        mail.send(msg)
        return "email send sucessfully"    
    return render_template("emaildetail.html")

if __name__=="__main__":
    app.run(debug=True)