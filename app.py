# app.py - main interface

import streamlit as st
from analyzer import analyze_article
from utils import extract_fron_url

st.ttitle("AI Fake News Detector");
st.subheader("Paste an article or enter a URL ")

input_type = st.radio(
    "Input Type", 
    ["Paste Text", "Enter URL "]
)

if input_type == "Paste Text":
    article_text = st.text_area(
        "Paste article text here",height=200
    )
else:
    url = st.text_input("Enter article URL ")
    article_text = extract_fron_url(url) if url else ""
    
if st.button("Analyze Article") and article_text:
        with st.spinner("Analyzing..."):
            result = analyze_article(article_text)
    
    #show trust score 
    score = result['trust_score']
    st.metric("Trust Score", f"{score}/100")
    
    #Colour-coded verdict
    if score >= 70:
        st.success("✅ Likely credible")
    elif score >= 40:
        st.warning("⚠️ Needs verification")
    else:
        st.error("❌Likely misinleading") 

    st.subheader("Why?")
    st.write(result['explanation'])
    
    st.subheader("Red Flags found")
    for flag in result['red_flags']:
        st.write(f"- {flag}")
