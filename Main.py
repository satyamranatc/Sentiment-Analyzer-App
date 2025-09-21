import streamlit as st
import pandas as pd

import nltk
nltk.download('punkt') 
from textblob import TextBlob
from textblob.sentiments import NaiveBayesAnalyzer

st.write("# Welcome to Sentiment Analyzer App")
st.write("##### Upload a Csv/Excel file and get the Ai analysis results")

file = st.file_uploader("Upload a csv/excel file", type=["csv", "xlsx"])

if file is not None:
    st.success("File uploaded successfully")
    type = file.type
    if type == "text/csv":
        df = pd.read_csv(file)
        st.write(df.head())
    elif type == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet":
        df = pd.read_excel(file)
        st.write(df.head())
    else:
        st.error("Please upload a csv/excel file")

    columnNameForAnylysis = st.selectbox("Select the column for anylysis",df.columns )
    
    data = df[columnNameForAnylysis].head()
    st.write(data)

    pos_Count = 0
    neg_Count = 0

    for i in data:
        blob = TextBlob(str(i), analyzer=NaiveBayesAnalyzer())
        if blob.sentiment.p_pos > blob.sentiment.p_neg:
            pos_Count += 1
        else:
            neg_Count += 1

    st.bar_chart({"Positive": pos_Count, "Negative": neg_Count})


else:
    st.error("Please upload a file")


