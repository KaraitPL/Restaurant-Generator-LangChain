import streamlit as st
import chain_helper

st.title("Restaurant Generator")

cuisine = st.sidebar.selectbox("Pick a cuisine", ("American", "Italian", "Spanish", "Mexican", "Chinese", "Polish"))

if cuisine:
    response = chain_helper.get_restaurant_name_and_items(cuisine)

    st.header(response['restaurant_name'].strip())
    menu_items = response['menu_items'].strip().split(',')
    st.write("**Menu Items**")
    for item in menu_items:
        st.write("-", item)