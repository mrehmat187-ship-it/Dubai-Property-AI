import streamlit as st
import joblib
import pandas as pd


model = joblib.load('dubai_model.pkl')

st.title('Dubai Property Price Predictor')
st.caption('Built by Aysha | Rehmat AI')

sqft = st.number_input('Enter Area (Sqft)', min_value=300, max_value=10000, value=1500)
rooms = st.number_input('Enter Number of Rooms', min_value=1, max_value=10, value=3)

if st.button('Predict Price'):
    data = pd.DataFrame({'sqft': [sqft], 'rooms': [rooms]})
    price = model.predict(data)
    st.success(f'Estimated Price: {int(price[0])} AED')
import matplotlib.pyplot as plt

st.markdown("---")
st.header("1️⃣ DLD Fee & Net Rental Yield Calculator")
rent = st.number_input("Expected Annual Rent (AED)", value=75000, step=5000)
service_charge = st.number_input("Annual Service Charges (AED)", value=15000, step=1000)

est_price = int(model.predict(pd.DataFrame({'sqft': [sqft], 'rooms': [rooms]}))[0])
dld_fee = est_price * 0.04
net_yield = ((rent - service_charge) / (est_price + dld_fee)) * 100

st.write(f"**Predicted Price:** {est_price:,} AED | **4% DLD Fee:** {dld_fee:,.0f} AED")
st.subheader(f"📊 True Net Yield: {round(net_yield, 2)}%")

st.header("2️⃣ AI Deal Winner or Loss Trap Alert")
if net_yield >= 6.0:
    st.success("🟢 GREEN ALERT: Deal Winner! (Strong Dubai ROI above 6% Benchmark)")
else:
    st.error("🔴 RED ALERT: Loss Trap! (Below 6% Dubai Market Benchmark)")

st.header("3️⃣ Side-by-Side 2-Property Battle Mode")
col1, col2 = st.columns(2)
with col1:
    jvc_yield = st.number_input("JVC Net Yield (%)", value=6.8, step=0.1)
with col2:
    downtown_yield = st.number_input("Downtown Net Yield (%)", value=5.2, step=0.1)

if jvc_yield > downtown_yield:
    st.info("🏆 WINNER: JVC Property gives higher ROI!")
elif downtown_yield > jvc_yield:
    st.info("🏆 WINNER: Downtown Property gives higher ROI!")
else:
    st.info("🤝 TIE: Both areas give equal ROI!")

st.header("4️⃣ 5-Year Dubai Property Wealth Growth (2026–2030)")
years = [2026, 2027, 2028, 2029, 2030]
wealth = [est_price * (1.08 ** i) for i in range(5)]

fig, ax = plt.subplots()
ax.plot(years, wealth, marker="o", color="green")
ax.set_title("5-Year Dubai Property Wealth Growth")
ax.set_ylabel("Property Value (AED)")
st.pyplot(fig)

st.header("5️⃣ Instant Client Report & B2B Inquiry")
winner = "JVC" if jvc_yield >= downtown_yield else "Downtown"
report_text = f"DUBAI AI REPORT | Price: {est_price:,} AED | Net Yield: {round(net_yield, 2)}% | Winner: {winner}"
st.code(report_text)

st.download_button("📥 Download Client Report (.txt)", data=report_text, file_name="Dubai_Property_AI_Report.txt")
st.markdown("---")
st.success("💼 **Want this Custom AI Engine for Your Real Estate Agency? Contact Aysha Data & AI Hub on LinkedIn!**")
    
