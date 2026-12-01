import streamlit as st
import hashlib
import secrets
import json
import os

# --- Block 1: Setup and Configuration ---
st.set_page_config(page_title="Computer Security Tasks", layout="wide")

STUDENT_NAME = "Rezk Youssef Resk Khallaf"
STUDENT_ID = "420230148"  # اكتب الـ ID بتاعك هنا
OTP_KEY_FILE = "otp_server_keys.json"


def caesar_shift(text, shift):
    result = ""
    shift = shift % 26
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def load_otp_keys():
    if not os.path.exists(OTP_KEY_FILE):
        return {}
    with open(OTP_KEY_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def save_otp_keys(keys):
    with open(OTP_KEY_FILE, "w", encoding="utf-8") as f:
        json.dump(keys, f)


# --- Block 2: Sidebar Navigation & Student Info ---
st.sidebar.title("Computer Security Tasks")
st.sidebar.write(f"Name: {STUDENT_NAME}")
st.sidebar.write(f"ID: {STUDENT_ID}")
st.sidebar.markdown("---")

task = st.sidebar.radio(
    "Select a Task",
    [
        "Task 1: Caesar Encryption",
        "Task 2: Caesar Decryption (Brute Force)",
        "Task 3: Hashing",
        "Task 4: One-Time Pad",
    ],
)

# --- Block 3: Task 1 - Caesar Cipher Encryption ---
if task == "Task 1: Caesar Encryption":
    st.header("Task 1: Caesar Cipher Encryption")
    st.write("Encrypt your plaintext using a shift key.")

    plaintext = st.text_input("Enter plaintext:")
    key = st.number_input("Enter shift key (0-25):", min_value=0, max_value=25, value=3, step=1)

    if st.button("Encrypt Text"):
        if plaintext:
            ciphertext = caesar_shift(plaintext, int(key))
            st.success("Encryption Completed.")
            st.write("Ciphertext Output:")
            st.code(ciphertext, language=None)
        else:
            st.warning("Please enter some text first.")

# --- Block 4: Task 2 - Caesar Cipher Decryption (Without Key) ---
elif task == "Task 2: Caesar Decryption (Brute Force)":
    st.header("Task 2: Caesar Cipher Decryption")
    st.write("Decrypt ciphertext without a key by displaying all 25 possible shifts.")

    ciphertext = st.text_input("Enter ciphertext:")

    if st.button("Show All 25 Possibilities"):
        if ciphertext:
            possibilities = []
            for k in range(1, 26):
                possibilities.append({
                    "Key": k,
                    "Possible Plaintext": caesar_shift(ciphertext, -k)
                })
            st.success("Decryption Completed.")
            st.table(possibilities)
        else:
            st.warning("Please enter ciphertext first.")

# --- Block 5: Task 3 - Hashing (MD5 & SHA) ---
elif task == "Task 3: Hashing":
    st.header("Task 3: Hashing Algorithm")
    st.write("Convert your plaintext into a fixed-length hash using MD5 or SHA.")

    plaintext = st.text_input("Enter text to hash:")
    hash_type = st.selectbox("Choose hash method:", ["MD5", "SHA-1", "SHA-256", "SHA-512"])

    if st.button("Generate Hash"):
        if plaintext:
            encoded_text = plaintext.encode("utf-8")
            if hash_type == "MD5":
                h = hashlib.md5(encoded_text)
            elif hash_type == "SHA-1":
                h = hashlib.sha1(encoded_text)
            elif hash_type == "SHA-256":
                h = hashlib.sha256(encoded_text)
            else:
                h = hashlib.sha512(encoded_text)

            digest = h.hexdigest()
            bit_size = len(h.digest()) * 8

            st.success("Process Completed.")
            st.write(f"Hash Output ({hash_type} - {bit_size} bits):")
            st.code(digest, language=None)
        else:
            st.warning("Please enter some text first.")

# --- Block 6: Task 4 - One-Time Pad (OTP) ---
elif task == "Task 4: One-Time Pad":
    st.header("Task 4: One-Time Pad (OTP)")
    st.write("Encrypt and decrypt messages using a random key stored on the server.")

    mode = st.radio("Select Mode:", ["Encrypt", "Decrypt"], horizontal=True)

    if mode == "Encrypt":
        plain_m = st.text_input("Enter plaintext (m):")
        if st.button("Encrypt Message"):
            if plain_m:
                m_bytes = plain_m.encode("utf-8")
                key_bytes = secrets.token_bytes(len(m_bytes))
                c_bytes = bytes(m ^ k for m, k in zip(m_bytes, key_bytes))
                c_hex = c_bytes.hex()

                keys = load_otp_keys()
                keys[c_hex] = key_bytes.hex()
                save_otp_keys(keys)

                st.success("Message encrypted. Random key saved on server.")
                st.write("Ciphertext (c):")
                st.code(c_hex, language=None)
            else:
                st.warning("Please enter plaintext first.")

    else:
        cipher_c = st.text_input("Enter ciphertext (c):")
        if st.button("Decrypt Message"):
            if cipher_c:
                keys = load_otp_keys()
                key_hex = keys.get(cipher_c.strip())

                if key_hex:
                    try:
                        c_bytes = bytes.fromhex(cipher_c.strip())
                        key_bytes = bytes.fromhex(key_hex)
                        m_bytes = bytes(c ^ k for c, k in zip(c_bytes, key_bytes))
                        decrypted_m = m_bytes.decode("utf-8")

                        st.success("Decryption Completed.")
                        st.write("Plaintext (m):")
                        st.code(decrypted_m, language=None)
                    except ValueError:
                        st.error("Invalid ciphertext format.")
                else:
                    st.error("Key not found on server for this ciphertext.")
            else:
                st.warning("Please enter ciphertext first.")
