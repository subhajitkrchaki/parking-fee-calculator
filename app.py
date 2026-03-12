import math
import streamlit as st

st.title("Parking Fee Calculator")

vehicle = st.selectbox("Vehicle Type", ["Bike", "Car"])
minutes = st.number_input("Total Parked Minutes", min_value=0, step=1, value=0)

if st.button("Calculate Fee"):
    rate_per_hour = 10.0 if vehicle == "Bike" else 20.0
    hours_charged = max(1, math.ceil(minutes / 60))
    total = hours_charged * rate_per_hour

    st.subheader("Receipt")
    st.write(f"**Vehicle:** {vehicle}")
    st.write(f"**Parked minutes:** {int(minutes)}")
    st.write(f"**Hours charged (rounded up):** {hours_charged}")
    st.write(f"**Rate per hour:** ₹{rate_per_hour:.2f}")
    st.success(f"Total Parking Fee: ₹{total:.2f}")
