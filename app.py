import streamlit as st
import random
import string
import os

st.set_page_config(page_title="Boss Vault", layout="centered")
st.title("👑 তোর ডিজিটাল সিন্দুক")

# মাস্টার পাসওয়ার্ড দিয়ে ঢোকার সিস্টেম
if 'auth' not in st.session_state:
    st.session_state['auth'] = False

if not st.session_state['auth']:
    password = st.text_input("মাস্টার পাসওয়ার্ড দে শালার পুত:", type="password")
    if st.button("সিন্দুক খুলি আয়"):
        if password == "boss":
            st.session_state['auth'] = True
            st.rerun()
        else:
            st.error("চোরের গুষ্টি! দূরে গিয়া মর।")
else:
    # সিন্দুকের ভেতর এখন শুধু কাজ হবে
    tab1, tab2 = st.tabs(["🔑 পাসওয়ার্ড বানা", "📝 গোপন ফাইল"])

    with tab1:
        site = st.selectbox("কোন সাইটের পাসওয়ার্ড লাগবে?", ["Facebook", "Gmail", "Instagram", "Others"])
        if st.button(f"{site}-এর পাসওয়ার্ড বানা"):
            new_pass = ''.join(random.choice(string.ascii_letters + string.digits) for i in range(12))
            st.code(new_pass)

    with tab2:
        st.subheader("📁 তোর ব্যক্তিগত ফাইল")
        note_to_save = st.text_area("গোপন কিছু লিখে রাখ:")
        if st.button("ফাইলে সেভ কর"):
            # এটি একটি লুকানো ফাইলে সেভ হবে যা সরাসরি দেখা যাবে না
            with open(".vault_data.txt", "a") as f:
                f.write(note_to_save + "\n---\n")
            st.success("সাবাস! ফাইল লুকানো হইছে।")

        if st.checkbox("ফাইল থেকে নোটগুলো বের কর"):
            # ডাবল সিকিউরিটি চেক
            secret_pin = st.text_input("ফাইল খোলার গোপন পিন দে:", type="password")
            if secret_pin == "1234":
                if os.path.exists(".vault_data.txt"):
                    with open(".vault_data.txt", "r") as f:
                        st.text(f.read())
                else:
                    st.warning("ফাইল এখনো খালি!")
            elif secret_pin:
                st.error("পিন ভুল! ফাইল খুলবে না।")

    if st.sidebar.button("লগ আউট"):
        st.session_state['auth'] = False
        st.rerun()
