import streamlit as st, joblib, sqlite3

scam = joblib.load("scam_model.pkl")
bully = joblib.load("bully_model.pkl")
db = sqlite3.connect("history.db")
db.execute("CREATE TABLE IF NOT EXISTS history (message TEXT, result TEXT)")

st.title("Scam & Cyberbullying Detector")
msg = st.text_area("Message paste pannunga")

if st.button("Check") and msg.strip():
    found = []
    if scam.predict([msg])[0] == "scam":
        found.append("Scam")
        st.error("Scam message! Link click pannadheenga, OTP share pannadheenga. Call 1930.")
    if bully.predict([msg])[0] == "bullying":
        found.append("Bullying")
        st.error("Bullying message! Reply pannama block pannunga, screenshot eduthu vechikonga.")

    if found:
        st.write("Report: https://cybercrime.gov.in")
    else:
        st.success("Safe message")

    result = ", ".join(found) or "Safe"
    db.execute("INSERT INTO history VALUES (?, ?)",
               ("[hidden]" if found else msg, result))
    db.commit()

st.subheader("History")
for m, r in db.execute("SELECT * FROM history ORDER BY rowid DESC LIMIT 10"):
    st.text(f"{r}: {m}")
