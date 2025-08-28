import streamlit as st
import pandas as pd
from matcher import match_resources
from data import associates, projects

st.set_page_config(page_title="AI Resource Allocation Demo", layout="wide")
st.title("🤖 AI-Driven Resource Allocation Demo")

# -------------------------------
# Show associate pool
# -------------------------------
st.header("👩‍💻 Available Associates")
df_assoc = pd.DataFrame(associates)
st.dataframe(df_assoc)

# -------------------------------
# Show project pool
# -------------------------------
st.header("📂 Available Projects")
df_proj = pd.DataFrame(projects)
st.dataframe(df_proj)

# -------------------------------
# Run matching
# -------------------------------
if st.button("🚀 Run AI Matching"):
    results = match_resources(associates, projects)

    for project, matches in results.items():
        st.subheader(f"📌 Project: {project}")

        # Create a DataFrame for better tabular display
        df = pd.DataFrame(matches, columns=["Associate", "Fit %", "Explanation"])

        # Color coding based on Fit %
        def highlight_fit(val):
            if isinstance(val, (int, float)):
                if val >= 80:
                    color = "lightgreen"
                elif val >= 50:
                    color = "khaki"
                else:
                    color = "lightcoral"
                return f"background-color: {color}"
            return ""

        st.dataframe(df.style.applymap(highlight_fit, subset=["Fit %"]).format({"Fit %": "{:.1f}"}))

        # Show top recommendation clearly
        top = df.iloc[0]
        st.markdown(
            f"✅ **Top Recommendation:** {top['Associate']} ({top['Fit %']}% match) — {top['Explanation']}"
        )
        st.markdown("---")