# 1. import libraries
import re
import string

import joblib
import streamlit as st


# 2. set the page title and sms icon
st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩"
)


# 3. Load the trained classifier and the TF-IDF vectorizer
MODEL_FILE = "sms_spam_model.pkl"
VECTORIZER_FILE = "TfidfVectorizer.pkl"

@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_FILE)
    vectorizer = joblib.load(VECTORIZER_FILE)
    return model, vectorizer

# 5. clean the message using the notebooks preprocessing steps
def clean_text(text):
    text = text.lower()
    text = re.sub(
        r"[{}]".format(re.escape(string.punctuation)),
        "  ",
        text
    )
    text = re.sub("\s+", " ", text)
    return text.strip()

# 6. Display the app title and instructions
st.title("📩 SMS Spam Detector")
st.write("Paste a text message below to check whether it is spam.")

# 7. Provide a text box for the users message
message = st.text_area(
    "Text message",
    placeholder="Type or paste a message here..."
)


# 8. Classify the message when the button is clicked
if st.button("Check message"):
    if not message.strip():
        st.warning("Please enter a message first.")
    else:
        model, vectorizer = load_artifacts()
        cleaned_message = clean_text(message)
        message_vector = vectorizer.transform([cleaned_message])
        
        
        prediction = model.predict([message_vector])[0]
        probabilities = model.predict_proba([message_vector])[0]
        confidence = probabilities[list(model.classes_).index(prediction)] * 100
        
        # 9. Display the prediction and confidence score
        if prediction == 1:
            st.error("Spam")
        else:
            st.success("Not spam")
        st.metric("Confidence", f"{confidence:.2f}%")