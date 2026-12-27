import streamlit as st
import requests
import json
import os

st.set_page_config(page_title="ExtraaLearn Lead Conversion Predictor", layout="centered")
st.title("🎓 ExtraaLearn Lead Conversion Predictor")

# Fallback to localhost if environment variable is not defined
API_URL = os.environ.get("BACKEND_URL", "http://localhost:5000/predict")

with st.form("lead_form"):
    st.header("Lead Characteristics")
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=18, max_value=80, value=35, step=1)
        current_occupation = st.selectbox("Current Occupation", ["Professional", "Unemployed", "Student"])
        first_interaction = st.selectbox("First Interaction", ["Website", "Mobile App"])
        profile_completed = st.selectbox("Profile Completed (Percent Category)", ["High", "Medium", "Low"])
    with col2:
        website_visits = st.number_input("Website Visits", min_value=0, max_value=100, value=3, step=1)
        time_spent_on_website = st.number_input("Time Spent on Website (seconds)", min_value=0, max_value=10000, value=500, step=10)
        page_views_per_visit = st.number_input("Page Views per Visit", min_value=0.0, max_value=50.0, value=3.0, step=0.1)
        last_activity = st.selectbox("Last Activity", ["Email Activity", "Phone Activity", "Website Activity"])

    st.subheader("Marketing Channels & Outreach")
    col3, col4 = st.columns(2)
    with col3:
        print_media_type1 = st.selectbox("Saw Newspaper Ad", ["No", "Yes"])
        print_media_type2 = st.selectbox("Saw Magazine Ad", ["No", "Yes"])
        digital_media = st.selectbox("Saw Digital Ad", ["No", "Yes"])
    with col4:
        educational_channels = st.selectbox("Heard via Educational Forums/Channels", ["No", "Yes"])
        referral = st.selectbox("Heard via Referral", ["No", "Yes"])

    submit_btn = st.form_submit_button("Predict Conversion Status")

if submit_btn:
    payload = {
        "age": int(age),
        "current_occupation": current_occupation,
        "first_interaction": first_interaction,
        "profile_completed": profile_completed,
        "website_visits": int(website_visits),
        "time_spent_on_website": int(time_spent_on_website),
        "page_views_per_visit": float(page_views_per_visit),
        "last_activity": last_activity,
        "print_media_type1": print_media_type1,
        "print_media_type2": print_media_type2,
        "digital_media": digital_media,
        "educational_channels": educational_channels,
        "referral": referral
    }
    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            result = response.json()["results"][0]
            st.success(f"**Prediction: {result['status_label']}** (Probability: {result['probability']*100:.2f}%)")
        else:
            st.error(f"Backend API error: {response.text}")
    except Exception as e:
        st.error(f"Could not connect to the backend ({API_URL}): {e}")
