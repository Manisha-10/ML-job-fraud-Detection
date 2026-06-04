import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import re
import validators
import urllib3
from data import job_data

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Create DataFrame from imported data
df = pd.DataFrame(job_data)

# Train a simple ML model
model = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english")),
    ("clf", LogisticRegression())
])
model.fit(df["text"], df["label"])

# HTTP request headers
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# Validate URL format
def is_valid_url(url):
    return validators.url(url) is True

def normalize_url(url):
    """Normalize the URL by adding https:// if no protocol is specified"""
    if not url.startswith(('http://', 'https://')):
        return 'https://' + url
    return url

# Check if URL is a valid job posting
def is_valid_job_url(url):
    try:
        url = normalize_url(url)
        if not validators.url(url):
            return False, "❌ Invalid URL format. Please enter a valid URL", None

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Connection": "keep-alive",
        }

        res = requests.get(url, headers=headers, timeout=5, verify=False, allow_redirects=True)

        if res.status_code == 200:
            soup = BeautifulSoup(res.text, "html.parser")
            text = soup.get_text(separator=' ', strip=True).lower()
            keywords = ["job", "careers", "apply", "recruit", "position", "hiring", "description", "responsibilities", "qualifications"]
            if any(word in text for word in keywords):
                return True, "✅ URL is reachable and job-related", soup
            else:
                return False, "⚠ URL reachable but doesn't look like a job page", soup
        elif res.status_code == 404:
            return False, "❌ Page not found (404). Please check if the URL is correct", None
        elif res.status_code == 403:
            return False, "❌ Access forbidden (403). The website is blocking our request", None
        elif res.status_code == 401:
            return False, "❌ Authentication required (401). This page requires login", None
        elif res.status_code == 500:
            return False, "❌ Server error (500). The website is having issues", None
        elif res.status_code == 503:
            return False, "❌ Service unavailable (503). The website is temporarily down", None
        else:
            return False, f"❌ URL returned status code: {res.status_code}. Please check the URL", None

    except requests.exceptions.SSLError:
        try:
            res = requests.get(url, headers=headers, timeout=5, verify=False, allow_redirects=True)
            if res.status_code == 200:
                soup = BeautifulSoup(res.text, "html.parser")
                text = soup.get_text(separator=' ', strip=True).lower()
                keywords = ["job", "careers", "apply", "recruit", "position", "hiring", "description", "responsibilities", "qualifications"]
                if any(word in text for word in keywords):
                    return True, "✅ URL is reachable and job-related (SSL verification disabled)", soup
                else:
                    return False, "⚠ URL reachable but doesn't look like a job page", soup
            else:
                return False, f"❌ URL returned status code: {res.status_code}. Please check the URL", None
        except Exception as e:
            return False, f"❌ Error accessing URL (SSL error): {str(e)}", None

    except requests.exceptions.Timeout:
        return False, "❌ URL request timed out. The website is taking too long to respond", None
    except requests.exceptions.ConnectionError:
        return False, "❌ Could not connect to the URL. Please check your internet connection or the URL", None
    except requests.exceptions.TooManyRedirects:
        return False, "❌ Too many redirects. The URL is causing an infinite redirect loop", None
    except requests.exceptions.RequestException as e:
        return False, f"❌ Error fetching URL: {str(e)}", None

# Extract text and check for remote/benefits
def extract_job_text(soup):
    job_text_parts = []
    selectors = [
        {"tag": "div", "class": "jobDescriptionText"},
        {"tag": "div", "class": "description"},
        {"tag": "section", "class": "job-desc"},
        {"tag": "div", "id": "jobDetails"},
        {"tag": "meta", "attr": "description"},
    ]
    for sel in selectors:
        if "attr" in sel:
            tag = soup.find(sel["tag"], attrs={"name": sel["attr"]})
            if tag and tag.get("content"):
                job_text_parts.append(tag["content"])
        else:
            tag = soup.find(sel["tag"], class_=sel.get("class"), id=sel.get("id"))
            if tag:
                job_text_parts.append(tag.get_text(strip=True))
    if not job_text_parts:
        all_text = soup.find_all(["p", "div", "span"])
        job_text_parts = [el.get_text(strip=True) for el in all_text]
    final_text = " ".join(job_text_parts).strip()
    remote_keywords = ["remote", "work from home", "hybrid", "telecommute"]
    benefits_keywords = ["insurance", "healthcare", "401k", "benefits", "paid leave", "pension"]
    is_remote = any(keyword in final_text.lower() for keyword in remote_keywords)
    has_benefits = any(keyword in final_text.lower() for keyword in benefits_keywords)
    return final_text[:3000], is_remote, has_benefits

# Streamlit config
st.set_page_config(page_title="Fake Job Detector", layout="centered")

# Session state initialization
if "page" not in st.session_state:
    st.session_state.page = "user_details"
if "user_data" not in st.session_state:
    st.session_state.user_data = {}

# Page 1: User details
if st.session_state.page == "user_details":
    st.title("👤 User Details")
    st.markdown("Please enter your details to proceed with the job URL analysis.")
    with st.form("user_form"):
        name = st.text_input("Name", placeholder="Enter your full name")
        email = st.text_input("Email", placeholder="Enter your email")
        submitted = st.form_submit_button("Proceed")
        if submitted:
            if not name or not email:
                st.error("Please fill in all fields.")
            elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                st.error("Please enter a valid email address.")
            else:
                st.session_state.user_data = {"name": name, "email": email}
                st.session_state.page = "job_analysis"
                st.rerun()

# Page 2: Job analysis
elif st.session_state.page == "job_analysis":
    st.title("🕵‍♂ Fake Job Detector")
    st.markdown(f"Welcome, {st.session_state.user_data['name']}! Enter a job URL to analyze.")
    st.markdown("""
This tool checks if a job URL is:
1. Reachable and job-related  
2. Real or fake using ML  
3. Remote/hybrid and benefits info
    """)

    url = st.text_input("🔗 Enter Job URL", placeholder="https://example.com/job")
    if st.button("Analyze Job"):
        if not is_valid_url(url):
            st.warning("Please enter a valid URL.")
        else:
            with st.spinner("Analyzing URL..."):
                valid, message, soup = is_valid_job_url(url)
                st.info(message)
                if valid and soup:
                    job_text, is_remote, has_benefits = extract_job_text(soup)
                    if len(job_text) < 50:
                        st.warning("⚠ Not enough content extracted.")
                    else:
                        prediction = model.predict([job_text])[0]
                        prob = model.predict_proba([job_text])[0][prediction]
                        if prediction == 1:
                            st.error(f"🚩 Fake job post with {prob*100:.2f}% confidence.")
                        else:
                            st.success(f"✅ Genuine job post with {prob*100:.2f}% confidence.")
                        st.markdown("### Additional Details")
                        st.write(f"*Work Type*: {'Remote/Hybrid' if is_remote else 'On-site'}")
                        st.write(f"*Benefits Offered*: {'Yes' if has_benefits else 'No'}")
