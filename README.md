# SMS Spam Detector

A web application that classifies text messages as **spam** or **not spam**. Built with Python and Streamlit, it uses a machine learning pipeline that combines TF-IDF text vectorization with Logistic Regression.

## Features

- Enter or paste a text message for classification
- View the predicted category
- See the model’s confidence score

## How It Works

The app cleans the message text and passes it to a trained scikit-learn pipeline. The pipeline converts the text into TF-IDF features and uses a Logistic Regression classifier to predict whether the message is spam.

## Project Files

```text
.
├── sms_spam.py             # Streamlit application
├── sms_spam_model.pkl      # Trained TF-IDF and Logistic Regression pipeline
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
The app uses sms_spam_model.pkl, which contains both the TF-IDF vectorizer and the classifier. A separate vectorizer file is not required by the app.
Run Locally
1. Clone the repository:
   git clone https://github.com/progressive-paschal/SMS_Spam_Detector.git
   cd SMS_Spam_Detector
2. Install the dependencies:
   pip install -r requirements.txt
3. Start the app:
   streamlit run sms_spam.py
Deploy on Streamlit Community Cloud
1. Connect the SMS Spam Detector repository to Streamlit Community Cloud.
2. Set sms_spam.py as the main file.
3. Deploy the app.
Make sure requirements.txt and sms_spam_model.pkl are included in the repository.
Author
Ogbu Paschal
GitHub: @progressive-paschal
Repository
SMS_Spam_Detector
Dependencies
Streamlit, scikit-learn, joblib, pandas, and NumPy.
Limitations
Predictions depend on the model and the data used to train it. The confidence score is the model’s estimated probability for its prediction and is not a guarantee that a message is spam or safe.
