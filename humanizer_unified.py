"""
Unified Humanizer Web App
All techniques combined into one powerful humanizer
"""

import streamlit as st
import pandas as pd
from tools.unified_humanizer import humanize_unified
from tools.research_paper_humanizer import humanize_research_paper
from tools.comprehensive_humanizer import comprehensive_humanize
from tools.ultimate_humanizer import ultimate_humanize
from tools.advanced_zero_plagiarism import apply_zero_plagiarism

st.set_page_config(
    page_title="Unified AI Humanizer",
    page_icon="",
    layout="wide"
)

st.title("Unified AI Text Humanizer")
st.markdown("**All techniques combined** - Transform AI text to sound more human")

# Sidebar
st.sidebar.header("Settings")

mode = st.sidebar.radio(
    "Mode",
    ["Unified (Recommended)", "Research Paper", "Comprehensive", "Ultimate", "Advanced Zero Plagiarism", "All Combined"]
)

intensity = st.sidebar.slider("Intensity (passes)", 1, 5, 2)

st.sidebar.markdown("---")
st.sidebar.subheader("About")
st.sidebar.caption("""
Unified Humanizer combines:
- 35+ AI phrase replacements
- 100+ synonym swaps
- Nominalization
- Sentence restructuring
- Contractions
- Stance markers
- Own voice words
- 29 anti-AI patterns
""")

# Main input
st.subheader("Input Text")
input_text = st.text_area("Enter AI-generated or plagiarized text:", height=150)

col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    word_count = len(input_text.split()) if input_text.strip() else 0
    st.metric("Words", word_count)

with col2:
    char_count = len(input_text) if input_text.strip() else 0
    st.metric("Characters", char_count)

with col3:
    sentence_count = len([s for s in input_text.split('. ') if s.strip()]) if input_text.strip() else 0
    st.metric("Sentences", sentence_count)

# Process buttons
st.markdown("### Process")
btn_col1, btn_col2, btn_col3 = st.columns(3)

with btn_col1:
    if st.button("Humanize (Unified)", type="primary", use_container_width=True):
        if input_text.strip():
            output = humanize_unified(input_text, passes=intensity)
            st.session_state.output = output

with btn_col2:
    if st.button("Process All Methods", type="secondary", use_container_width=True):
        if input_text.strip():
            st.session_state.all_outputs = {
                "Unified": humanize_unified(input_text, passes=intensity),
                "Research Paper": humanize_research_paper(input_text, passes=intensity),
                "Comprehensive": comprehensive_humanize(input_text, passes=intensity),
                "Ultimate": ultimate_humanize(input_text, passes=intensity),
                "Advanced": apply_zero_plagiarism(input_text, intensity='high'),
            }

with btn_col3:
    if st.button("Batch Process", type="secondary", use_container_width=True):
        pass

# Show output
if "output" in st.session_state:
    st.markdown("---")
    st.subheader("Humanized Text")
    output_text = st.text_area("Result:", value=st.session_state.output, height=150)
    
    # Statistics
    st.markdown("#### Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Output Words", len(output_text.split()))
    with col2:
        word_diff = len(output_text.split()) - word_count
        st.metric("Word Change", f"{word_diff:+d}")
    with col3:
        similarity = max(0, 100 - abs(len(input_text) - len(output_text)))
        st.metric("Similarity", f"{similarity:.0f}%")
    with col4:
        st.metric("Passes", intensity)
    
    st.button("Copy to Clipboard")

# Show all outputs
if "all_outputs" in st.session_state:
    st.markdown("---")
    st.subheader("All Methods Comparison")
    
    for name, output in st.session_state.all_outputs.items():
        with st.expander(f"{name}"):
            st.text_area(name, value=output, height=100)

# Batch processing
st.markdown("---")
st.subheader("Batch Processing")

batch_input = st.text_area("Multiple texts (one per line):", height=100)

if st.button("Process Batch"):
    if batch_input.strip():
        texts = [t for t in batch_input.split("\n") if t.strip()]
        results = []
        
        progress = st.progress(0)
        
        for i, text in enumerate(texts):
            result = humanize_unified(text, passes=intensity)
            results.append({"Original": text, "Humanized": result})
            progress.progress((i + 1) / len(texts))
        
        if results:
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)
            
            csv = df.to_csv(index=False)
            st.download_button(
                "Download CSV",
                csv,
                "humanized_results.csv",
                "text/csv"
            )

# How it works
with st.expander("How it works"):
    st.markdown("""
    **Unified Humanizer** combines 8 techniques:
    
    1. **AI Phrase Removal** - Removes "Furthermore", "However", "In conclusion"
    2. **Synonym Replacement** - 100+ academic synonyms
    3. **Nominalization** - Convert verbs to nouns
    4. **Sentence Restructuring** - Split/combine sentences
    5. **Contractions** - Add "can't", "won't"
    6. **Stance Markers** - Hedging/boosting words
    7. **Own Voice** - "nuance", "perspective"
    8. **AI Trap Removal** - Remove "delve", "crucial"
    """)

st.caption("Unified Humanizer v2.0 | Reduce plagiarism & make AI text human-like")