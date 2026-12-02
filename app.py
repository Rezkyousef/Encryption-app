import streamlit as st
import hashlib
import secrets
import random
import json
import os
import math

# --- Block 1: Setup and Configuration ---
st.set_page_config(page_title="Computer Security Tasks", layout="wide")

STUDENT_NAME = "Rezk Youssef Rezk Khallaf (420230148) - Ibrahim Hasan Abdullah Hasan (420230088)"
STUDENT_ID = "" 
OTP_KEY_FILE = "otp_server_keys.json"

# Initialize session state variables
if "score" not in st.session_state:
    st.session_state.score = 0
if "target_key" not in st.session_state:
    st.session_state.target_key = random.randint(1, 25)
if "rsa_keys" not in st.session_state:
    st.session_state.rsa_keys = None
if "rsa_ciphertext" not in st.session_state:
    st.session_state.rsa_ciphertext = ""


# --- Helper Functions ---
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


def is_prime(n, k=10):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n == p:
            return True
        if n % p == 0:
            return False
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def generate_prime(bits=128):
    while True:
        candidate = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(candidate):
            return candidate


def generate_rsa_keys(bits=128):
    e = 65537
    while True:
        p = generate_prime(bits)
        q = generate_prime(bits)
        if p == q:
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) == 1:
            n = p * q
            d = pow(e, -1, phi)
            return {"public": (e, n), "private": (d, n)}


def rsa_encrypt(message, public_key):
    e, n = public_key
    data = message.encode("utf-8")
    chunk_size = 16
    encrypted_blocks = []
    for i in range(0, len(data), chunk_size):
        chunk = data[i : i + chunk_size]
        m_int = int.from_bytes(chunk, "big")
        c_int = pow(m_int, e, n)
        encrypted_blocks.append(hex(c_int)[2:])
    return ":".join(encrypted_blocks)


def rsa_decrypt(ciphertext, private_key):
    d, n = private_key
    blocks = ciphertext.strip().split(":")
    decrypted_bytes = bytearray()
    for block in blocks:
        c_int = int(block, 16)
        m_int = pow(c_int, d, n)
        length = (m_int.bit_length() + 7) // 8
        decrypted_bytes.extend(m_int.to_bytes(max(1, length), "big"))
    return decrypted_bytes.decode("utf-8")
STUDENT1_NAME = "Rezk Youssef Rezk Khallaf" 
STUDENT2_NAME = "Ibrahim Hasan Abdullah Hasan" 
STUDENT1_ID = 420230148
STUDENT2_ID = 420230088
STUDENT3_NAME = "Belal Wael AbdelAty" 
STUDENT3_ID = 420230124



# --- Block 2: Sidebar Navigation & Student Info ---
st.sidebar.title("Computer Security Tasks")
st.sidebar.write(f"Name: {STUDENT1_NAME}")
st.sidebar.write(f"ID: {STUDENT1_ID}")
st.sidebar.write(f"Name: {STUDENT2_NAME}")
st.sidebar.write(f"ID: {STUDENT2_ID}")
st.sidebar.write(f"Name: {STUDENT3_NAME}")
st.sidebar.write(f"ID: {STUDENT3_ID}")
st.sidebar.markdown("---")

task = st.sidebar.radio(
    "Select a Task",
    [
        "Task 1: Caesar Encryption",
        "Task 2: Caesar Decryption (Brute Force)",
        "Task 3: Hashing",
        "Task 4: One-Time Pad",
        "Task 5: RSA Communication",
        "Game: Test Yourself",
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

# --- Block 7: Task 5 - RSA Two-App Communication ---
elif task == "Task 5: RSA Communication":
    st.header("Task 5: RSA Communication Between Two Applications")
    st.write("App B generates a Public/Private key pair. App A encrypts a message using App B's Public Key, and only App B can decrypt it using its Private Key.")

    if st.session_state.rsa_keys is None:
        st.session_state.rsa_keys = generate_rsa_keys()

    col_a, col_b = st.columns(2)

    with col_b:
        st.subheader("App B (Receiver)")
        if st.button("Generate New Key Pair"):
            st.session_state.rsa_keys = generate_rsa_keys()
            st.session_state.rsa_ciphertext = ""
            st.success("New RSA key pair generated.")

        e, n = st.session_state.rsa_keys["public"]
        d, _ = st.session_state.rsa_keys["private"]

        st.write("Public Key (Shared with App A):")
        st.code(f"e = {e}\nn = {n}", language=None)

        st.write("Private Key (Kept secret on App B):")
        st.code(f"d = {d}", language=None)

        st.markdown("---")
        received_cipher = st.text_area(
            "Received Ciphertext from App A:",
            value=st.session_state.rsa_ciphertext,
            height=100,
        )

        if st.button("Decrypt with Private Key"):
            if received_cipher:
                try:
                    decrypted_msg = rsa_decrypt(received_cipher, st.session_state.rsa_keys["private"])
                    st.success("Decryption Completed.")
                    st.write("Decrypted Message:")
                    st.code(decrypted_msg, language=None)
                except Exception:
                    st.error("Decryption failed. Ciphertext does not match the current Private Key.")
            else:
                st.warning("No ciphertext received yet.")

    with col_a:
        st.subheader("App A (Sender)")
        st.write("Uses App B's Public Key to encrypt messages before sending.")
        message_to_send = st.text_area("Enter message to send to App B:", height=120)

        if st.button("Encrypt and Send to App B"):
            if message_to_send:
                cipher = rsa_encrypt(message_to_send, st.session_state.rsa_keys["public"])
                st.session_state.rsa_ciphertext = cipher
                st.success("Message encrypted with App B's Public Key and sent.")
                st.write("Sent Ciphertext:")
                st.code(cipher, language=None)
                st.rerun()
            else:
                st.warning("Please enter a message first.")

# --- Block 8: Game - Test Yourself ---
elif task == "Game: Test Yourself":
    st.header("Test Yourself: Guess the Key")
    st.write("Your text will be encrypted with a random key between 1 and 25. Try to guess it.")

    st.subheader(f"Current Score: {st.session_state.score}")

    test_plaintext = st.text_input("Enter plaintext for the test:")

    if st.button("Generate Test Ciphertext"):
        if test_plaintext:
            st.session_state.current_ciphertext = caesar_shift(
                test_plaintext, st.session_state.target_key
            )
        else:
            st.warning("Please enter some text first.")

    if "current_ciphertext" in st.session_state:
        st.write("Ciphertext Output:")
        st.code(st.session_state.current_ciphertext, language=None)

        user_guess = st.number_input("Guess the key (1-25):", min_value=1, max_value=25, step=1)

        if st.button("Submit Guess"):
            if user_guess == st.session_state.target_key:
                st.success("Correct. You earned a point.")
                st.session_state.score += 1
                st.session_state.target_key = random.randint(1, 25)
                del st.session_state.current_ciphertext
            else:
                st.error("Incorrect. You lost a point. Try again.")
                st.session_state.score -= 1
