import streamlit as st

# TITLE AND TEXT
st.title("By Aparece Isabelle L.")
st.header("Good Evening")
st.markdown("What's up!")
st.subheader("How was your day?")
st.caption("That's Great!")

# DISPLAY CODE
st.code("x = 2026")

# MATHEMATICAL EXPRESSION
st.latex(r'''a + ar^1 + qr^2 + ar^3''')

# IMAGE
# Replace sample.jpg with your uploaded image filename
# after uploading the image to GitHub.
 File "/mount/src/isabelle/app.py", line 19
   st.image("Messenger_creation_06708952-FAE5-49B3-B400-CB4E85118FBA.jpeg", caption="My Image")
  ^

# CHECKBOX
st.checkbox("Yes")

# BUTTON
st.button("Click me")

# RADIO BUTTON
st.radio(
    "Pick your Gender",
    ["Male", "Female", "Prefer not to say"]
)

# SELECT BOX
st.selectbox(
    "Pick a Fruit",
    ["Watermelon", "Avocado", "Pineapple"]
)

# MULTIPLE SELECTION
st.multiselect(
    "Choose a Planet",
    ["Earth", "Saturn", "Mars"]
)

# SELECT SLIDER
st.select_slider(
    "Pick a Mark",
    ["Good", "Very Good", "Super Good"]
)

# SLIDER
st.slider("Pick a Number", 0, 97)

# NUMBER INPUT
st.number_input("Pick a Number", 0, 97)

# TEXT INPUT
st.text_input("Email Address")

# DATE INPUT
st.date_input("Traveling Date")

# TIME INPUT
st.time_input("School Time")

# TEXT AREA
st.text_area("Description")

# FILE UPLOADER
st.file_uploader("Upload a Photo")

# COLOR PICKER
st.color_picker("Choose your Favorite Color")
# FOOTER
st.divider()
st.caption("Created by Aparece Isabelle L. using Streamlit.")

