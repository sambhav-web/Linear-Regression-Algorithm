import numpy as np
import streamlit as st
from tensorflow.keras.models import load_model
model=load_model('linear_regression_model.keras')
st.title("Linear Regression Model")
datapoint=st.number_input("Enter the datapoint:")
def predict(datapoint):
  input=np.array([[datapoint]])
  pred=model.predict(input,verbose=0)
  pred=np.round(pred[0][0])
  return int(pred)
if st.button("Predict"):
  result=predict(datapoint)
  container=st.container()
  container.success(f"The predicted value is {result}")