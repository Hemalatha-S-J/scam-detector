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
const m=W/2,n=H/2;x.moveTo(m,n-34);x.lineTo(m+28,n-22);x.quadraticCurveTo(m+27,n+20,m,n+36);x.quadraticCurve
