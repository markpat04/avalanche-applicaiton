# import packages
import streamlit as st
import pandas as pd
import re
import os
import matplotlib.pyplot as plt

# Helper function to clean text
def clean_text(text):
    text = text.lower().strip()
    text = re.sub(r'[^\w\s]', '', text)
    return text

# Helper function to get dataset path
def get_dataset_path():
    # Get the current script directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Construct the path to the CSV file
    csv_path = os.path.join(current_dir,"data", "customer_reviews.csv")
    return csv_path

st.title("Hello, GenAI")
st.write("This is my first streamlit")

# Layouts two button sid by side
col1, col2 = st.columns(2)

with col1:
    if st.button("📥 Ingest Dataset"):
        try:
            csv_path = get_dataset_path()
            # df ไม่สามารถ save ใน df variables ได้ streamlit รันโค้ดจากบนลงล่าง ถ้ากดปุ่มทุกตัวแปรจะหายไปยกเว้นว่าจะเก็บค่าไว้ = session state
            # session_state ทำให้จำได้ ถ้ารันอีกรอบ นำข้อมูลมาใช้อีกรอบโดยไม่ต้องประมวลผลใหม่
            st.session_state["df"] = pd.read_csv(csv_path)
            st.success("Dataset loaded successfully!")
        except FileNotFoundError:
            st.error("Dataset not found. Please check the file path.")

with col2:
    if st.button("🧹 Parse Reviews"):
        if "df" in st.session_state:
            st.session_state["df"]["CLEANED_SUMMARY"] = st.session_state["df"]["SUMMARY"].apply(clean_text)
            st.success("Reviews parsed and cleaned!")
        else:
            st.warning("Please ingest the dataset first.")

# Display the dataset if it exists
if "df" in st.session_state: # Check ว่ามี Dataset มั้ย
    # Product filter dropdown
    st.subheader("🔍 Filter by Product")
    product = st.selectbox("Choose a product", ["All Products"] + list(st.session_state["df"]["PRODUCT"].unique()))
    st.subheader(f"📁 Reviews for {product}")

    if product != "All Products":
        filtered_df = st.session_state["df"][st.session_state["df"]["PRODUCT"] == product]
    else:
        filtered_df = st.session_state["df"]
    st.dataframe(filtered_df)

    # Sentiment score distribution histogram
    st.subheader(f"Sentiment Score Distribution for {product}")
    # Create matplotlib histogram
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(filtered_df["SENTIMENT_SCORE"], bins=10, edgecolor='black', alpha=0.7)
    ax.set_xlabel('Sentiment Score')
    ax.set_ylabel('Frequency')
    ax.set_title('Distribution of Sentiment Scores')
    st.pyplot(fig)







#@st.cache_data
#def get_response (user_prompt, temperture)
    #response = client.chat.completions.create(
        #model="gpt-4o",
        # messages=[
            #{
                #"role": "user",
                #"content": "user_prompt"
            #}
            #],
            #temperature = temperature, # Random 
            # max_output_tokens = 100 # Limit response length
        #)
    #return response


# Load environment variables from .env file
#load_dotenv()

# Initialize OpenAI client
# client = openai.OpenAI()



#user_prompt = st.text_input("Enter your prompt", "Explain AI")

# Add a slider for temperature
#temperature = st.slider(
    #"Model Temperature",
    #min_value = 0,
    #max_value = 1,
    #value = 0.7,
    #step = 0.01,
   # help = "Control randomness"
#)

#with st.spinner("AI is woking..."):
    #response = get_response (user_prompt, temperture)
    
#st.print(response.choices[0].message.content)