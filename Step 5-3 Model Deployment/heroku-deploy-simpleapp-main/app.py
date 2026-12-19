import pickle

import numpy as np
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
with open('Lr_pickle.pkl', 'rb') as f:
    model = pickle.load(f)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    '''
    For rendering results on HTML GUI
    '''
    features = [float(x) for x in request.form.values()]
    prediction = model.predict([np.array(features)])

    output = int(prediction[0])

    return render_template('index.html', prediction_text='Wine Class is {}'.format(output))


@app.route('/predict_api', methods=['POST'])
def predict_api():
    '''
    For direct API calls (see request.py)
    '''
    data = request.get_json(force=True)
    features = [float(v) for v in data.values()]
    prediction = model.predict([np.array(features)])

    return jsonify({'wine_class': int(prediction[0])})


if __name__ == "__main__":
    app.run(debug=True)
