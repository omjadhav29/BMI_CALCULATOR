import subprocess
subprocess.run(["pip", "install", "openpyxl"], capture_output=True)

from flask import Flask, render_template, request
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

app = Flask(__name__)

df = pd.read_excel("bmi.xlsx")
X = df[['Age', 'Height', 'Weight']]
y = df['Bmi']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", "#3498db"
    elif bmi < 25:
        return "Normal Weight", "#2ecc71"
    elif bmi < 30:
        return "Overweight", "#f39c12"
    else:
        return "Obese - Attention Needed", "#e74c3c"

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        age = float(request.form['age'])
        height = float(request.form['height'])
        weight = float(request.form['weight'])
        predicted_bmi = model.predict([[age, height, weight]])[0]
        category, color = get_bmi_category(predicted_bmi)
        result = {
            'bmi': round(predicted_bmi, 2),
            'category': category,
            'color': color,
            'age': age,
            'height': height,
            'weight': weight
        }
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)