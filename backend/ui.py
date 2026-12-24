import streamlit as st
import requests
import pandas as pd
from io import BytesIO

# Page settings
st.set_page_config(
    page_title="AI Invoice Parser",
    page_icon="📄",
    layout="centered"
)

# Styling
st.markdown("""
<style>
    .block-container {
        max-width: 800px;
        padding-top: 3rem;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 10px;
    }

    div.stDownloadButton > button {
        width: 100%;
        border-radius: 10px;
        background-color: #16a34a;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("📄 AI Invoice Parser")
st.caption("Extract invoice details using AI and download them as Excel.")

st.info("🔍 OCR Powered  |  🤖 Qwen2.5  |  📊 Excel Export")

st.divider()

# Upload
st.subheader("📁 Upload Invoice")

uploadFile = st.file_uploader(
    "Choose an image or PDF",
    type=["jpg", "jpeg", "png", "pdf"]
)

if uploadFile:
    st.success(f"✅ Uploaded: {uploadFile.name}")

    # Extract button
    if st.button("✨ Extract Invoice Data", type="primary"):

        with st.spinner("Processing your invoice..."):

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/upload",
                    files={
                        "file": (
                            uploadFile.name,
                            uploadFile.getvalue(),
                            uploadFile.type
                        )
                    }
                )

                if response.status_code == 200 and response.content:
                    st.session_state["excel"] = response.content
                    st.session_state["filename"] = uploadFile.name
                else:
                    st.error("Failed to process invoice.")

            except requests.exceptions.ConnectionError:
                st.error("FastAPI server is not running.")

    # Results
    if (
        "excel" in st.session_state
        and st.session_state["filename"] == uploadFile.name
    ):

        st.divider()
        st.subheader("📊 Extracted Results")

        df = pd.read_excel(BytesIO(st.session_state["excel"]))

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.success("✅ Invoice processed successfully!")

        st.download_button(
            "⬇️ Download Excel",
            data=st.session_state["excel"],
            file_name="invoice_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            type="primary"
        )

st.divider()
st.caption("Built with ❤️ using Python, FastAPI, Streamlit & Ollama")