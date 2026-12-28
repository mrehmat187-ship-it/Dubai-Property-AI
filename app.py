import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Dubai Property AI v3 — Institutional ROI & RERA Shield", page_icon="🏙️", layout="wide")

st.title("🏙️ Dubai Property AI v3 — Institutional ROI & Off-Plan Risk Shield")
st.caption("Built by Aysha Data & AI Hub (UAE) | DLD Service Charge Index, Pre-Tenant Holding Cost & Base vs. Stress Modeling")


data = pd.DataFrame({
    "Area_SqFt": [600, 850, 1100, 1400, 1800, 2200, 2600, 3000],
    "Location_Score": [1,2,3,3,4,4,5,5],
    "Price_AED": [850000, 1250000, 1600000, 2200000, 2850000, 3600000, 4500000, 5600000]
})
model = LinearRegression().fit(data[["Area_SqFt", "Location_Score"]], data["Price_AED"])

st.sidebar.header("🎛️ Property & RERA Risk Controls")
area_name = st.sidebar.selectbox("Dubai Community", ["JVC (Jumeirah Village Circle)", "Dubai Marina", "Business Bay", "Downtown Dubai", "Dubai Hills Estate"])
loc_map = {"JVC (Jumeirah Village Circle)": 1, "Dubai Marina": 3, "Business Bay": 3, "Downtown Dubai": 5, "Dubai Hills Estate": 4}
sqft = st.sidebar.slider("Property Size (Sq Ft)", 450, 3000, 950, step=50)
gross_rent = st.sidebar.number_input("Expected Annual Gross Rent (AED)", value=115000, step=5000)

st.sidebar.subheader("🏢 DLD & Holding Cost Inputs (v3)")
sc_per_sqft = st.sidebar.slider("DLD Service Charge (AED / Sq Ft)", 10.0, 35.0, 16.0, step=0.5)
empty_months = st.sidebar.slider("Pre-Tenant Vacant Months Before Lease", 0, 12, 2)
vacancy_buffer = st.sidebar.slider("Post-Handover Annual Vacancy Buffer (%)", 0, 20, 5)
delay_months = st.sidebar.slider("Off-Plan Handover Delay (Months)", 0, 24, 6)

est_price = model.predict([[sqft, loc_map[area_name]]])[0]
dld_fee = est_price * 0.04
agency_fee = est_price * 0.02
annual_sc = sqft * sc_per_sqft
pre_tenant_sc = (annual_sc / 12) * empty_months
total_capital = est_price + dld_fee + agency_fee + pre_tenant_sc

base_net_rent = gross_rent - annual_sc
base_yield = (base_net_rent / total_capital) * 100
base_payback = total_capital / base_net_rent if base_net_rent > 0 else 0

stress_gross_rent = gross_rent * (1 - vacancy_buffer / 100)
stress_net_rent = stress_gross_rent - annual_sc
delayed_rent_loss = (gross_rent / 12) * delay_months
stress_yield = (stress_net_rent / (total_capital + delayed_rent_loss)) * 100
stress_payback = (total_capital + delayed_rent_loss) / stress_net_rent if stress_net_rent > 0 else 0

st.subheader(f"📊 AI Valuation & All-In Acquisition Cost — {area_name}")
m1, m2, m3, m4 = st.columns(4)
m1.metric("AI Estimated Price", f"AED {est_price:,.0f}")
m2.metric("4% DLD + 2% Agency Fee", f"AED {(dld_fee + agency_fee):,.0f}")
m3.metric("Pre-Tenant Holding SC", f"AED {pre_tenant_sc:,.0f}", f"{empty_months} vacant mos")
m4.metric("All-In Capital Deployed", f"AED {total_capital:,.0f}")

st.divider()

col_base, col_stress = st.columns(2)

with col_base:
    st.subheader("🟢 Base Case (On-Time Handover & Full Occupancy)")
    st.metric("Annual DLD Service Charge", f"AED {annual_sc:,.0f}", f"{sc_per_sqft} AED/sq ft")
    st.metric("Base Net Rental Yield", f"{base_yield:.2f}%")
    st.metric("Base Capital Payback", f"{base_payback:.1f} Years")

with col_stress:
    st.subheader("🟠 Stress Case (Handover Delay + Vacancy Buffer)")
    st.metric("Delayed Rent Opportunity Loss", f"AED {delayed_rent_loss:,.0f}", f"{delay_months} mos delay")
    st.metric("Stressed Net Rental Yield", f"{stress_yield:.2f}%", f"-{(base_yield - stress_yield):.2f}% impact")
    st.metric("Stressed Capital Payback", f"{stress_payback:.1f} Years")

st.divider()
if stress_yield >= 6.0:
    st.success(f"✅ DEAL WINNER: Even under a {delay_months}-month handover delay and {vacancy_buffer}% vacancy buffer, stressed net yield holds strong at {stress_yield:.2f}%!")
else:
    st.error(f"🚨 LOSS TRAP ALERT: Factoring in {sc_per_sqft} AED/sq ft DLD service charges, {empty_months} pre-tenant vacant months, and a {delay_months}-month delay drops net yield to {stress_yield:.2f}%.")
st.divider()
st.subheader("📄 Institutional Client Advisory Report")
report_text = f"""============================================================
DUBAI PROPERTY AI v3 — INSTITUTIONAL ROI & RERA RISK REPORT
============================================================
Community: {area_name} | Size: {sqft} Sq Ft
AI Estimated Price: AED {est_price:,.0f}
4% DLD + 2% Agency Fee: AED {(dld_fee + agency_fee):,.0f}
Pre-Tenant Holding Service Charge ({empty_months} mos): AED {pre_tenant_sc:,.0f}
All-In Capital Deployed: AED {total_capital:,.0f}
------------------------------------------------------------
Base Net Yield: {base_yield:.2f}% | Payback: {base_payback:.1f} Years
Stressed Net Yield ({delay_months}m delay + {vacancy_buffer}% vacancy): {stress_yield:.2f}% | Payback: {stress_payback:.1f} Years
------------------------------------------------------------
Prepared & Signed By: Aysha Data & AI Hub (UAE)
============================================================"""
st.code(report_text, language="text")
st.download_button("⬇️ Download Official Client Report (.txt)", report_text, file_name=f"Dubai_Property_v3_{area_name[:10]}.txt")
