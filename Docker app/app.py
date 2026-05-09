from flask import Flask, render_template_string, request

app = Flask(__name__)

# This is the HTML stored as a string within the Python file
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Multiplication Table</title>
    <style>
        body { font-family: sans-serif; margin: 40px; line-height: 1.6; }
        .result-box { margin-top: 20px; padding: 15px; border-left: 5px solid #007bff; background: #f8f9fa; }
    </style>
</head>
<body>
    <h2>Multiplication Table Generator</h2>
    <form method="POST">
        <label>Enter Number: </label>
        <input type="number" name="number" required>
        <button type="submit">Generate</button>
    </form>

    {% if number %}
        <div class="result-box">
            <h3>Table for {{ number }}:</h3>
            {% for i in range(1, 11) %}
                <p>{{ number }} × {{ i }} = {{ number * i }}</p>
            {% endfor %}
        </div>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    number = None
    if request.method == 'POST':
        number = int(request.form.get('number', 0))
    
    # We use render_template_string to use the string defined above
    return render_template_string(HTML_TEMPLATE, number=number)

if __name__ == '__main__':
    app.run(host="0.0.0.0",debug=True)