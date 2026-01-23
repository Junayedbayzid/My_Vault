import streamlit as st
import random
import string

st.set_page_config(page_title="Boss Vault")
st.title("👑 তোর ডিজিটাল সিন্দুক")

# মাস্টার পাসওয়ার্ড চেক
if 'auth' not in st.session_state:
    st.session_state['auth'] = False

if not st.session_state['auth']:
    st.subheader("🔐 আগে লক খোল শালার পুত!")
    password = st.text_input("মাস্টার পাসওয়ার্ড দে:", type="password")
    if st.button("সিন্দুক খুলি আয়"):
        if password == "boss":
            st.session_state['auth'] = True
            st.rerun()
        else:
            st.error("ভুল পাসওয়ার্ড! তুই কি চোর?")
else:
    # --- অংশ ১: পাসওয়ার্ড জেনারেটর ---
    st.subheader("🔑 পাসওয়ার্ড বানা")
    site = st.selectbox("কোথায় পাসওয়ার্ড লাগাবি?", ["Facebook", "Gmail", "Instagram", "Others"])
    
    if st.button(f"{site}-এর পাসওয়ার্ড বানা"):
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        new_pass = ''.join(random.choice(chars) for i in range(12))
        st.code(new_pass)
        st.info("এই পাসওয়ার্ডটা নিচের ডায়েরিতে লিখে রাখ।")

    st.divider()

    # --- অংশ ২: ডিজিটাল ডায়েরি (তোর পছন্দের ফিচার) ---
    st.subheader("📝 তোর ডিজিটাল ডায়েরি")
    note = st.text_area("পাসওয়ার্ড বা নোট এখানে লিখ:")
    
    if st.button("ডায়েরিতে সেভ কর"):
        if 'notes' not in st.session_state:
            st.session_state['notes'] = []
        st.session_state['notes'].append(note)
        st.success("সাবাস! ডায়েরিতে সেভ হইছে।")

    if st.checkbox("আগের নোটগুলো দেখ"):
        if 'notes' in st.session_state and st.session_state['notes']:
            for n in st.session_state['notes']:
                st.text(f"📌 {n}")
        else:
            st.warning("ডায়েরি এখনো খালি!")

    if st.button("লগ আউট"):
        st.session_state['auth'] = False
        st.rerun()
