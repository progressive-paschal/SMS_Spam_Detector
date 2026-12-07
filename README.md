# SMS Spam Detection System
Machine Learning | Natural Language Processing (NLP) | Python | Streamlit

A Machine Learning-powered web application that detects whether an SMS message is Spam or Ham (Legitimate) using Natural Language Processing (NLP) and a trained classification model.
Project Overview

SMS spam messages are unwanted messages that may contain fraudulent offers, misleading information, suspicious links, or unsolicited advertisements.

This project uses Machine Learning to analyse SMS messages and classify them as either spam or legitimate messages.

The application provides a simple and interactive interface where users can enter an SMS message and receive an instant prediction.
Project Objectives

    Develop a Machine Learning model for SMS spam detection.
    
    Apply Natural Language Processing techniques to text data.
    
    Convert text messages into numerical features using TF-IDF.
    
    Train and save a classification model.
    
    Build an interactive web application using Streamlit.
    
    Display prediction results and confidence scores.

# Technologies and Libraries

The project uses the following technologies:

Technology	    Purpose

Python	        Programming language

Pandas        	Data manipulation

NumPy	        Numerical operations

Scikit-learn    Machine Learning

TF-IDF          Text feature extraction

Streamlit	    Web application development

Pickle        	Saving trained model and vectorizer


# Project Structure

    .SMS-Spam-Detector 
    
    .spam_detector.ipynb
    
    .sms_spam.py
    
    .sms_spam_model.pkl
    
    .TfidfVectorizer.pkl
    
    .requirements.txt
    
    .README.md
    
    .gitignore
    
    .devcontainer

# How the System Works

The SMS Spam Detection System follows these steps:

    Message Input: The user enters an SMS message.
    
    Text Cleaning: The application converts the message to lowercase, removes punctuation and normalizes white space.
   
    Feature Extraction: The TF-IDF vectorizer converts the cleaned text into numerical features.
   
    Model Prediction: The trained Machine Learning model analyses the numerical representation.
    
    Classification: The message is classified as Spam or Ham.
    
    Probability Display: The application displays prediction confidence and spam probability.


# Application Features

    Interactive SMS message input.
   
    Automatic text preprocessing.
    
    Spam and legitimate message classification.
    
    Prediction confidence score.
    
    Spam probability percentage.
   
    Visual probability indicator.
    
    User-friendly Streamlit interface.


# Installation and Setup

Follow these steps to run the project on your computer.
Step 1: Clone the Repository

Open your terminal or VS Code terminal and run:

git clone https://github.com/progressive-paschal/SMS_Spam_Detector.git

Step 2: Enter the Project Folder

cd SMS-Spam-Detector

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Run the Application

streamlit run sms_spam.py

The application will open in your web browser.
How to Use the Application

    Open the SMS Spam Detection application.
   
    Enter or paste an SMS message into the text box.
    
    Click the Check Message button.
    
    View the prediction result.
    
    Check the prediction confidence and spam probability.

# Model Files

The project includes two saved files:

    spam_model.pkl: Contains the trained Machine Learning model.
    tfidf_vectorizer.pkl: Contains the fitted TF-IDF vectorizer used to transform text messages.

Both files are required to run the Streamlit application.
Learning Outcomes

Through this project, I gained practical experience in:

    Python programming.
    
    Data preprocessing.
    
    Natural Language Processing.
    
    TF-IDF feature extraction.
    
    Machine Learning model training.
    
    Model prediction and evaluation.
    
    Streamlit application development.
    
    Git and GitHub version control.

# Future Improvements

Potential improvements include:

    Testing additional classification algorithms.
    
    Improving model performance using more representative datasets.
    
    Adding a message history feature.
    
    Deploying the application online.
    
    Improving the user interface.
    
    Adding more model evaluation metrics.


# Author

Ogbu Paschal

AI and Machine Learning Trainee

GitHub: https://github.com/progressive-paschal

Project Repository: https://github.com/progressive-paschal/SMS_Spam_Detector

# Project Information

This project was developed as part of my practical learning journey in Artificial Intelligence and Machine Learning.

Project: SMS Spam Detection System

Category: Machine Learning / Natural Language Processing

Development Tools: Python, Scikit-learn and Streamlit
