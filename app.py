import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dubai Property AI Hub", layout="centered")

# Auto-train Dubai Property AI Model cleanly (no version mismatch ever!)
data = pd.DataFrame({
    'sqft': [450,750, 1000, 1300, 1800, 2500, 3500, 5000, 8000],
    'rooms': [1, 1, 2, 2, 3, 3, 4, 5, 7],
    'price': [650000, 950000, 1300000, 1600000, 2100000, 2900000, 3800000, 4800000, 10500000]
})
model = RandomForestRegressor(n_estimators=50, random_state=42)
model.fit(data[['sqft', 'rooms']], data['price'])
st.image("Dubai.jpg", use_container_width=True)

st.title("🏙️ Dubai Property AI — Commercial ROI Engine")
st.caption("Built by **Aysha | Rehmat AI** | Investment & Risk Intelligence")

st.header("🔮 AI Property Price Predictor")
col_a, col_b = st.columns(2)
with col_a:
    sqft = st.number_input("Enter Area (Sqft)", min_value=300, max_value=10000, value=1000, step=50)
with col_b:
    rooms = st.number_input("Enter Number of Rooms", min_value=1, max_value=10, value=2, step=1)

est_price = int(model.predict(pd.DataFrame({'sqft': [sqft], 'rooms': [rooms]}))[0])
if st.button("Predict Price"):
    st.success(f"Estimated Price: **{est_price:,} AED**")

st.markdown("---")
st.header("1️⃣ DLD Fee & Net Rental Yield Calculator")
rent = st.number_input("Expected Annual Rent (AED)", value=75000, step=5000)
service_charge = st.number_input("Annual Service Charges (AED)", value=15000, step=1000)
dld_fee = est_price * 0.04

agency_fee = est_price * 0.02
net_yield = ((rent - service_charge) / (est_price + dld_fee + agency_fee)) * 100
payback_years = round((est_price + dld_fee + agency_fee) / (rent - service_charge), 1)

st.write(f"**Predicted Price:** {est_price:,} AED | **4% DLD:** {dld_fee:,.0f} AED | **2% Agency:** {agency_fee:,.0f} AED")
st.subheader(f"📊 True Net Yield: {round(net_yield, 2)}% | ⏳ Payback: {payback_years} Years")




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
    
