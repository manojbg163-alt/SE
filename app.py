from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = None
    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])
            op = request.form['op']
            if op == 'add':
                result = num1 + num2
            elif op == 'sub':
                result = num1 - num2
            elif op == 'mul':
                result = num1 * num2
            elif op == 'div':
                if num2 != 0:
                    result = num1 / num2
                else:
                    result = 'Error: Division by zero'
        except ValueError:
            result = 'Error: Invalid input'
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)