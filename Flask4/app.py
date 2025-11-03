from flask import Flask, request, render_template
app = Flask(__name__)

def load_question():
    question = {}
    with open('q&a.txt', 'r') as file:
        lines = file.readlines()
        for line in lines:
            if '|||' in line:
                ques, ans = line.strip().split('|||')
                question[ques.strip()] = ans.strip()
    return question
p_ques = load_question()
@app.route('/')
def chatbot_app():
    return render_template('chatbot.html')
@app.route('/ask', methods=['POST'])
def answer_que():
    user_question = request.form.get('user_question')
    if user_question in p_ques:
        answer = p_ques[user_question]
    else:
        answer = "Sorry!!, I don't knoww the answer for that question."
    return render_template('chatbot.html', user_question = user_question, answer = answer)
if __name__ == '__main__':
    app.run(debug=True)