import streamlit as st
import pandas as pd

st.title("Unit Converter")
unit = st.selectbox("select the medium", ['Length', 'Weight', 'Temperature'])


if unit == "Length":
        option = st.radio("select the unit", ['mm','cm', 'ft',])
        col1, col2 = st.columns(2)
        with col1:
            user_input = st.number_input("Enter the measurement:")
            if option == 'mm':
              with col2: 
                result = user_input / 1000
                st.write(f"{result:.2f} meter")
            elif option == 'cm':
              with col2: 
                  result = user_input / 100
                  st.write(f"{result:.2f} meter")
            elif option == 'ft':
              with col2: 
                  result = user_input / 3.28084
                  st.write(f"{result:.2f} meter")
elif unit == "Weight":
            option = st.radio("select the unit", ['MiliGram','gram', 'kg',])
            col1, col2 = st.columns(2)
            with col1:
                user_input = st.number_input("Enter the weight:")
            with col2:
             if option == 'MiliGram':
              result = user_input / 453592
              st.write(f"{result:.2f} Pounds")
             elif option == 'gram':
              result = user_input / 453.6
              st.write(f"{result:.2f} Pounds")
             elif option == 'kg':
              result = user_input * 2.20462
              st.write(f"{result:.2f} Pounds")
elif unit == "Temperature":
            option = st.radio("select the unit", ['celsius','fahrenheit', ])
            col1, col2 = st.columns(2)  
            with col1:
              user_input = st.number_input("enter temperature :")        
            with col2:
              if option == 'celsius':
                result = user_input + 273.15
                st.write(f"{result:.2f} Kelvin")
              elif option == 'fahrenheit':
                result = (user_input-32)*(5/9) + 273.15
                st.write(f"{result:.2f} Kelvin")
