from flask import Flask,render_template,request

app=Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/report_content')
def report_content():
    username=request.args.get('username')
    return render_template('report_content.html',username=username)

if(__name__=='__main__'):
    app.run(debug=True)

#user must contain lowercase char
#user must contain number in last
#user must contain the uppercase char 