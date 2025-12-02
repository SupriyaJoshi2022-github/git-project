from flask import Flask, request, render_template_string

app = Flask(__name__)

# Simple HTML form template
form_html = """
<!doctype html>
<title>Salary Calculator</title>
<h2>Employee Salary Calculator</h2>
<form method="POST">
  Basic Salary: <input type="number" name="basic_salary" step="0.01" required><br><br>
  Bonus: <input type="number" name="bonus" step="0.01" required><br><br>
  Deductions: <input type="number" name="deductions" step="0.01" required><br><br>
  <input type="submit" value="Calculate Salary">
</form>
{% if salary is not none %}
  <h3>Total Salary: {{ salary }}</h3>
{% endif %}
"""

@app.route('/', methods=['GET', 'POST'])
def calculate_salary():
    salary = None
    if request.method == 'POST':
        try:
            basic_salary = float(request.form['basic_salary'])
            bonus = float(request.form['bonus'])
            deductions = float(request.form['deductions'])
            salary = basic_salary + bonus - deductions
        except ValueError:
            salary = "Invalid input. Please enter valid numbers."
    return render_template_string(form_html, salary=salary)

if __name__ == '__main__':
    app.run(debug=True)
