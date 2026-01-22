import streamlit as st
import random
import string

st.set_page_config(page_title="Boss Vault", page_icon="👑")
st.title("👑 তোর ডিজিটাল সিন্দুক")

if 'auth' not in st.session_state:
    st.session_state['auth'] = False

if not st.session_state['auth']:
    st.subheader("🔒 আগে লক খোল শালার পুত!")
    password = st.text_input("মাস্টার পাসওয়ার্ড দে:", type="password")
    if st.button("সিন্দুক খুলি আয়"):
        if password == "boss":
            st.session_state['auth'] = True
            st.rerun()
        else:
            st.error("ভুল পাসওয়ার্ড! তুই কি চোর নাকি রে?")
else:
    st.sidebar.success("✅ বন্ধু, তুই এখন ভেতরে!")
    if st.sidebar.button("ভাগলাম (Logout)"):
        st.session_state['auth'] = False
        st.rerun()

    option = st.selectbox('কোথায় পাসওয়ার্ড লাগাবি?', ('Facebook', 'TikTok', 'Instagram', 'bKash', 'অন্যান্য'))
    
    if st.button(f"{option}-এর পাসওয়ার্ড বানা"):
        chars = string.ascii_letters + string.digits + "!@#$%"
        new_pass = "".join(random.choice(chars) for i in range(15))
        st.code(new_pass, language='text')
        st.success(f"তোর {option}-এর জন্য এইটা সেট কর। কাউকে বলিস না!")
