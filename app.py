from flask import Flask, render_template, request

app = Flask(__name__)

# -------------------------
# SIMPLE AI MODEL (NO LIBRARY)
# -------------------------

# Training-like data (acts as knowledge base)
training_data = [
    ([95, 90, 92, 94], "A+"),
    ([85, 80, 78, 82], "A"),
    ([70, 65, 60, 68], "B"),
    ([55, 50, 52, 58], "C"),
    ([40, 45, 38, 42], "Fail")
]

# Simple prediction function (AI-like)
def predict_grade(marks):
    best_match = None
    smallest_diff = float('inf')

    for data, grade in training_data:
        diff = sum(abs(marks[i] - data[i]) for i in range(4))
        
        if diff < smallest_diff:
            smallest_diff = diff
            best_match = grade

    return best_match

# -------------------------
# ROUTES
# -------------------------

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/analyze', methods=['POST'])
def analyze():

    name = request.form['name']
    maths = int(request.form['maths'])
    science = int(request.form['science'])
    english = int(request.form['english'])
    computer = int(request.form['computer'])

    total = maths + science + english + computer
    average = total / 4

    # AI Prediction
    grade = predict_grade([maths, science, english, computer])

    return render_template(
        "result.html",
        name=name,
        maths=maths,
        science=science,
        english=english,
        computer=computer,
        total=total,
        average=average,
        grade=grade
    )

# -------------------------

if __name__ == "__main__":
    app.run(debug=True)