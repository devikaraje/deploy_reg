#!/usr/bin/env python
# coding: utf-8

# In[ ]:




import streamlit as st
import joblib

model = joblib.load('diabetes_model.pkl')

st.title("Diabetes Prediction App")