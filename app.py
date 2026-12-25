import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="Dubai Property AI — Commercial ROI Engine v2", page_icon="🏙️", layout="wide")

# 1. Self-Training AI Engine (DLD Market Benchmark)
@st.cache_resource
def train_model():
    data = pd.DataFrame({
        "Area_Code": [1, 1, 1, 2, 2, 2, 3, 3, 3],
        "Sqft": [750, 1200, 1800, 800, 1300, 1900, 650, 1100, 1600],
        "Bedrooms": [1, 2, 3, 1, 2, 3, 1, 2, 3],
        "Price": [1850000, 2900000, 4400000, 1550000, 2400000, 3650000, 820000, 1220000, 1780000]
    })
    X = data[["Area_Code", "Sqft", "Bedrooms"]]
    y = data["Price"]
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)
    return model

model = train_model()

st.title("🏙️ Dubai Property AI — Commercial ROI & Stress-Test Engine (v2)")
st.markdown("**Built by Aysha Data & AI Hub** | Real-Time Valuation, 4% DLD + 2% Agency Costs, Payback Years & Year-3 Service Charge Stress-Test")

# 2. Sidebar Inputs
st.sidebar.header("🏢 Property & Stress-Test Inputs")
area_map = {"Downtown Dubai": 1, "Dubai Marina": 2, "JVC": 3}
area = st.sidebar.selectbox("Select Dubai Area", list(area_map.keys()), index=2)
sqft = st.sidebar.slider("Property Size (Sqft)", 450, 2500, 900, step=50)
bedrooms = st.sidebar.selectbox("Bedrooms", [1, 2, 3], index=0)

annual_rent = st.sidebar.number_input("Expected Annual Rent (AED)", min_value=30000, max_value=500000, value=78000, step=2000)
service_charge = st.sidebar.number_input("Year-1 Annual Service Charge (AED)", min_value=3000, max_value=80000, value=12000, step=1000)
sc_growth = st.sidebar.slider("Annual Service Charge Escalation (%/yr)", 0.0, 15.0, 5.0, step=0.5)
rent_growth = st.sidebar.slider("Annual Rent Growth (%/yr)", 0.0, 15.0, 4.0, step=0.5)

# 3. Core Financial & Break-Even Calculations
est_price = float(model.predict([[area_map[area], sqft, bedrooms]])[0])
dld_fee = est_price * 0.04
agency_fee = est_price * 0.02
total_cost = est_price + dld_fee + agency_fee

net_profit_y1 = annual_rent - service_charge
net_yield_y1 = (net_profit_y1 / total_cost) * 100
payback_years = total_cost / net_profit_y1 if net_profit_y1 > 0 else 99.9

# Year-3 Stress-Test Calculation
rent_y3 = annual_rent * ((1 + rent_growth / 100) ** 2)
sc_y3 = service_charge * ((1 + sc_growth / 100) ** 2)
net_yield_y3 = ((rent_y3 - sc_y3) / total_cost) * 100

# 4. Top KPI Cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("AI Estimated Price", f"AED {est_price:,.0f}")
c2.metric("All-In Cost (4% DLD + 2% Agency)", f"AED {total_cost:,.0f}", f"Fees: AED {dld_fee + agency_fee:,.0f}")
c3.metric("Year-1 Net Yield vs Year-3", f"{net_yield_y1:.2f}%", f"Yr-3: {net_yield_y3:.2f}%")
c4.metric("Break-Even (Payback Years)", f"{payback_years:.1f} Yrs")

# 5. Red / Green Commercial Deal Alert (with Year-3 Trap Detection)
if net_yield_y1 >= 6.0 and net_yield_y3 >= 6.0:
    st.success(f"🟢 DEAL WINNER: Strong {net_yield_y1:.2f}% Year-1 Net Yield and holds {net_yield_y3:.2f}% in Year 3 even with {sc_growth:.1f}%/yr service charge inflation!")
elif net_yield_y1 >= 6.0 and net_yield_y3 < 6.0:
    st.warning(f"🟡 YEAR-3 MARGIN SQUEEZE: Starts green at {net_yield_y1:.2f}%, but {sc_growth:.1f}%/yr rising service charges compress yield to {net_yield_y3:.2f}% by Year 3.")
else:
    st.error(f"🔴 LOSS TRAP: Net Yield is {net_yield_y1:.2f}% (below 6% Dubai benchmark) with {payback_years:.1f} years payback.")

st.divider()

