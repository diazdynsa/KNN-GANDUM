from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model yang sudah dilatih
with open('knn_seeds_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Mapping kelas varietas gandum
variety_dict = {1: 'Kama', 2: 'Rosa', 3: 'Canadian'}

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    if request.method == 'POST':
        # Ambil data dari form HTML
        area = float(request.form['area'])
        perimeter = float(request.form['perimeter'])
        compactness = float(request.form['compactness'])
        length = float(request.form['length'])
        width = float(request.form['width'])
        asymmetry = float(request.form['asymmetry'])
        groove = float(request.form['groove'])
        
        # Susun data untuk diprediksi
        input_data = np.array([[area, perimeter, compactness, length, width, asymmetry, groove]])
        
        # Lakukan prediksi
        pred_class = model.predict(input_data)[0]
        prediction = variety_dict[pred_class]
        
    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)