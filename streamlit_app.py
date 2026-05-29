import streamlit as st
import json
import os

st.set_page_config(
    page_title="BTC AI Bot",
    layout="wide"
)

st.title("🤖 BTC AI BOT")

if not os.path.exists("bot_state.json"):
    st.warning("Waiting for bot...")
    st.stop()

with open("bot_state.json", "r") as f:
    data = json.load(f)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Bias", data["bias"])

with col2:
    st.metric("HTF", data["htf_bias"])

with col3:
    st.metric("Score", data["score"])

st.divider()

st.subheader("Market")

st.write("Health:", data["market"])
st.write("Session:", data["session"])

st.divider()

st.subheader("Structure")

st.write("Sweep:", data["sweep"])
st.write("BOS:", data["bos"])
st.write("Retest:", data["retest"])

st.divider()

st.subheader("Execution")

st.write("Participation:", data["participation"])
st.write("Execution:", data["execution"])

st.divider()

st.subheader("Score Breakdown")

for r in data["reasons"]:
    st.write("✅", r)
