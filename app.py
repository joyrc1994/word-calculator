from flask import Flask, request, render_template_string
# Import your newly named function from Another_word.py
from Another_word import calculate_word_values 

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Word Calculator</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; }
        input, button { padding: 10px; font-size: 16px; margin: 5px; }
        .result-box { 
            margin-top: 30px; 
            padding: 20px; 
            background-color: #f9f9f9; 
            display: inline-block; 
            border-radius: 10px;
            border: 1px solid #ddd;
        }
    </style>
</head>
<body>
    <h2>Word Numerology Calculator</h2>
    <form method="POST">
        <input type="text" name="user_word" placeholder="Enter a word" required>
        <button type="submit">Calculate</button>
    </form>
    
    {% if total is not none %}
        <div class="result-box">
            <h3>Word: <i>{{ original_word }}</i></h3>
            <h3 style="color: blue;">Total value: {{ total }}</h3>
            <h3 style="color: green;">Single digit value: {{ single }}</h3>
        </div>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    total_val = None
    single_val = None
    word = None
    
    if request.method == "POST":
        word = request.form.get("user_word")
        
        # Pass the word into your function. 
        # It returns two variables, so we catch both of them!
        total_val, single_val = calculate_word_values(word)
        
    return render_template_string(HTML_PAGE, total=total_val, single=single_val, original_word=word)

if __name__ == "__main__":
    app.run()