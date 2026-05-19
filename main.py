import streamlit as st
import helper_functions

st.title("🍎 DID YOU KNOW ABOUT THIS FRUIT?")

origin = st.sidebar.selectbox(
    "Pick One Origin",
    ("India", "China", "Australia", "Switzerland")
)

if origin:

    st.header(f"This fruit is from {origin}")

    with st.spinner("Generating fruit details..."):

        response = helper_functions.generate_response(origin)

        # Show fruit name
        st.subheader(f"Fruit Name: {response['fruit_name']}")

        # Split features into lines
        features = response['fruit_features'].split("\n")

        # Display bullet points
        for item in features:
            if item.strip():
                st.write(f"- {item}")