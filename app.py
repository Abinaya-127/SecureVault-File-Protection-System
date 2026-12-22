import streamlit as st
import hashlib
from cryptography.fernet import Fernet, InvalidToken

st.set_page_config(
    page_title="SecureVault | Cybersecurity",
    page_icon="🔐",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #081321, #101f35);
    color: #eaf2ff;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #f4f8ff !important;
}

p, label, span {
    color: #c5d2e5;
}

.hero {
    background: linear-gradient(120deg, #142b49, #102039);
    border: 1px solid #294667;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero-title {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
}

.hero-subtitle {
    color: #a9c4e8;
    font-size: 15px;
    margin-top: 8px;
}

.feature-card {
    background: #14253c;
    border: 1px solid #294565;
    border-radius: 14px;
    padding: 19px;
    min-height: 125px;
    margin-bottom: 12px;
}

.feature-icon {
    font-size: 25px;
}

.feature-title {
    color: #ffffff;
    font-size: 17px;
    font-weight: 700;
    margin-top: 8px;
}

.feature-description {
    color: #a9bbd2;
    font-size: 13px;
    margin-top: 5px;
}

.stButton > button {
    background: #2475d0;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    min-height: 42px;
}

.stButton > button:hover {
    background: #398de8;
    color: white;
}

.stDownloadButton > button {
    background: #173d60;
    color: white;
    border: 1px solid #3976a9;
    border-radius: 9px;
}

section[data-testid="stFileUploader"] {
    background: #13243a;
    border: 1px dashed #47749e;
    border-radius: 12px;
    padding: 12px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background: #102039;
    padding: 10px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #c5d2e5;
    border-radius: 8px;
}

.footer {
    text-align: center;
    color: #8299b6;
    font-size: 13px;
    padding: 25px 0 5px 0;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <div class="hero-title">🔐 SecureVault</div>
    <div class="hero-subtitle">
        ADVANCED FILE PROTECTION & INTEGRITY PLATFORM
    </div>
    <br>
    <div style="color:#e1ebf8;font-size:17px;">
        Protect your files. Encrypt your data. Verify your security.
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------- FEATURE CARDS ----------------

col1, col2, col3, col4 = st.columns(4)

features = [
    ("🔒", "AES-based Encryption", "Protect files using Fernet encryption."),
    ("🔓", "Secure Decryption", "Restore encrypted files using their key."),
    ("#️⃣", "SHA-256 Hashing", "Generate unique file fingerprints."),
    ("🛡️", "Integrity Verification", "Detect unexpected file modifications.")
]

for col, feature in zip([col1, col2, col3, col4], features):
    with col:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{feature[0]}</div>
            <div class="feature-title">{feature[1]}</div>
            <div class="feature-description">{feature[2]}</div>
        </div>
        """, unsafe_allow_html=True)


st.divider()

st.subheader("Security Workspace")
st.caption("Choose a security operation to get started.")


# ---------------- TABS ----------------

tab1, tab2, tab3 = st.tabs([
    "🔒 Encrypt File",
    "🔓 Decrypt File",
    "🛡️ SHA-256 & Integrity"
])


# ---------------- ENCRYPTION ----------------

with tab1:
    st.subheader("File Encryption")
    st.write("Upload a file to encrypt it securely.")

    encrypt_file = st.file_uploader(
        "Select the original file",
        key="encrypt_upload"
    )

    if encrypt_file:
        st.success(f"Selected: {encrypt_file.name}")

        if st.button("🔒 Encrypt Now", key="encrypt_button"):
            try:
                key = Fernet.generate_key()
                cipher = Fernet(key)
                encrypted = cipher.encrypt(encrypt_file.getvalue())

                st.session_state["encrypted_result"] = encrypted
                st.session_state["encryption_key"] = key
                st.session_state["encrypted_name"] = (
                    encrypt_file.name + ".encrypted"
                )

                st.success("File encrypted successfully!")

            except Exception as error:
                st.error(f"Encryption failed: {error}")

    if "encrypted_result" in st.session_state:
        st.download_button(
            "⬇ Download Encrypted File",
            data=st.session_state["encrypted_result"],
            file_name=st.session_state["encrypted_name"],
            key="encrypted_download"
        )

        st.download_button(
            "🔑 Download Secret Encryption Key",
            data=st.session_state["encryption_key"],
            file_name="secret.key",
            key="key_download"
        )

        st.warning(
            "Keep your encryption key private. Without it, "
            "you cannot decrypt your file."
        )


# ---------------- DECRYPTION ----------------

with tab2:
    st.subheader("File Decryption")
    st.write("Upload your encrypted file and its matching key.")

    encrypted_upload = st.file_uploader(
        "Upload encrypted file",
        key="decrypt_upload"
    )

    key_upload = st.file_uploader(
        "Upload secret.key",
        type=["key"],
        key="decrypt_key"
    )

    if st.button("🔓 Decrypt Now", key="decrypt_button"):

        if encrypted_upload is None or key_upload is None:
            st.warning("Upload both the encrypted file and its key.")

        else:
            try:
                cipher = Fernet(key_upload.getvalue())
                decrypted = cipher.decrypt(encrypted_upload.getvalue())

                original_name = encrypted_upload.name.removesuffix(
                    ".encrypted"
                )

                st.session_state["decrypted_result"] = decrypted
                st.session_state["decrypted_name"] = original_name

                st.success("File decrypted successfully!")

            except (InvalidToken, ValueError):
                st.error(
                    "Decryption failed. Check the file and encryption key."
                )

            except Exception as error:
                st.error(f"Error: {error}")

    if "decrypted_result" in st.session_state:
        st.download_button(
            "⬇ Download Decrypted File",
            data=st.session_state["decrypted_result"],
            file_name=st.session_state["decrypted_name"],
            key="decrypted_download"
        )


# ---------------- HASHING & INTEGRITY ----------------

with tab3:
    st.subheader("SHA-256 File Hashing")
    st.write("Generate a SHA-256 hash to identify your file.")

    hash_upload = st.file_uploader(
        "Upload a file for hashing",
        key="hash_upload"
    )

    if hash_upload:
        file_data = hash_upload.getvalue()

        hash_value = hashlib.sha256(file_data).hexdigest()

        st.success("SHA-256 hash generated successfully!")

        st.caption("Your file's SHA-256 fingerprint:")
        st.code(hash_value)

        st.download_button(
            "⬇ Download SHA-256 Hash",
            data=hash_value,
            file_name=hash_upload.name + ".sha256",
            key="hash_download"
        )

        st.divider()

        st.subheader("File Integrity Verification")

        expected_hash = st.text_input(
            "Enter the original SHA-256 hash"
        )

        if st.button("🛡️ Verify File Integrity", key="verify_button"):

            if not expected_hash.strip():
                st.warning("Please enter the original SHA-256 hash.")

            elif hash_value.lower() == expected_hash.strip().lower():
                st.success(
                    "File integrity verified! No changes detected."
                )

            else:
                st.error(
                    "WARNING! File has been modified."
                )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    🔐 SecureVault | Secure File Protection System
    <br>
    Built with Python, Streamlit and Cryptography
</div>
""", unsafe_allow_html=True)