
import streamlit as st
import json
st.set_page_config(
    page_title="ParcelPath",
    page_icon="📦",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F3F7FC;
}

h1, h2, h3 {
    color: #102D50;
}

.stButton > button {
    background-color: #1677D2;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #102D50;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(120deg, #102D50, #1677D2);
padding: 40px;
border-radius: 15px;
text-align: center;
color: white;">

<h1 style="color: white;">📦 ParcelPath</h1>

<h3 style="color: white;">
Your Trusted Courier Tracking Partner
</h3>

<p style="color: white;">
Book, Track and Manage Your Parcels Easily.
</p>

</div>
""", unsafe_allow_html=True)

if "parcels" not in st.session_state:
    with open("parcels.json", "r") as file:
        st.session_state.parcels = json.load(file)

menu = st.sidebar.selectbox(
    "Select Option",
    ["Home", "Book a Parcel", "Track a Parcel",
     "Update Status", "View All Parcels"]
)


if menu == "Home":

   

    st.divider()

    total = len(st.session_state.parcels)

    delivered = sum(
        1 for p in st.session_state.parcels
        if p["Status"] == "Delivered"
    )

    transit = sum(
        1 for p in st.session_state.parcels
        if p["Status"] == "In Transit"
    )

    picked = sum(
        1 for p in st.session_state.parcels
        if p["Status"] == "Picked Up"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📦 Total Parcels", total)
    col2.metric("✅ Delivered", delivered)
    col3.metric("🚚 In Transit", transit)
    col4.metric("📍 Picked Up", picked)

    st.divider()

    st.subheader("Why Choose ParcelPath?")

    col1, col2, col3 = st.columns(3)

    col1.info("📦 Easy Parcel Booking")
    col2.info("🚚 Status Updates")
    col3.info("🔍 Simple Parcel Tracking")



if menu == "Book a Parcel":

    st.header("📦 Book Your Parcel")
    st.write("Enter the details to book your parcel.")

    col1, col2 = st.columns(2)

    with col1:
        sender = st.text_input("Sender Name")
        pickup = st.text_input("Pickup Location")

    with col2:
        receiver = st.text_input("Receiver Name")
        delivery = st.text_input("Delivery Location")

    parcel_type = st.selectbox(
        "Parcel Type",
        ["Document", "Clothes", "Electronics", "Other"]
    )

    if st.button("Book Parcel"):

        if sender.strip() != "" and receiver.strip() != "" and pickup.strip() != "" and delivery.strip() != "":

          numbers = [
            int(p["Tracking ID"][2:])
            for p in st.session_state.parcels
            if p["Tracking ID"].startswith("PP") and p["Tracking ID"][2:].isdigit()
]

          next_number = max(numbers, default=1000) + 1
          tracking_id = "PP" + str(next_number)

          parcel = {

                "Tracking ID": tracking_id,
                "Sender": sender,
                "Receiver": receiver,
                "Pickup": pickup,
                "Delivery": delivery,
                "Parcel Type": parcel_type,
                "Status": "Booked"
            }

          st.session_state.parcels.append(parcel)

          with open("parcels.json", "w") as file:
                json.dump(st.session_state.parcels, file, indent=4)

          st.success("Parcel booked successfully!")
          st.info("Your Tracking ID: " + tracking_id)

        else:
           st.warning("Please fill all details")



if menu == "Track a Parcel":

    st.header("🚚 Track Your Parcel")
    st.write("Enter your tracking ID to check parcel details.")

    search_id = st.text_input("Tracking ID", placeholder="Example: PP1003")

    if st.button("Track Parcel"):

        found = False

        for parcel in st.session_state.parcels:

            if parcel["Tracking ID"] == search_id.strip():

                found = True

                st.success("Parcel Found Successfully!")

                st.subheader("Parcel Details")

                col1, col2 = st.columns(2)

                col1.write("**Sender:** " + parcel["Sender"])
                col2.write("**Receiver:** " + parcel["Receiver"])

                col1.write("**Pickup:** " + parcel["Pickup"])
                col2.write("**Delivery:** " + parcel["Delivery"])

                st.write("**Parcel Type:**", parcel["Parcel Type"])

                st.divider()

                st.subheader("📦 Parcel Journey")

                statuses = [
                    "Booked",
                    "Picked Up",
                    "In Transit",
                    "Out for Delivery",
                    "Delivered"
                ]

                current_status = parcel["Status"]

                if current_status in statuses:

                    current_step = statuses.index(current_status)

                    st.progress((current_step + 1) / len(statuses))

                    for i, status in enumerate(statuses):

                        if i < current_step:
                            st.write("✅", status)

                        elif i == current_step:
                            st.success("📍 Current Status: " + status)

                        else:
                            st.write("⏳", status)

        if found == False:
            st.error("Invalid Tracking ID. Please try again.")

if menu == "Update Status":
    st.header("Update Parcel Status")

    update_id = st.text_input("Enter Tracking ID")

    new_status = st.selectbox(
        "Select New Status",
        ["Picked Up", "In Transit", "Out for Delivery", "Delivered"]
    )

    if st.button("Update Status"):
        found = False

        for parcel in st.session_state.parcels:
            if parcel["Tracking ID"] == update_id:
                parcel["Status"] = new_status
                with open("parcels.json", "w") as file:
                 json.dump(st.session_state.parcels, file, indent=4)
                st.success("Status updated successfully!")
                found = True

        if found == False:
            st.error("Invalid Tracking ID")

if menu == "View All Parcels":
    st.header("All Parcel Details")

    if len(st.session_state.parcels) > 0:
        st.table(st.session_state.parcels)
    else:
        st.warning("No parcels booked yet")
