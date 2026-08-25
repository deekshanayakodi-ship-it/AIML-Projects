# Disease Prediction Web App

A web-based disease prediction system developed using Python, Flask, and NumPy.

## Features

- Select symptoms through a web interface
- Accept additional symptoms through text input
- Automatic symptom matching using fuzzy matching
- Disease prediction based on symptom matching
- Confidence score for the prediction
- Disease descriptions
- Suggested medicines
- Multi-language disease descriptions

## Technologies Used

- Python
- Flask
- NumPy
- HTML
- CSS

## Project Structure

disease_prediction_web/
+-- app.py
+-- model.py
+-- data.py
+-- descriptions.py
+-- requirements.txt
+-- README.md
+-- static/
¦   +-- style.css
+-- templates/
    +-- index.html

## Installation

Install the required dependencies:

    pip install -r requirements.txt

## Run the Application

Start the Flask application:

    python app.py

Then open the local URL displayed in the terminal in your web browser.

## How It Works

1. The user selects or enters symptoms.
2. The application normalizes the entered symptoms.
3. Fuzzy matching is used to handle slightly different symptom names.
4. Symptoms are compared with the available disease dataset.
5. The disease with the highest symptom match is selected.
6. The application displays the predicted disease, confidence score, description, and suggested medicine.

## Disclaimer

This project is developed for educational purposes and should not be used as a substitute for professional medical diagnosis or treatment.

## Future Enhancements

- Improve prediction accuracy using machine learning models
- Expand the disease and symptom dataset
- Add user authentication
- Deploy the application online
- Improve multilingual support
- Add a larger and clinically validated medical dataset
