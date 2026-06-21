import streamlit as st
import requests
import time

st.set_page_config(page_title="AECGI Video Engine", page_icon="🎬", layout="wide")
st.title("🎬 AECGI SUPER AI VIDEO ENGINE v9.0")
st.write("Urubuga rwuzuye rwo Gukora Video z'Iminota 5 Ukoresheje Ubwenge bwa AI (Replicate Hub)")

st.sidebar.header("⚙️ AECGI Core Settings")
replicate_key = st.sidebar.text_input("Shyiramo Replicate API Key:", type="password")

st.header("🎞️ Gukora no Guhindura Video (Hollywood Grade)")
ai_editing_prompt = st.text_input("Bwira AI icyo ishyira muri video (Urugero: 'A high-speed car chase in Kigali'):")

if st.button("🚀 Tangira Gukora Video") and ai_editing_prompt:
    if not replicate_key:
        st.error("⚠️ Ugomba gushyiramo Replicate API Key mu ruhande (Sidebar) ngo ubu buryo bukore!")
    else:
        with st.spinner("AECGI System iri gukorana na Replicate AI..."):
            try:
                headers = {"Authorization": f"Token {replicate_key}", "Content-Type": "application/json"}
                data = {"version": "14a1a666cfd4e9a0f023f05d60e7e0fb845ff4b13ee4ed6f8da956e10816999a", "input": {"prompt": ai_editing_prompt, "aspect_ratio": "16:9"}}
                response = requests.post("https://api.replicate.com/v1/predictions", headers=headers, json=data)
                prediction_id = response.json().get("id")
                
                if prediction_id:
                    status = "starting"
                    ai_video_url = ""
                    while status not in ["succeeded", "failed"]:
                        time.sleep(5)
                        check_res = requests.get(f"https://api.replicate.com/v1/predictions/{prediction_id}", headers=headers)
                        status = check_res.json().get("status")
                        if status == "succeeded":
                            ai_video_url = check_res.json().get("output")
                            break
                    if ai_video_url:
                        st.success("✅ Filime yawe iruzuye neza!")
                        st.video(ai_video_url[0] if isinstance(ai_video_url, list) else ai_video_url)
                    else: st.error("AI yanze guhindura video.")
                else: st.error("API Key ifite ikibazo.")
            except Exception as e: st.error(f"Haza ikosa: {e}")streamlit
requestsservices:
  - type: web
    name: aecgi-hollywood-app
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: streamlit run main.py --server.port $PORT --server.address 0.0.0.0
