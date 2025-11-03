from flask import Flask, request, render_template
app = Flask(__name__)
@app.route('/')
def first():
    return render_template("login.html",info="")
data_base = {"cmrit":'678'}
@app.route('/loginform', methods=['POST', 'GET'])
def login():
    userName = request.form['username']
    pwd = request.form['password']
    if userName not in data_base:
        return render_template('login.html',info="Invalid User")
    elif data_base[userName] != pwd:
        return render_template('login.html',info="Invalid Password")
    else:
        return render_template('home.html', userName=userName)
if __name__ == '__main__':
    app.run(debug=True)