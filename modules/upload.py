# upload.py
import os
import pandas as pd
import streamlit as st

UPLOAD_FOLDER = "uploads"


def save_uploaded_file(uploaded_file):
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path


def load_csv(file_path):
    return pd.read_csv(file_path)


def show_dataset_info(df):
    st.subheader("Dataset Information")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])
    st.write("Missing Values:", df.isnull().sum().sum())


def preview_dataset(df):
    st.subheader("Dataset Preview")
    st.dataframe(df.head())