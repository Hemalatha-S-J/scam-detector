import streamlit as st, joblib, sqlite3, html

st.set_page_config(page_title="Scam Shield", page_icon="🛡️")

st.markdown("""<style>
.stApp {background: radial-gradient(circle at top, #2a1458, #050818 65%);}
.stApp::before {content: ""; position: fixed; left: -50%; bottom: 0; width: 200%; height: 45%; pointer-events: none; background-image: linear-gradient(#22d3ee33 1px, transparent 1px), linear-gradient(90deg, #22d3ee33 1px, transparent 1px); background-size: 40px 40px; transform: perspective(300px) rotateX(60deg); transform-origin: bottom;}
[data-testid="stHeader"] {background: transparent;}
.stApp p, .stApp label, .stApp h3 {color: #e6e9ff !important;}
.hero {text-align: center;}
.scene {position: relative; height: 170px; perspective: 600px;}
.shield {font-size: 80px; line-height: 170px; display: inline-block; animation: turn 4s linear infinite; filter: drop-shadow(0 0 25px #22d3ee);}
.orbit {position: absolute; top: 15px; left: calc(50% - 75px); width: 150px; height: 150px; border: 3px dashed #22d3ee; border-radius: 50%; animation: orbit 6s linear infinite;}
.orbit.two {border-color: #f472b6; animation: orbit2 9s linear infinite;}
@keyframes turn {to {transform: rotateY(360deg);}}
@keyframes orbit {from {transform: rotateX(72deg) rotateZ(0);} to {transform: rotateX(72deg) rotateZ(360deg);}}
@keyframes orbit2 {from {transform: rotateY(68deg) rotateZ(0);} to {transform: rotateY(68deg) rotateZ(360deg);}}
.title {font-size: 40px; font-weight: 900; color: #ffffff; letter-spacing: 3px; text-shadow: 1px 1px #22d3ee, 3px 3px #7c3aed, 5px 5px #4c1d95, 8px 8px 20px #000;}
.stTextArea textarea {background: #11163a; color: white; caret-color: white; border: 2px solid #22d3ee; border-radius: 16px; box-shadow: 0 8px 25px #22d3ee44;}
.stButton button {background: linear-gradient(90deg, #0891b2, #9333ea); border: none; border-radius: 16px; width: 100%; box-shadow: 0 6px 0 #3b0764;}
.stButton button:active {transform: translateY(5px); box-shadow: 0 1px 0 #3b0764;}
.cards {display: flex; gap: 12px; margin: 16px 0; perspective: 800px;}
.card {flex: 1; text-align: center; background: linear-gradient(145deg, #ffffff20, #ffffff08); border: 1px solid #ffffff40; border-radius: 20px; padding: 16px; box-shadow: 0 15px 30px #0008; transform: rotateX(10deg); transition: 0.4s;}
.card:hover {transform: rotateX(0) scale(1.05);}
.ring {width: 110px; height: 110px; border-radius: 50%; margin: auto; display: flex; align-items: center; justify-content: center;}
.ring span {width: 82px; height: 82px; border-radius: 50%; background: #11163a; color: white; font-size: 24px; font-weight: 700; display: flex; align-items: center; justify-content: center;}
.flip {flex: 1; height: 120px; perspective: 700px;}
.inner {position: relative; height: 100%; transform-style: preserve-3d; transition: 0.7s;}
.flip:hover .inner {transform: rotateY(180deg);}
.face {position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden; display: flex; align-items: center; justify-content: center; text-align: center; border-radius: 16px; padding: 8px; color: white; background: linear-gradient(145deg, #1e3a8a, #6d28d9); box-shadow: 0 10px 20px #0008;}
.back {transform: rotateY(180deg); font-size: 13px; background: linear-gradient(145deg, #be185d, #7c2d12);}
.row {background: #11163acc; color: #e6e9ff; border-left: 6px solid; border-radius: 12px; padding: 10px 14px; margin: 10px 0; box-shadow: 0 6px 12px #0007;}
</style>""", unsafe_allow_html=True)

scam = joblib.load("scam_model.pkl")
bully = joblib.load("bully_model.pkl")
db = sqlite3.connect("history.db")
db.execute("CREATE TABLE IF NOT EXISTS history (message TEXT, result TEXT)")

st.markdown('<div class="hero"><div class="scene"><div class="orbit"></div><div class="orbit two"></div><div class="shield">🛡️</div></div><div class="title">SCAM SHIELD</div><p>Detect. Protect. Stay Safe.</p></div>', unsafe_allow_html=True)

def flip(front, back):
    return f'<div class="flip"><div class="inner"><div class="face">{front}</div><div class="face back">{back}</div></div></div>'

st.markdown('<div class="cards">' + flip("🎣<br>Fake Prize", "Real prizes never ask for money or OTP") + flip("🔗<br>Bad Links", "Check the website name before clicking") + flip("💬<br>Bullying", "Do not reply. Block and report") + '</div>', unsafe_allow_html=True)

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
