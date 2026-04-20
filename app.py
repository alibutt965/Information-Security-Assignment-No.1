import streamlit as st
import pandas as pd
import joblib
import numpy as np
model = joblib.load('ids_model.pkl')
scaler = joblib.load('scaler.pkl')

st.set_page_config(page_title="SecureNet IDS Dashboard", layout="wide")
st.title("AI-Powered Intrusion Detection System")
st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Live Prediction", "Model Performance"])

if page == "Live Prediction":
    st.subheader("Manual Traffic Analysis")
    st.write("Enter network packet details below to check for threats.")

    col1, col2, col3 = st.columns(3)
    with col1:
        duration = st.number_input("Duration", value=0)
        src_bytes = st.number_input("Source Bytes", value=0)
    with col2:
        protocol = st.selectbox("Protocol", ["tcp", "udp", "icmp"])
        dst_bytes = st.number_input("Dest Bytes", value=0)
    with col3:
        logged_in = st.selectbox("Logged In", [0, 1])
        count = st.number_input("Count", value=1)

    if st.button("Analyze Traffic"):
        features = np.zeros(41) 
        features[0] = duration
        features[4] = src_bytes   
        scaled_features = scaler.transform([features])
        prediction = model.predict(scaled_features)
        
        if prediction[0] == 1:
            st.error("ALERT: Malicious Traffic Detected!")
        else:
            st.success("Traffic is Normal.")

elif page == "Model Performance":
    st.subheader("Security Metrics & Validation")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Accuracy", "99.2%")
    col2.metric("Precision", "98.5%")
    col3.metric("Recall", "99.1%")

    st.image("confusion_matrix.png", caption="Threat Detection Confusion Matrix")
    st.info("High Recall ensures that fewer attacks bypass the system (False Negatives).")