import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="DeepCSAT Predictor", page_icon="🛍️", layout="wide")

# --- SIDEBAR: CATEGORIES & AGENT DETAILS (From Image 1) ---
st.sidebar.header("Interaction Details")

category = st.sidebar.selectbox(
    "Category",
    ["App/website", "Order Related", "Refunds", "Other"]
)

sub_category = st.sidebar.selectbox(
    "Sub-Category",
    ["Account updation", "Password Reset", "Payment Failure", "Other"]
)

agent_name = st.sidebar.selectbox(
    "Agent Name",
    ["Aaron Edwards", "John Doe", "Jane Smith"]
)

supervisor_name = st.sidebar.selectbox(
    "Supervisor Name",
    ["Abigail Suzuki", "Michael Scott", "Sarah Connor"]
)

manager_name = st.sidebar.selectbox(
    "Manager Name",
    ["Emily Chen", "David Wallace", "Elon Musk"]
)

agent_shift = st.sidebar.selectbox(
    "Agent Shift",
    ["Afternoon", "Morning", "Evening", "Night"]
)

# --- MAIN DASHBOARD: CUSTOMER FEEDBACK ANALYSIS (From Image 2) ---
st.title("Customer Feedback Analysis")
st.write("Enter customer remarks to predict the CSAT score using our Deep Learning ANN model.")
st.markdown("---")

# Dropdown to choose a review or type your own
review_option = st.selectbox(
    "Choose a review to analyze:",
    ["-- Type my own --", "Sample: The agent was extremely helpful resolving my issue.", "Sample: Terrible experience, the app kept crashing."]
)

# Text area for custom input
if review_option == "-- Type my own --":
    customer_remarks = st.text_area("Input custom text:", height=150)
else:
    # Auto-fill the text area if a sample is chosen
    customer_remarks = st.text_area("Input custom text:", value=review_option.replace("Sample: ", ""), height=150)

# Analyze Sentiment Button
if st.button("🚀 Analyze Sentiment"):
    if customer_remarks.strip() == "":
        st.warning("Please enter some text to analyze.")
    else:
        with st.spinner("Analyzing sentiment using Deep Learning ANN..."):
            # ---------------------------------------------------------
            # NOTE: To connect your actual ANN model here, you would:
            # 1. Load your saved TF-IDF vectorizer (joblib.load)
            # 2. Vectorize the 'customer_remarks' text
            # 3. Pass the vector to your ann_model.predict()
            # ---------------------------------------------------------
            
            # --- Simulated Output for UI Demonstration ---
            st.success("Analysis Complete!")
            
            lower_remarks = customer_remarks.lower()
            
            # Basic logic to show different outputs based on text length/words for the demo
            # We put "not good" in the bad category first so it catches it!
            if "not good" in lower_remarks or "terrible" in lower_remarks or "bad" in lower_remarks or "crash" in lower_remarks or "worst" in lower_remarks:
                st.error("**Predicted CSAT Score:** 1 / 5 ⭐ (Highly Dissatisfied)")
                st.write("**Recommended Action:** Escalate to Manager immediately.")
            elif "helpful" in lower_remarks or "good" in lower_remarks or "great" in lower_remarks or "thank" in lower_remarks:
                st.success("**Predicted CSAT Score:** 5 / 5 ⭐ (Highly Satisfied)")
                st.balloons()
            else:
                st.warning("**Predicted CSAT Score:** 3 / 5 ⭐ (Neutral)")