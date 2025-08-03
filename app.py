from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Example list of exercises
exercises = [
    "10 push-ups",
    "20 jumping jacks",
    "15 squats",
    "30-second plank",
    "10 burpees",
    "20 mountain climbers"
]

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        result = random.choice(exercises)
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
