import streamlit as st, joblib, sqlite3, html

st.set_page_config(page_title="Scam Shield", page_icon="🛡️")

st.markdown("""<style>
.stApp {background: radial-gradient(ellipse at top, #13234a, #050a18 70%);}
[data-testid="stHeader"] {background: transparent;}
.stApp p, .stApp label, .stApp h3 {color: #dbe4ff !important;}
.stTextArea textarea {background: #0c1530; color: white; caret-color: white; border: 1px solid #2b4a8b; border-radius: 14px;}
.stButton button {background: linear-gradient(180deg, #2f7df6, #1d55c4); border: none; border-radius: 12px; width: 100%; box-shadow: 0 5px 0 #0f2f73, 0 10px 20px #0008;}
.stButton button:active {transform: translateY(4px); box-shadow: 0 1px 0 #0f2f73;}
.panel {background: linear-gradient(145deg, #ffffff14, #ffffff05); border: 1px solid #ffffff22; border-radius: 16px; padding: 14px 18px; margin: 10px 0; color: #dbe4ff; box-shadow: 0 14px 30px #0009; transform: perspective(700px) rotateX(5deg); transition: 0.3s;}
.panel:hover {transform: perspective(700px) rotateX(0) translateY(-4px);}
.track {height: 10px; background: #ffffff18; border-radius: 10px; margin-top: 8px;}
.fill {height: 10px; border-radius: 10px;}
.alert {border-radius: 14px; padding: 16px 18px; margin: 10px 0; color: #ffffff; font-size: 17px; font-weight: 700; box-shadow: 0 10px 25px #0009;}
</style>""", unsafe_allow_html=True)

GLOBE = """<body style="margin:0;background:transparent;font-family:Segoe UI,sans-serif;text-align:center;color:white;overflow:hidden">
<div style="font-size:30px;font-weight:800;letter-spacing:6px">SCAM SHIELD</div>
<canvas id="g"></canvas>
<div style="color:__C__;font-weight:600;letter-spacing:2px">__T__</div>
<script>
const c=document.getElementById('g'),x=c.getContext('2d'),C='__C__';
let W,H=280,a=0,tilt=-0.35;
function size(){W=c.width=innerWidth;c.height=H} size(); onresize=size;
onpointermove=e=>tilt=(e.clientY/300-0.5)*1.4;
const pts=[];
for(let i=0;i<600;i++){const y=1-2*(i+0.5)/600,r=Math.sqrt(1-y*y),k=i*2.39996;pts.push([Math.cos(k)*r,y,Math.sin(k)*r])}
const tags=['PHISHING','OTP FRAUD','BULLYING','FAKE PRIZE'];
function project(X,Y,Z,rot){const R=Math.min(105,W*0.24);
const X1=X*Math.cos(rot)-Z*Math.sin(rot),Z1=X*Math.sin(rot)+Z*Math.cos(rot);
const Y1=Y*Math.cos(tilt)-Z1*Math.sin(tilt),Z2=Y*Math.sin(tilt)+Z1*Math.cos(tilt),s=3/(3+Z2);
return [W/2+X1*R*s,H/2+Y1*R*s,Z2,s]}
function draw(){x.clearRect(0,0,W,H);a+=0.006;
for(const q of pts){const [px,py,z,s]=project(...q,a);x.globalAlpha=Math.max(0.1,(1-z)/2);x.fillStyle=C;x.beginPath();x.arc(px,py,1.7*s,0,7);x.fill()}
x.globalAlpha=1;x.shadowColor=C;x.shadowBlur=25;x.fillStyle=C;x.beginPath();
const m=W/2,n=H/2;x.moveTo(m,n-34);x.lineTo(m+28,n-22);x.quadraticCurveTo(m+27,n+20,m,n+36);x.quadraticCurveTo(m-27,n+20,m-28,n-22);x.closePath();x.fill();
x.shadowBlur=0;x.strokeStyle='white';x.lineWidth=5;x.beginPath();x.moveTo(m-11,n);x.lineTo(m-3,n+9);x.lineTo(m+13,n-9);x.stroke();
tags.forEach((t,i)=>{const k=a*1.6+i*1.57;const [px,py,z,s]=project(1.45*Math.cos(k),0,1.45*Math.sin(k),0);
x.globalAlpha=Math.max(0.2,(1.5-z)/2.5);x.font='bold '+Math.round(11*s)+'px Segoe UI';x.textAlign='center';x.fillStyle='white';x.fillText(t,px,py)});
x.globalAlpha=1;requestAnimationFrame(draw)}
draw();
</script></body>"""

@st.cache_resource
def load():
    return joblib.load("scam_model.pkl"), joblib.load("bully_model.pkl")

scam, bully = load()
db = sqlite3.connect("history.db")
db.execute("CREATE TABLE IF NOT EXISTS history (message TEXT, result TEXT)")

hero = st.empty()
color, status = "#38bdf8", "SYSTEM READY"

def fill(text):
    st.session_state.msg = text

c1, c2, c3 = st.columns(3)
c1.button("Scam sample", on_click=fill, args=("Congratulations! You have won a free prize. Call now to claim",))
c2.button("Bully sample", on_click=fill, args=("You are so stupid, nobody likes you",))
c3.button("Safe sample", on_click=fill, args=("See you at college tomorrow",))

msg = st.text_area("Paste your message (English)", key="msg", height=120)

def score(model, label):
    i = list(model.classes_).index(label)
    return round(model.predict_proba([msg])[0][i] * 100)

def meter(title, value):
    c = "#ff4d6d" if value >= 50 else "#2dd4a7"
    st.markdown(f'<div class="panel"><b>{title}</b> <span style="float:right;color:{c}">{value}%</span><div class="track"><div class="fill" style="width:{value}%;background:{c}"></div></div></div>', unsafe_allow_html=True)

def alert(text, background):
    st.markdown(f'<div class="alert" style="background:{background}">{text}</div>', unsafe_allow_html=True)

if st.button("ANALYZE MESSAGE") and msg.strip():
    s, b = score(scam, "scam"), score(bully, "bullying")
    meter("Scam risk score", s)
    meter("Bullying risk score", b)

    found = []
    if s >= 50:
        found.append("Scam")
        alert("🚨 SCAM DETECTED! Do not click links or share OTP. Call 1930.", "#b91c1c")
    if b >= 50:
        found.append("Bullying")
        alert("⚠️ BULLYING DETECTED! Do not reply. Block the sender and take a screenshot.", "#c2410c")

    if found:
        color, status = "#ff4d6d", "THREAT DETECTED"
        st.markdown("Report: https://cybercrime.gov.in")
    else:
        color, status = "#2dd4a7", "MESSAGE SAFE"
        alert("✅ This message looks safe", "#047857")

    db.execute("INSERT INTO history VALUES (?, ?)", ("[hidden]" if found else msg, ", ".join(found) or "Safe"))
    db.commit()

with hero:
    st.iframe(GLOBE.replace("__C__", color).replace("__T__", status), height=360)

st.subheader("Recent checks")
for m, r in db.execute("SELECT message, result FROM history ORDER BY rowid DESC LIMIT 6"):
    c = "#2dd4a7" if r == "Safe" else "#ff4d6d"
    st.markdown(f'<div class="panel" style="border-left: 5px solid {c}"><b>{r}</b> · {html.escape(m)}</div>', unsafe_allow_html=True)
