"""
Humanizer Web App with Streamlit
"""

import streamlit as st
import pandas as pd
from tools.research_paper_humanizer import humanize_research_paper
from tools.comprehensive_humanizer import comprehensive_humanize
from tools.ultimate_humanizer import ultimate_humanize
from tools.advanced_zero_plagiarism import apply_zero_plagiarism

# Page config
st.set_page_config(
    page_title="AI Text Humanizer",
    page_icon="",
    layout="wide"
)

# Title
st.title("AI Text Humanizer")
st.markdown("Transform AI-generated text to sound more human and reduce plagiarism")

# Sidebar options
st.sidebar.header("Settings")

humanizer_type = st.sidebar.selectbox(
    "Humanizer Type",
    ["Research Paper", "Comprehensive", "Ultimate", "Advanced Zero Plagiarism"]
)

intensity = st.sidebar.slider("Intensity (passes)", 1, 5, 2)

# Main input
st.subheader("Input Text")
input_text = st.text_area("Enter text to humanize:", height=200)

# Process button
if st.button("Humanize Text", type="primary"):
    if input_text.strip():
        with st.spinner("Humanizing text..."):
            # Select humanizer
            if humanizer_type == "Research Paper":
                output = humanize_research_paper(input_text, passes=intensity)
            elif humanizer_type == "Comprehensive":
                output = comprehensive_humanize(input_text, passes=intensity)
            elif humanizer_type == "Ultimate":
                output = ultimate_humanize(input_text, passes=intensity)
            else:
                output = apply_zero_plagiarism(input_text, intensity='high')
        
        # Show output
        st.subheader("Humanized Text")
        st.text_area("Result:", value=output, height=200)
        
        # Statistics
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Input Words", len(input_text.split()))
        with col2:
            st.metric("Output Words", len(output.split()))
        with col3:
            similarity = 1 - (abs(len(input_text) - len(output)) / max(len(input_text), len(output)))
            st.metric("Similarity", f"{similarity*100:.1f}%")
        
        # Copy button
        st.button("Copy to Clipboard")
    else:
        st.warning("Please enter some text to humanize.")

# Batch processing section
st.markdown("---")
st.subheader("Batch Processing")

batch_input = st.text_area("Enter multiple texts (one per line):", height=150)

if st.button("Process Batch"):
    if batch_input.strip():
        texts = batch_input.split("\n")
        results = []
        
        progress_bar = st.progress(0)
        
        for i, text in enumerate(texts):
            if text.strip():
                if humanizer_type == "Research Paper":
                    result = humanize_research_paper(text, passes=intensity)
                elif humanizer_type == "Comprehensive":
                    result = comprehensive_humanize(text, passes=intensity)
                elif humanizer_type == "Ultimate":
                    result = ultimate_humanize(text, passes=intensity)
                else:
                    result = apply_zero_plagiarism(text, intensity='high')
                
                results.append({
                    "Original": text,
                    "Humanized": result
                })
            
            progress_bar.progress((i + 1) / len(texts))
        
        # Show results table
        if results:
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)
            
            # Download button
            csv = df.to_csv(index=False)
            st.download_button(
                "Download Results CSV",
                csv,
                "humanized_results.csv",
                "text/csv"
            )

# Info section
st.markdown("---")
with st.expander("How it works"):
    st.markdown("""
    This humanizer uses multiple techniques:
    
    1. **AI Pattern Removal** - Removes common AI phrases like "Furthermore", "However", "In conclusion"
    2. **Synonym Replacement** - Replaces common words with academic synonyms
    3. **Sentence Restructuring** - Varies sentence length and structure
    4. **Nominalization** - Converts verbs to nouns for academic tone
    5. **Stance Markers** - Adds hedging or boosting words
    6. **Own Voice Words** - Adds personal voice indicators
    7. **AI Trap Word Removal** - Removes words that AI overuses (delve, crucial, tapestry)
    """)

# Footer
st.markdown("---")
st.caption("AI Humanizer - Reduce plagiarism and make AI text more human-like")