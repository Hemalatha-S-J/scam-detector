import streamlit as st, joblib, sqlite3

st.set_page_config(page_title="Scam Shield", page_icon="🛡️")

st.markdown("""<style>
.stApp {background: linear-gradient(135deg, #0f172a, #1e3a8a);}
[data-testid="stHeader"] {background: transparent;}
.stApp h1, .stApp h3, .stApp p, .stApp label,
[data-testid="stText"], [data-testid="stMetric"] * {color: white !important;}
.stButton button {background: #2563eb; border-radius: 12px; width: 100%;}
</style>""", unsafe_allow_html=True)

scam = joblib.load("scam_model.pkl")
bully = joblib.load("bully_model.pkl")
db = sqlite3.connect("history.db")
db.execute("CREATE TABLE IF NOT EXISTS history (message TEXT, result TEXT)")

st.title("🛡️ Scam Shield")
st.write("Check messages for scams and cyberbullying")

def fill(text):
    st.session_state.msg = text

c1, c2, c3 = st.columns(3)
c1.button("🎣 Scam example", on_click=fill,
          args=("Congratulations! You have won a free prize. Call now to claim",))
c2.button("😠 Bully example", on_click=fill,
          args=("You are so stupid, nobody likes you",))
c3.button("😊 Safe example", on_click=fill,
          args=("See you at college tomorrow",))

msg = st.text_area("✉️ Paste your message (English)", key="msg", height=130)

if st.button("🔍 Check Message") and msg.strip():
    found = []
    if scam.predict([msg])[0] == "scam":
        found.append("Scam")
        st.error("🚨 SCAM! Do not click links or share OTP. Call 1930.")
    if bully.predict([msg])[0] == "bullying":
        found.append("Bullying")
        st.warning("⚠️ BULLYING! Do not reply. Block the sender and take a screenshot.")

    if found:
        st.write("📢 Report: https://cybercrime.gov.in")
    else:
        st.success("✅ Safe message")

    db.execute("INSERT INTO history VALUES (?, ?)",
               ("[hidden]" if found else msg, ", ".join(found) or "Safe"))
    db.commit()

rows = db.execute("SELECT message, result FROM history ORDER BY rowid DESC").fetchall()

m1, m2, m3 = st.columns(3)
m1.metric("Total", len(rows))
m2.metric("Flagged", sum(r != "Safe" for _, r in rows))
m3.metric("Safe", sum(r == "Safe" for _, r in rows))

st.subheader("📜 History")
for m, r in rows[:10]:
    st.text(f"{'✅' if r == 'Safe' else '🚫'} {r}: {m}")
