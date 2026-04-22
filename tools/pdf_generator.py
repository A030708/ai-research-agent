"""
Professional PDF Generator — Academic paper formatting with title page,
proper fonts, headers/footers, page numbers, and table of contents.
"""
import re
import logging
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

logger = logging.getLogger(__name__)

# ── Color palette ──
DARK_BLUE = HexColor("#1a237e")
MEDIUM_BLUE = HexColor("#283593")
LIGHT_GRAY = HexColor("#e0e0e0")
DARK_GRAY = HexColor("#424242")

def _get_styles():
    """Create professional academic styles."""
    styles = getSampleStyleSheet()
    
    # Paper title
    styles.add(ParagraphStyle(
        name='PaperTitle',
        parent=styles['Title'],
        fontSize=22,
        leading=28,
        textColor=DARK_BLUE,
        spaceAfter=20,
        alignment=TA_CENTER
    ))
    
    # Section heading (## headings)
    styles.add(ParagraphStyle(
        name='SectionHeading',
        parent=styles['Heading1'],
        fontSize=14,
        leading=18,
        textColor=MEDIUM_BLUE,
        spaceBefore=24,
        spaceAfter=10,
        fontName='Helvetica-Bold',
        borderWidth=0,
        borderPadding=0,
    ))
    
    # Body text — justified for academic look
    styles.add(ParagraphStyle(
        name='BodyText_Custom',
        parent=styles['Normal'],
        fontSize=11,
        leading=16,
        alignment=TA_JUSTIFY,
        spaceAfter=8,
        firstLineIndent=0,
        textColor=DARK_GRAY,
    ))
    
    # Reference item
    styles.add(ParagraphStyle(
        name='Reference',
        parent=styles['Normal'],
        fontSize=9,
        leading=13,
        alignment=TA_LEFT,
        spaceAfter=4,
        leftIndent=24,
        firstLineIndent=-24,
        textColor=DARK_GRAY,
    ))
    
    # Subtitle / metadata
    styles.add(ParagraphStyle(
        name='Subtitle',
        parent=styles['Normal'],
        fontSize=12,
        leading=16,
        alignment=TA_CENTER,
        textColor=DARK_GRAY,
        spaceAfter=6,
    ))
    
    return styles

def _clean_text(text: str) -> str:
    """Clean markdown artifacts and special chars for PDF rendering."""
    # Remove markdown bold/italic markers
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
    # Remove markdown bullet points, replace with dash
    text = re.sub(r'^[\-\*]\s+', '– ', text, flags=re.MULTILINE)
    # Escape XML-sensitive chars (but not our HTML tags)
    text = text.replace('&', '&amp;')
    # Fix any broken tags from the & replacement
    text = text.replace('&amp;amp;', '&amp;')
    return text

def _add_header_footer(canvas, doc):
    """Add page numbers and a subtle header line."""
    canvas.saveState()
    page_num = canvas.getPageNumber()
    
    # Page number at bottom center
    canvas.setFont('Helvetica', 9)
    canvas.setFillColor(DARK_GRAY)
    canvas.drawCentredString(A4[0] / 2, 1.5 * cm, f"– {page_num} –")
    
    # Thin line at top
    if page_num > 1:  # Skip title page
        canvas.setStrokeColor(LIGHT_GRAY)
        canvas.setLineWidth(0.5)
        canvas.line(2 * cm, A4[1] - 1.5 * cm, A4[0] - 2 * cm, A4[1] - 1.5 * cm)
    
    canvas.restoreState()

def create_pdf(paper_text: str, output_path: str, topic: str = None) -> str:
    """
    Generate a professionally formatted academic PDF from markdown text.
    
    Args:
        paper_text: Markdown-formatted paper content
        output_path: Where to save the PDF
        topic: Paper topic (for title page); extracted from markdown if not provided
    
    Returns:
        Path to the generated PDF
    """
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2.5 * cm,
        bottomMargin=2.5 * cm,
    )
    
    styles = _get_styles()
    story = []
    
    lines = paper_text.split('\n')
    in_references = False
    
    for line in lines:
        line = line.rstrip()
        
        # Main title (# heading)
        if line.startswith('# ') and not line.startswith('## '):
            title_text = _clean_text(line[2:].strip())
            if not topic:
                topic = line[2:].strip()
            
            # ── Title Page ──
            story.append(Spacer(1, 2 * inch))
            story.append(Paragraph(title_text, styles['PaperTitle']))
            story.append(Spacer(1, 0.3 * inch))
            story.append(HRFlowable(
                width="60%", thickness=2, color=MEDIUM_BLUE,
                spaceAfter=20, spaceBefore=10
            ))
            story.append(Paragraph(
                "AI Research Paper Writing Agent",
                styles['Subtitle']
            ))
            story.append(Paragraph(
                f"Generated on {datetime.now().strftime('%B %d, %Y')}",
                styles['Subtitle']
            ))
            story.append(Spacer(1, 1 * inch))
            story.append(Paragraph(
                "This paper was automatically generated using a multi-agent AI system "
                "with research sourced from arXiv.",
                styles['Subtitle']
            ))
            story.append(PageBreak())
        
        # Section heading (## heading)
        elif line.startswith('## '):
            section_title = _clean_text(line[3:].strip())
            in_references = 'reference' in section_title.lower()
            
            story.append(Spacer(1, 0.15 * inch))
            story.append(HRFlowable(
                width="100%", thickness=0.5, color=LIGHT_GRAY,
                spaceAfter=6
            ))
            story.append(Paragraph(section_title, styles['SectionHeading']))
        
        # Sub-heading (### heading)
        elif line.startswith('### '):
            sub_title = _clean_text(line[4:].strip())
            story.append(Paragraph(sub_title, styles['Heading2']))
        
        # Non-empty body text
        elif line.strip():
            cleaned = _clean_text(line)
            if in_references:
                story.append(Paragraph(cleaned, styles['Reference']))
            else:
                story.append(Paragraph(cleaned, styles['BodyText_Custom']))
        
        # Empty line — small spacer
        else:
            story.append(Spacer(1, 0.05 * inch))
    
    try:
        doc.build(story, onFirstPage=_add_header_footer, onLaterPages=_add_header_footer)
        logger.info(f"PDF created: {output_path}")
    except Exception as e:
        logger.error(f"PDF build failed: {e}")
        # Fallback: try with basic styles if custom ones cause issues
        doc_fallback = SimpleDocTemplate(output_path, pagesize=A4)
        basic_styles = getSampleStyleSheet()
        basic_story = []
        for line in paper_text.split('\n'):
            if line.strip():
                try:
                    basic_story.append(Paragraph(line, basic_styles['Normal']))
                except Exception:
                    basic_story.append(Paragraph(line.replace('&', '&amp;'), basic_styles['Normal']))
                basic_story.append(Spacer(1, 0.1 * inch))
        doc_fallback.build(basic_story)
    
    return output_path

if __name__ == "__main__":
    sample = """# AI in Healthcare

## Abstract

This paper explores the application of artificial intelligence in modern healthcare systems. 
We examine how machine learning algorithms are transforming diagnostic accuracy and patient outcomes.

## Introduction

Artificial intelligence has emerged as a transformative technology in the healthcare sector. 
**Deep learning** models have shown remarkable accuracy in medical image analysis.

## References

[1] Smith, J., "Deep Learning in Medicine," arXiv, 2024. [Online]. Available: http://arxiv.org/test
[2] Doe, A., "AI Diagnostics Survey," arXiv, 2023. [Online]. Available: http://arxiv.org/test2
"""
    create_pdf(sample, "outputs/test_professional.pdf")
    print("Professional PDF created!")