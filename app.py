import streamlit as st, joblib, sqlite3, html

st.set_page_config(page_title="Scam Shield", page_icon="🛡️")

st.markdown("""<style>
.stApp {background: linear-gradient(135deg, #1b0b3a, #06283d);}
[data-testid="stHeader"] {background: transparent;}
.stApp p, .stApp label, .stApp h3 {color: #eef2ff !important;}
.title {text-align: center; font-size: 36px; font-weight: 900; color: white; text-shadow: 3px 3px #7c3aed, 6px 6px #0008;}
.scene {perspective: 1000px; display: flex; justify-content: center; margin: 20px 0;}
.phone {width: 290px; height: 500px; background: #0b1020; border: 10px solid #222a44; border-radius: 42px; box-shadow: 18px 24px 45px #000b, inset 0 0 0 2px #6d7cff; transform: rotateY(-16deg) rotateX(6deg); transition: 0.6s; overflow: hidden; display: flex; flex-direction: column;}
.phone:hover {transform: rotateY(0) rotateX(0) scale(1.03);}
.top {background: #1f2a55; color: white; text-align: center; padding: 14px; font-weight: 700;}
.chat {flex: 1; padding: 14px; position: relative;}
.bubble {background: #26315f; color: white; padding: 12px; border-radius: 18px 18px 18px 4px; margin-bottom: 12px; font-size: 14px; max-height: 150px; overflow: hidden; animation: pop 0.6s ease;}
.blur {filter: blur(5px); transition: 0.3s;}
.blur:hover {filter: none;}
.reply {color: white; padding: 12px; border-radius: 18px 18px 4px 18px; margin: 0 0 10px 30px; font-size: 14px; font-weight: 600; animation: pop 1s ease;}
.stamp {text-align: center; font-size: 28px; font-weight: 900; border: 5px solid; border-radius: 12px; padding: 6px; margin: 14px 20px; transform: rotate(-12deg); animation: slam 0.7s ease 0.5s both;}
@keyframes pop {from {opacity: 0; transform: translateY(30px) scale(0.6);}}
@keyframes slam {from {opacity: 0; transform: scale(3) rotate(-12deg);}}
.stTextArea textarea {background: #10183a; color: white; caret-color: white; border: 2px solid #6d7cff; border-radius: 20px;}
.stButton button {background: linear-gradient(180deg, #7c3aed, #5b21b6); border: none; border-radius: 30px; width: 100%; box-shadow: 0 5px 0 #2e1065;}
.stButton button:active {transform: translateY(4px); box-shadow: 0 1px 0 #2e1065;}
.card {background: #ffffff12; border: 1px solid #ffffff25; border-radius: 14px; padding: 10px 14px; margin: 8px 0; color: #eef2ff;}
</style>""", unsafe_allow_html=True)

@st.cache_resource
def load():
    return joblib.load("scam_model.pkl"), joblib.load("bully_model.pkl")

scam, bully = load()
db = sqlite3.connect("history.db")
db.execute("CREATE TABLE IF NOT EXISTS history (message TEXT, result TEXT)")

st.markdown('<div class="title">🛡️ SCAM SHIELD</div>', unsafe_allow_html=True)
phone = st.empty()

def fill(text):
    st.session_state.msg = text

c1, c2, c3 = st.columns(3)
c1.button("🎣 Scam", on_click=fill, args=("Congratulations! You have won a free prize. Call now to claim",))
c2.button("😠 Bully", on_click=fill, args=("You are so stupid, nobody likes you",))
c3.button("😊 Safe", on_click=fill, args=("See you at college tomorrow",))

msg = st.text_area("Paste your message (English)", key="msg", height=110)

def score(model, label):
    i = list(model.classes_).index(label)
    return round(model.predict_proba([msg])[0][i] * 100)

def reply(text, color):
    return f'<div class="reply" style="background:{color}">{text}</div>'

chat = '<div class="bubble">👋 Hi! Paste a message below and I will check it.</div>'

if st.button("🔍 ANALYZE MESSAGE") and msg.strip():
    s, b = score(scam, "scam"), score(bully, "bullying")
    found = []
    replies = ""
    if s >= 50:
        found.append("Scam")
        replies += reply("🚨 Scam! Do not click links or share OTP. Call 1930.", "#b91c1c")
    if b >= 50:
        found.append("Bullying")
        replies += reply("⚠️ Bullying! Do not reply. Block and take a screenshot.", "#c2410c")
    if not found:
        replies = reply("✅ This message looks safe.", "#047857")

    text = html.escape(msg).replace("\n", " ").replace("$", "&#36;")
    blur = "blur" if found else ""
    word, color = ("DANGER", "#ff4d6d") if found else ("SAFE", "#2dd4a7")
    chat = f'<div class="bubble {blur}">{text}</div>{replies}<div class="stamp" style="color:{color}">{word}</div><div class="card">Scam risk: {s}% · Bullying risk: {b}%</div>'

    db.execute("INSERT INTO history VALUES (?, ?)", ("[hidden]" if found else msg, ", ".join(found) or "Safe"))
    db.commit()

    if found:
        st.markdown("📢 Report: https://cybercrime.gov.in")

phone.markdown(f'<div class="scene"><div class="phone"><div class="top">💬 Message Guard</div><div class="chat">{chat}</div></div></div>', unsafe_allow_html=True)

st.subheader("📜 Recent checks")
for m, r in db.execute("SELECT message, result FROM history ORDER BY rowid DESC LIMIT 5"):
    icon = "✅" if r == "Safe" else "🚫"
    safe_text = html.escape(m).replace("\n", " ").replace("$", "&#36;")
    st.markdown(f'<div class="card">{icon} <b>{r}</b> · {safe_text}</div>', unsafe_allow_html=True)
