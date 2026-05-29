import streamlit as st

st.set_page_config(
    page_title="BTC AI Bot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 BTC AI BOT")

st.subheader("Market Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Bias", "SELL")

with col2:
    st.metric("Market Health", "CHOPPY")

with col3:
    st.metric("Score", "12/20")

st.divider()

st.subheader("Structure Analysis")

st.write(f"Liquidity Sweep: None")
st.write(f"BOS: None")
st.write(f"Retest: False")

st.divider()

st.subheader("Session")

st.write("NEWYORK")

st.divider()

st.subheader("Decision")

st.error("NO TRADE")

st.caption("Reason: Market is choppy and no BOS detected.")