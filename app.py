import streamlit as st, joblib, sqlite3, html

st.set_page_config(page_title="Scam Shield", page_icon="🛡️")

st.markdown("""<style>
.stApp {background: radial-gradient(circle at top, #2a1458, #070b1f 65%);}
[data-testid="stHeader"] {background: transparent;}
.stApp p, .stApp label, .stApp h3 {color: #e6e9ff !important;}
.hero {text-align: center; padding: 10px;}
.shield {font-size: 70px; animation: float 3s ease-in-out infinite;}
@keyframes float {50% {transform: translateY(-12px);}}
.title {font-size: 42px; font-weight: 800; background: linear-gradient(90deg, #22d3ee, #c084fc, #f472b6); -webkit-background-clip: text; color: transparent;}
.stTextArea textarea {background: #11163a; color: #ffffff; caret-color: #ffffff; border: 2px solid #22d3ee; border-radius: 16px;}
.stButton button {background: linear-gradient(90deg, #0891b2, #9333ea); border: none; border-radius: 30px; width: 100%;}
.stButton button:hover {box-shadow: 0 0 18px #22d3ee;}
.cards {display: flex; gap: 14px; margin: 14px 0;}
.card {flex: 1; text-align: center; background: #ffffff12; border: 1px solid #ffffff30; border-radius: 20px; padding: 16px;}
.ring {width: 110px; height: 110px; border-radius: 50%; margin: auto; display: flex; align-items: center; justify-content: center;}
.ring span {width: 82px; height: 82px; border-radius: 50%; background: #11163a; color: white; font-size: 24px; font-weight: 700; display: flex; align-items: center; justify-content: center;}
.row {background: #ffffff10; color: #e6e9ff; border-left: 5px solid; border-radius: 10px; padding: 10px 14px; margin: 8px 0;}
</style>""", unsafe_allow_html=True)

scam = joblib.load("scam_model.pkl")
bully = joblib.load("bully_model.pkl")
db = sqlite3.connect("history.db")
db.execute("CREATE TABLE IF NOT EXISTS history (message TEXT, result TEXT)")

st.markdown('<div class="hero"><div class="shield">🛡️</div><div class="title">SCAM SHIELD</div><p>Detect. Protect. Stay Safe.</p></div>', unsafe_allow_html=True)

def fill(text):
    st.session_state.msg = text

c1, c2, c3 = st.columns(3)
c1.button("🎣 Scam", on_click=fill, args=("Congratulations! You have won a free prize. Call now to claim",))
c2.button("😠 Bully", on_click=fill, args=("You are so stupid, nobody likes you",))
c3.button("😊 Safe", on_click=fill, args=("See you at college tomorrow",))

msg = st.text_area("Paste your message (English)", key="msg", height=130)

def score(model, label):
    i = list(model.classes_).index(label)
    return round(model.predict_proba([msg])[0][i] * 100)

def ring(title, value):
    color = "#fb3b6b" if value >= 50 else "#34d399"
    return f'<div class="card"><div class="ring" style="background: conic-gradient({color} {value}%, #2a2f55 0)"><span>{value}%</span></div><p>{title}</p></div>'

if st.button("🔍 ANALYZE MESSAGE") and msg.strip():
    s, b = score(scam, "scam"), score(bully, "bullying")
    st.markdown(f'<div class="cards">{ring("Scam risk", s)}{ring("Bullying risk", b)}</div>', unsafe_allow_html=True)

    found = []
    if s >= 50:
        found.append("Scam")
        st.error("🚨 SCAM! Do not click links or share OTP. Call 1930.")
    if b >= 50:
        found.append("Bullying")
        st.warning("⚠️ BULLYING! Do not reply. Block the sender and take a screenshot.")

    if found:
        st.markdown("📢 Report: https://cybercrime.gov.in")
    else:
        st.success("✅ This message looks safe")

    db.execute("INSERT INTO history VALUES (?, ?)", ("[hidden]" if found else msg, ", ".join(found) or "Safe"))
    db.commit()

st.subheader("📜 Recent Checks")
for m, r in db.execute("SELECT message, result FROM history ORDER BY rowid DESC LIMIT 8"):
    color = "#34d399" if r == "Safe" else "#fb3b6b"
    st.markdown(f'<div class="row" style="border-color: {color}"><b>{r}</b> · {html.escape(m)}</div>', unsafe_allow_html=True)
