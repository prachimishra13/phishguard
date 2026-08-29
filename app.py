import streamlit as st
from urllib.parse import urlparse
import re

st.set_page_config(
    page_title="PhishGuard",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ PhishGuard")
st.subheader("AI-Based Phishing URL Detection System")

st.write(
    "Enter a URL below to analyze whether it shows characteristics "
    "commonly associated with phishing websites."
)

url = st.text_input(
    "Enter URL",
    placeholder="https://example.com"
)


def extract_features(url):
    parsed = urlparse(url)

    features = {
        "url_length": len(url),
        "has_ip": bool(re.search(r"https?://(\d{1,3}\.){3}\d{1,3}", url)),
        "has_at": "@" in url,
        "has_dash": "-" in parsed.netloc,
        "num_dots": url.count("."),
        "num_special_chars": len(re.findall(r"[@\-_.?=&%]", url)),
        "uses_https": parsed.scheme == "https",
        "num_subdomains": max(0, len(parsed.netloc.split(".")) - 2)
    }

    return features


if st.button("🔍 Analyze URL"):

    if not url:
        st.warning("Please enter a URL.")

    else:
        features = extract_features(url)

        suspicious_score = 0

        if features["url_length"] > 75:
            suspicious_score += 1

        if features["has_ip"]:
            suspicious_score += 2

        if features["has_at"]:
            suspicious_score += 2

        if features["has_dash"]:
            suspicious_score += 1

        if features["num_dots"] > 3:
            suspicious_score += 1

        if features["num_special_chars"] > 8:
            suspicious_score += 1

        if not features["uses_https"]:
            suspicious_score += 1

        if features["num_subdomains"] > 2:
            suspicious_score += 1

        st.divider()

        if suspicious_score >= 4:
            st.error("🚨 Potential Phishing URL")
            st.write(
                f"The URL has several suspicious characteristics. "
                f"Risk score: {suspicious_score}/10"
            )
        else:
            st.success("✅ Likely Legitimate URL")
            st.write(
                f"The URL has relatively few suspicious characteristics. "
                f"Risk score: {suspicious_score}/10"
            )

        st.subheader("🔎 URL Features")

        for feature, value in features.items():
            st.write(f"**{feature.replace('_', ' ').title()}:** {value}")
