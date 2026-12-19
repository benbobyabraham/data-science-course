# Model Deployment

Learn how to take a trained machine learning model out of a notebook and serve it as a simple web application with [Flask](https://flask.palletsprojects.com/).

## [Deploying an ML Model with Flask](heroku-deploy-simpleapp-main)

- [Deployment walkthrough notebook](heroku-deploy-simpleapp-main/Deployment_of_ML_Model_using_Flask_Framework.ipynb)
  - Train a model and save it as a pickle file
  - Build a Flask app that loads the model and returns predictions
  - Create an HTML form to send input to the model
  - Run the app locally
  - Deploy the app to a cloud platform

## Project Files

| File | Purpose |
| --- | --- |
| `app.py` | Flask application that serves the prediction form and results |
| `Lr_pickle.pkl` | Trained wine classification model |
| `templates/index.html` | Web page with the input form |
| `request.py` | Example script that sends a request to the running app |
| `requirements.txt` | Python dependencies |
| `Procfile` | Start command used by platforms such as Heroku |

## Run It Locally

```bash
cd heroku-deploy-simpleapp-main
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000 in your browser.

> **Note:** Heroku no longer has a free tier. The same app can be deployed to any platform that runs Python web apps (for example Render, Railway, Fly.io or Google Cloud Run). The `Procfile` and `requirements.txt` work with most of them.
