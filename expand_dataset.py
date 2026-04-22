"""
Download and prepare additional training data
"""

import os
import json
import requests
import random

# Create dataset directory
os.makedirs("dataset", exist_ok=True)

# Sample academic texts to expand dataset
ADDITIONAL_TEXTS = [
    # Academic abstracts
    """This study investigates the impact of social media on academic performance among university students. The research employs a quantitative methodology with surveys distributed to 500 participants.""",
    
    """Climate change poses significant challenges to agricultural productivity in developing nations. Our analysis utilizes satellite imagery and climate models to predict crop yields under various scenarios.""",
    
    """The relationship between economic inequality and social mobility has been extensively documented. This paper examines historical data spanning five decades to identify key contributing factors.""",
    
    """Machine learning algorithms have demonstrated remarkable success in medical diagnosis. However, interpretability remains a critical concern for clinical adoption.""",
    
    """Urban planning practices significantly influence public health outcomes. This research analyzes data from 50 major cities to identify best practices for green space allocation.""",
    
    """The effectiveness of remote work arrangements varies by industry sector. Our survey of 1000 employees reveals key factors influencing productivity and job satisfaction.""",
    
    """Renewable energy adoption rates depend heavily on policy frameworks. Comparative analysis of European countries provides insights for effective climate legislation.""",
    
    """Digital literacy among elderly populations requires targeted educational interventions. This program evaluation demonstrates significant improvements in technology adoption.""",
    
    """Supply chain resilience has become a critical concern post-pandemic. Our case studies identify common characteristics of successful adaptation strategies.""",
    
    """Healthcare costs continue to escalate globally. This analysis examines the relationship between insurance models and access to care.""",
    
    """Artificial intelligence ethics remains an evolving field. Stakeholder perspectives reveal divergent views on regulation approaches.""",
    
    """Educational technology effectiveness varies by student demographic. Adaptive learning systems show promise for personalized instruction.""",
    
    """Water scarcity affects over 2 billion people worldwide. This research evaluates traditional and modern conservation methods.""",
    
    """Mental health awareness campaigns demonstrate varying effectiveness. Our meta-analysis identifies successful messaging strategies.""",
    
    """Electric vehicle adoption depends on charging infrastructure. Geographic analysis reveals significant regional disparities.""",
    
    """Cybersecurity threats evolve continuously. This paper proposes a dynamic defense framework based on threat intelligence.""",
    
    """Food security depends on multiple interconnected factors. Agricultural diversity correlates with improved resilience.""",
    
    """Remote learning presents unique challenges for hands-on disciplines. Virtual reality simulations show promise for skill development.""",
    
    """Biodiversity conservation requires coordinated international effort. Protected area networks demonstrate varying effectiveness.""",
    
    """Financial literacy education yields measurable long-term benefits. Early intervention programs show strongest impact.""",
    
    """Pollution reduction technologies have improved significantly. However, implementation costs remain prohibitive for many applications.""",
    
    """Space exploration advances human knowledge systematically. International collaboration enhances mission success rates.""",
    
    """Cultural heritage preservation benefits from digital documentation. Virtual museums expand access to global audiences.""",
    
    """Public transportation investment correlates with reduced congestion. Transit-oriented development shows promise for sustainable cities.""",
    
    """Gene therapy approaches continue to advance. Clinical trials demonstrate varying success rates across conditions.""",
    
    """Renewable energy storage remains a technical challenge. Battery technology improvements accelerate adoption.""",
    
    """Artificial intelligence applications expand continuously. Ethical guidelines require ongoing development.""",
    
    """Public health policy effectiveness varies by implementation. Evidence-based approaches demonstrate superior outcomes.""",
    
    """Online education platforms have transformed learning accessibility. However, engagement rates vary significantly.""",
    
    """Quantum computing applications remain largely theoretical. Practical implementations require significant advancement.""",
    
    """Biotechnology innovations raise ethical considerations. Stakeholder engagement essential for responsible development.""",
    
    """Climate adaptation strategies require local customization. Global frameworks provide guidance but implementation varies.""",
    
    """Data privacy regulations evolve continuously. Organizations struggle to maintain compliance.""",
    
    """Autonomous vehicle testing proceeds incrementally. Regulatory frameworks develop alongside technology.""",
    
    """Renewable energy jobs grow significantly. Workforce development programs require expansion.""",
    
    """Social media impact on youth mental health requires ongoing research. Prevention programs show mixed effectiveness.""",
    
    """Sustainable agriculture practices improve soil health. Yield benefits vary by implementation context.""",
    
    """Remote healthcare adoption accelerates. Regulatory frameworks require modernization.""",
    
    """Artificial intelligence bias detection remains challenging. Diverse training data improves fairness.""",
    
    """Education inequality persists despite interventions. Comprehensive approaches required.""",
    
    """Renewable energy costs continue to decline. Grid integration remains a technical challenge.""",
    
    """Public trust in science varies significantly. Communication strategies require customization.""",
    
    """Biomedical research accelerates continuously. Ethical oversight adapts to new capabilities.""",
    
    """Climate science consensus informs policy development. Implementation gaps persist.""",
    
    """Digital transformation affects all sectors. Organizational adaptation requires investment.""",
    
    """Renewable energy grid stability requires advanced management systems.""",
    """Artificial intelligence applications in education demonstrate improved outcomes.""",
    
    """Healthcare interoperability improves patient outcomes. Technical standards facilitate integration.""",
    
    """Cybersecurity threat landscape evolves continuously. Defense strategies adapt.""",
    
    """Sustainable development goals require coordinated international effort.""",
    
    """Artificial intelligence bias mitigation requires diverse stakeholder input.""",
]

print(f"Creating dataset with {len(ADDITIONAL_TEXTS)} base texts...")

from tools.research_paper_humanizer import humanize_research_paper

dataset = []

# Generate variations for each text
for text in ADDITIONAL_TEXTS:
    # Generate multiple humanized versions
    for _ in range(3):
        humanized = humanize_research_paper(text, passes=random.randint(2, 3))
        dataset.append({
            "original": text,
            "humanized": humanized,
        })
    
    # Also generate reverse (more formal to less formal)
    humanized_formal = humanize_research_paper(text, passes=2)
    dataset.append({
        "original": text,
        "humanized": humanized_formal,
    })

# Save dataset
output_file = "dataset/training_data_large.jsonl"
with open(output_file, "w", encoding="utf-8") as f:
    for item in dataset:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"Dataset saved to {output_file}")
print(f"Total samples: {len(dataset)}")

# Show some examples
print("\n--- Sample Examples ---")
for i in range(min(5, len(dataset))):
    print(f"\n{i+1}. Original: {dataset[i]['original'][:80]}...")
    print(f"   Humanized: {dataset[i]['humanized'][:80]}...")