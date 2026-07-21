import streamlit as st

# 1. Configure the Browser App Window Page
st.set_page_config(page_title="My Python Web Browser", layout="wide")
st.title("🌐 Custom Python Web Browser")

# 2. Setup the Top Navigation Bar Controls
col1, col2 = st.columns([8, 1])

with col1:
    # URL input text field
    target_url = st.text_input("Enter URL bar", value="https://wikipedia.org", label_visibility="collapsed")

with col2:
    # Navigation triggers
    go_button = st.button("Go ➡️", use_container_width=True)

st.markdown("---")

# 3. Clean up the URL input syntax automatically
if not target_url.startswith("http://") and not target_url.startswith("https://"):
    target_url = "https://" + target_url

# 4. Render the targeted webpage inside the viewport
st.write(f"Browsing: `{target_url}`")
st.iframe(target_url, height=800, scrolling=True)
