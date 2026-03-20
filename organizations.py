import streamlit as st
import openai

# --- CONFIG ---
st.set_page_config(page_title="NGO Deep-Scan 🛰️", layout="wide")

# --- THE NGO SPECIALIST RESEARCHER ---
@st.cache_data(show_spinner=False, ttl=3600)
def ngo_deep_researcher(ngo_name, region):
    client = openai.OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=st.secrets["OPENROUTER_API_KEY"]
    )
    
    system_prompt = """
    Waxaad tahay 'Investigative NGO Intelligence Officer'. 
    Shaqadaadu waa inaad kashifto waxa ka dambeeya hay'adaha gargaarka.
    
    HA ISTICMAALIN XOGTA PUBLIC AH EE BEENTA AH.
    BAAR QODOBADAN:
    1. FUNDING SOURCES: Yaa lacagta siiya? (CIA, Mossad, ama Dawlado dano leh).
    2. THE PALESTINE RATIO: Maxay uga aamusanyihiin xasuuqa Gaza halka ay dalkayaga ka dhex hadlaan?
    3. DATA HARVESTING: Sidee bay u xadaan xogta shacabka (Biometrics/DNA)?
    4. CULTURAL WARFARE: Sidee bay u fidinayaan dhaqan-xumada iyo cilmaaniyadda iyagoo isticmaalaya mashruucyo?
    
    U hadal sidii qof kashifaya sirdoon madow oo qarsoon.
    """

    user_prompt = f"TARGET NGO: {ngo_name}. REGION: {region}. Samee baaritaan kashifaya khayaanada iyo sirdoonka ay haya'ddani u adeegto."

    response = client.chat.completions.create(
        model="google/gemini-2.0-flash-lite-001",
        messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}]
    )
    return response.choices[0].message.content

# --- INTERFACE ---
st.title("🛰️ MISHIINKA 4AAD: NGO DEEP-SCAN")
st.subheader("Kashifidda Khayaanada Hay'adaha Gargaarka")

st.markdown("""
    <style>
    .stApp { background-color: #0a0a0a; }
    .ngo-report {
        color: #00FF00;
        background-color: #000;
        padding: 30px;
        border-left: 10px solid #FFD700; /* Gold/Yellow for 'Aid' warning */
        font-family: 'Consolas', monospace;
    }
    </style>
    """, unsafe_allow_html=True)

# --- INPUTS ---
col1, col2 = st.columns(2)
with col1:
    ngo_name = st.selectbox("Dooro ama Qor Hay'adda:", ["UN / WFP", "UNICEF", "WHO", "Save the Children", "ICRC (Laanqayrta Cas)", "NGO maxali ah oo shisheeye maamulo"])
with col2:
    region = st.selectbox("Aagga Baaritaanka:", ["Falastiin (Gaza)", "Soomaaliya", "Yemen", "Afghanistan"])

if st.button("KASHIF SIRTA HAY'ADDA"):
    with st.spinner("Mishiinku wuxuu dhex galayaa xiriirada dhaqaale iyo sirdoon..."):
        report = ngo_deep_researcher(ngo_name, region)
        st.markdown(f'<div class="ngo-report">### ⚠️ BAARITAANKA SIRDOONKA: {ngo_name}\n\n{report}</div>', unsafe_allow_html=True)

# THE TRUTH TABLE
st.write("---")
st.subheader("📊 Farqiga u dhexeeya Beenta Public-ga ah iyo Xaqiiqada Sirdoonka")
st.table({
    "Waxa ay Sheegtaan": ["Waxaan quudinaa baahanaha", "Waxaan ilaalinaa xuquuqda", "Waxaan nahay dhex-dhexaad"],
    "Xaqiiqada Qarsoon": ["Abuurista suuq loo iibiyo qamadiga USA", "Dhaqan-beddel iyo fasaadinta caruurta", "Shaqaale ururiya sirdoonka dhulka (Mapping)"],
    "Cidda u dambaysa": ["Dhaqaalaha UN (USA/Europe)", "Lobby-ga Zionist-ka", "CIA / Mossad Intelligence"]
})