from flask import Flask, render_template, request
import joblib
from collections import deque

# Load model
model = joblib.load('spam_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

app = Flask(__name__)

# Keep last 5 messages checked
history = deque(maxlen=5)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ""
    if request.method == 'POST':
        message = request.form['message']
        message_vec = vectorizer.transform([message])
        prediction = model.predict(message_vec)
        probability = model.predict_proba(message_vec)[0][prediction[0]] * 100

        if prediction[0] == 1:
            result = f"🚨 Spam ({probability:.2f}% confidence)"
        else:
            result = f"✅ Not Spam ({probability:.2f}% confidence)"

        # Add to history
        history.appendleft({'message': message, 'result': result})

    return render_template('index.html', result=result, history=list(history))

if __name__ == '__main__':
    app.run(debug=True)