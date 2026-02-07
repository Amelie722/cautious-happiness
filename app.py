import streamlit as st
import google.generativeai as genai
import os

# Set page configuration
st.set_page_config(
    page_title="English Grammar Tutor with Gemini",
    page_icon="🎓",
    layout="wide"
)

# Sidebar for API Key and Model Selection
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter your Gemini API Key", type="password")
    
    # Model selection - defaulted to the user's requested model
    # Adding a few options in case the specific preview one is not available or desired
    model_name = st.selectbox(
        "Select Gemini Model",
        ["gemini-3-flash-preview", "gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
    )
    
    st.markdown("---")
    st.markdown("""
    ### How to use:
    1. Enter your [Google AI Studio API Key](https://aistudio.google.com/).
    2. Type an English sentence in the main text area.
    3. Click 'Analyze Grammar' to get feedback.
    """)

# Main content
st.title("🎓 English Grammar Assistant")
st.markdown("Improve your English grammar with the power of Gemini AI.")

# Input area
user_input = st.text_area("Enter a sentence to check:", height=150, placeholder="e.g., She don't like apples.")

# Analyze button
if st.button("Analyze Grammar", type="primary"):
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar to proceed.")
    elif not user_input:
        st.warning("Please enter a sentence to analyze.")
    else:
        try:
            # Configure Gemini
            genai.configure(api_key=api_key)
            
            # Create the model
            model = genai.GenerativeModel(model_name)
            
            # Define the prompt
            system_prompt = """
            You are an expert English grammar tutor. Your task is to help the user improve their English.
            
            Analyze the following sentence:
            "{user_input}"
            
            Please provide your response in the following format:
            
            1.  **Corrected Sentence**: Provide the grammatically correct version.
            2.  **Explanation**: Explain the grammar rules that were violated in a simple, easy-to-understand way.
            3.  **Alternative**: If the original sentence was grammatically correct but unnatural, offer a more native-sounding alternative.
            4.  **Translation**: Provide a Korean translation of the corrected sentence.
            """
            
            # Generate response
            with st.spinner("Analyzing your sentence..."):
                response = model.generate_content(system_prompt.format(user_input=user_input))
                st.markdown("### 📝 Analysis Result")
                st.markdown(response.text)
                
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
