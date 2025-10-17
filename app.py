from flask import Flask,render_template,request

app=Flask(__name__)

@app.route('/')
def Home():
    return  render_template('index.html')
@app.route('/About')
def About():
    return render_template('About.html')

@app.route('/Course')
def Course():
    return render_template('Course.html')
@app.route('/Contact')
def Contact():
    return render_template('Contact.html')


#post,get methods
@app.route('/register',methods=['GET','POST'])
def Register():
    if request.method=='POST':
        username=request.form['username']
        email=request.form['email']
        number=request.form['number']
        return render_template('sucess.html')
    else:
        return render_template('contact.html')



if __name__=='__main__':
    app.run(debug=True)
