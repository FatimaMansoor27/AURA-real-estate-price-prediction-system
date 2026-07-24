import pickle
import numpy as np
from flask import Flask, render_template, request

app = Flask(__name__)

# Trained Model Load
try:
    with open('house_model.pkl', 'rb') as f:
        model = pickle.load(f)
except FileNotFoundError:
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            # Form Inputs
            income = float(request.form['income'])
            house_age = float(request.form['house_age'])
            rooms = float(request.form['rooms'])
            bedrooms = float(request.form['bedrooms'])
            population = float(request.form['population'])

            # Features Array
            features = np.array([[income, house_age, rooms, bedrooms, population]])
            
            # Prediction
            prediction = model.predict(features)[0]
            
            # Format output
            final_price = abs(prediction) # Absolute value to ensure realistic display
            formatted_price = f"${round(final_price, 2):,}"

            return render_template('index.html', prediction_text=formatted_price)
        
        except Exception as e:
            return render_template('index.html', prediction_text="Error in calculation!")

if __name__ == '__main__':
    app.run(debug=True)