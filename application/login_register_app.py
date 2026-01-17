import streamlit as st
import database as db
import re
import os


# Create a dictionary to store user data (In a real application, you'd use a database)
user_data = {}
pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
def register():
    st.subheader("Register")
    new_username = st.text_input("Username")
    new_password = st.text_input("Password", type="password")
    
    if st.button("Register"):
        if new_username and new_password:
            if re.match(pattern,new_username):
                db.add_elemet(email=new_username,password=new_password)
                st.success("Registration successful. You can now login.")
                print(user_data)
                os.system("streamlit run application\gui.py")
            else:
                st.error("Username and password are not correct.")
            
        else:
            st.error("Username and password are required fields.")


def login():
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        if username and password:
            if re.match(pattern,username):
                if db.check_exist(email=username,password=password):
                    os.system("streamlit run application\gui.py")
                    st.success(f"Welcome, {username}!")
                    print(user_data)
                else:
                    st.error("this user is not found")
            else:
                st.error("Username and password are not correct.")
        else:
            st.error("Invalid username or password.")
    

def main():
    st.title("Multi Language Translator")
    
    choice = st.radio("Select an option:", ("Login", "Register"))
    
    if choice == "Register":
        register()
    elif choice == "Login":
        login()

if __name__ == "__main__":
    main()