# 6. Dynamic 2-Area Battle Mode (Compare Any 2 Dubai Areas)
st.subheader("⚔️ Live 2-Area Battle Mode (Compare Any Dubai Areas)")
b_col1, b_col2 = st.columns(2)
with b_col1:
    area_a = st.selectbox("Property A Area", list(area_map.keys()), index=0, key="ba")
with b_col2:
    area_b = st.selectbox("Property B Area", list(area_map.keys()), index=2, key="bb")

rent_rates = {"Downtown Dubai": 0.055, "Dubai Marina": 0.068, "JVC": 0.088}
price_a = float(model.predict([[area_map[area_a], sqft, bedrooms]])[0]) * 1.06
price_b = float(model.predict([[area_map[area_b], sqft, bedrooms]])[0]) * 1.06
yield_a = ((price_a * rent_rates[area_a] - service_charge) / price_a) * 100
yield_b = ((price_b * rent_rates[area_b] - service_charge) / price_b) * 100

battle_df = pd.DataFrame({
    "Metric": ["All-In Acquisition Cost (AED)", "Estimated Net Yield (%)", "Estimated Payback (Years)"],
    area_a: [f"AED {price_a:,.0f}", f"{yield_a:.2f}%", f"{100/yield_a:.1f} Yrs" if yield_a > 0 else "N/A"],
    area_b: [f"AED {price_b:,.0f}", f"{yield_b:.2f}%", f"{100/yield_b:.1f} Yrs" if yield_b > 0 else "N/A"]
})
st.table(battle_df)

# 7. 5-Year Cashflow & Service Charge Escalation Chart
st.subheader("📈 5-Year Net Cashflow vs Service Charge Escalation")
years = [1, 2, 3, 4, 5]
net_cashflows = [
    (annual_rent * ((1 + rent_growth / 100) ** (y - 1))) - (service_charge * ((1 + sc_growth / 100) ** (y - 1)))
    for y in years
]
fig, ax = plt.subplots(figsize=(8, 3.2))
ax.plot(years, net_cashflows, marker="o", linewidth=2.5, color="#00A86B", label="Net Annual Rent After Service Charge")
ax.set_xticks(years)
ax.set_xlabel("Ownership Year")
ax.set_ylabel("Net Profit (AED)")
ax.set_title(f"{area} — 5-Year Net Income Trajectory ({sc_growth:.1f}%/yr Service Charge Growth)")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
st.pyplot(fig)

# 8. Client Report & Direct LinkedIn Inquiry
st.divider()
st.subheader("📩 Client Advisory & Custom AI Inquiry")
report_text = (
    f"DUBAI PROPERTY AI REPORT — {area} ({sqft} Sqft, {bedrooms} BR)\n"
    f"Estimated Price: AED {est_price:,.0f} | All-In Cost (4% DLD + 2% Agency): AED {total_cost:,.0f}\n"
    f"Year-1 Net Yield: {net_yield_y1:.2f}% | Year-3 Stress-Tested Yield: {net_yield_y3:.2f}%\n"
    f"Break-Even Payback: {payback_years:.1f} Years\n"
    f"Prepared by : Aysha | Aysha Data & AI Hub (UAE)"
)
st.download_button("📄 Download Instant Client Report (.txt)", data=report_text, file_name="Dubai_Property_AI_Report.txt")
st.link_button("💬 Contact Aysha Data & AI Hub on LinkedIn", "https://linkedin.com")
st.markdown("---")
st.subheader("🛡️ Blue Ocean Shield: Off-Plan Handover Delay & RERA Risk")
delay_months = st.slider("Expected Handover Delay (Months)", 0, 18, 6, step=1)
delay_loss = (total_cost * (net_yield_y1 / 100) / 12 ) * delay_months
new_payback =  payback_years + (delay_months / 12)

col_d1, col_d2 = st.columns(2)
col_d1.metric("💸 Rent Lost Due to Delay", f"AED {delay_loss:,.0f}", delta=f"-{delay_months} Months", delta_color="inverse")
col_d2.metric("⏳ Revised Payback Period", f"{new_payback:.1f} Yrs", delta=f"+{delay_months/12:.1f} Yrs", delta_color="inverse")

if delay_months >= 6:
    st.warning("⚠️ Off-Plan Risk Alert: Always verify RERA Project Number & DLD Escrow Account before paying!")
else:
    st.success("✅ Ready / On-Time Handover: Immediate rental cashflow active!")
