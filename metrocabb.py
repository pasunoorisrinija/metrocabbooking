import streamlit as st
st.title("METRO + CAB BOOKING")
#Metro Stations List
stations=[
    "JNTUH",
    "MYP",
    "Ameerpet",
    "Lbnagar"
]
from_station=st.selectbox("from station",stations)
to_station=st.selectbox("to station",stations)
tickets=st.number_input("Number of tickets",min_value=1,value=1)
need_cab=st.radio("Do you need a cab?",
                  ["yes","No"],index=None)
cab_destination=""
cab_fare=0
if need_cab=="yes":
    cab_destination=st.text_input(" enter your cab destination")
    cab_fare=130
if st.button("BOOK"):
    if from_station == to_station:
        st.error("from and to sations cannot be the same.")
else:
    metro_fare=30 * tickets
    total=metro_fare+cab_fare
    st.success("Booking Done!")
    st.subheader("***Bill Details***")
    st.write(f"from satation: {from_station}")
    st.write(f"to station: {to_station}")
    st.write(f"Tickets : {tickets}")
    st.write(f"metro :{metro_fare}")
    if need_cab=="yes":
        st.write(f"cab from:{to_station}")
        st.write(f"to: {cab_destination}")
        st.write(f"cab bill:{cab_fare}")
        st.write(f"---Total---{total}")