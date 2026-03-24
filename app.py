import streamlit as st
import pickle
import numpy as np
import sys
import xgboost



# import the model
pipe = pickle.load(open('pipe.pkl','rb'))
df = pickle.load(open('df.pkl','rb'))

st.title("Laptop Predictor")

# brand
company = st.selectbox('Brand',df['Company'].unique())

# type of laptop
type = st.selectbox('Type',df['TypeName'].unique())

# Ram
ram = st.selectbox('RAM(in GB)',[2,4,6,8,12,16,24,32,64])

# weight
weight = st.number_input('Weight of the Laptop')

# Touchscreen
touchscreen = st.selectbox('Touchscreen',['No','Yes'])

# IPS
ips = st.selectbox('IPS',['No','Yes'])

# screen size
screen_size = st.slider('Scrensize in inches', 10.0, 18.0, 13.0)

# resolution
resolution = st.selectbox('Screen Resolution',['1920x1080','1366x768','1600x900','3840x2160','3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])

#cpu
cpu = st.selectbox('CPU',df['Cpu brand'].unique())

hdd = st.selectbox('HDD(in GB)',[0,128,256,512,1024,2048])

ssd = st.selectbox('SSD(in GB)',[0,8,128,256,512,1024])

gpu = st.selectbox('GPU',df['Gpu brand'].unique())

os = st.selectbox('OS',df['os'].unique())


import pandas as pd

if st.button('Predict Price'):
    # Convert binary flags
    touchscreen_flag = 1 if touchscreen == 'Yes' else 0
    ips_flag = 1 if ips == 'Yes' else 0

    # Calculate PPI
    try:
        X_res = int(resolution.split('x')[0])
        Y_res = int(resolution.split('x')[1])
        ppi = ((X_res ** 2) + (Y_res ** 2)) ** 0.5 / screen_size
    except Exception as e:
        st.error(f"Resolution format error: {e}")
        st.stop()

    # Create a DataFrame with exactly the correct feature names
    input_data = {
        'Company': [str(company)],
        'TypeName': [str(type)],
        'Ram': [int(ram)],
        'Weight': [float(weight)],
        'Touchscreen': [int(touchscreen_flag)],
        'Ips': [int(ips_flag)],
        'ppi': [float(ppi)],
        'Cpu brand': [str(cpu)],
        'HDD': [int(hdd)],
        'SSD': [int(ssd)],
        'Gpu brand': [str(gpu)],
        'os': [str(os)]
    }

    # Ensure it is a clean DataFrame
    query_df = pd.DataFrame(input_data).astype({
        'Company': 'string',
        'TypeName': 'string',
        'Ram': 'int',
        'Weight': 'float',
        'Touchscreen': 'int',
        'Ips': 'int',
        'ppi': 'float',
        'Cpu brand': 'string',
        'HDD': 'int',
        'SSD': 'int',
        'Gpu brand': 'string',
        'os': 'string'
    })

    # Optional debug
    # st.write("Input types:", query_df.dtypes)
    # st.write("Input preview:", query_df)

    # Predict
    try:
        prediction_log_price = pipe.predict(query_df)[0]
        predicted_price = int(np.exp(prediction_log_price))
        st.success(f"The predicted price of this configuration is ₹ {predicted_price}")
    except Exception as e:
        st.error(f"Prediction failed: {e}")


# if st.button('Predict Price'):
#     # query
#     ppi = None
#     if touchscreen == 'Yes':
#         touchscreen = 1
#     else:
#         touchscreen = 0

#     if ips == 'Yes':
#         ips = 1
#     else:
#         ips = 0

#     X_res = int(resolution.split('x')[0])
#     Y_res = int(resolution.split('x')[1])
#     ppi = ((X_res**2) + (Y_res**2))**0.5/screen_size

#     query_dict = {
#         'Company': [company],
#         'TypeName': [type],
#         'Ram': [ram],
#         'Weight': [weight],
#         'Touchscreen': [touchscreen],
#         'Ips': [ips],
#         'PPI': [ppi],
#         'Cpu brand': [cpu],
#         'HDD': [hdd],
#         'SSD': [ssd],
#         'Gpu brand': [gpu],
#         'os': [os]
#     }

#     import pandas as pd
#     query_df = pd.DataFrame(query_dict)

#     # Predict using the pipeline
#     predicted_price = int(np.exp(pipe.predict(query_df)[0]))
#     st.title(f"The predicted price of this configuration is ₹ {predicted_price}")


# if st.button('Predict Price'):
#     # query
#     ppi = None
#     if touchscreen == 'Yes':
#         touchscreen = 1
#     else:
#         touchscreen = 0

#     if ips == 'Yes':
#         ips = 1
#     else:
#         ips = 0

#     X_res = int(resolution.split('x')[0])
#     Y_res = int(resolution.split('x')[1])
#     ppi = ((X_res**2) + (Y_res**2))**0.5/screen_size
#     query = np.array([company,type,ram,weight,touchscreen,ips,ppi,cpu,hdd,ssd,gpu,os])

#     query = query.reshape(1,12)
#     st.title("The predicted price of this configuration is " + str(int(np.exp(pipe.predict(query)[0]))))

#     import pandas as pd

# # Define the input as a dictionary with correct feature names
#     query_dict = {
#         'Company': [company],
#         'TypeName': [type],
#         'Ram': [ram],
#         'Weight': [weight],
#         'Touchscreen': [touchscreen],
#         'Ips': [ips],
#         'PPI': [ppi],
#         'Cpu': [cpu],
#         'HDD': [hdd],
#         'SSD': [ssd],
#         'Gpu': [gpu],
#         'OpSys': [os]
#     }

#     # Create DataFrame
#     query = pd.DataFrame(query_dict)

#     st.title("The predicted price of this configuration is " + str(int(np.exp(pipe.predict(query)[0]))))
