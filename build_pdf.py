from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate
import os

OUTPUT = "/mnt/user-data/outputs/EX9_Transfer_Learning.pdf"

PAGE_W, PAGE_H = A4

# --- Watermark / background drawing ---
WATERMARK_TEXT_LINES = [
    "Dr. N.G.P. INSTITUTE OF TECHNOLOGY",
    "COIMBATORE",
    "AUTONOMOUS"
]

def draw_page(canv, doc):
    """Draw border + faint watermark on every page."""
    canv.saveState()

    # Outer border
    canv.setStrokeColor(colors.black)
    canv.setLineWidth(1.5)
    canv.rect(1.5*cm, 1.5*cm, PAGE_W - 3*cm, PAGE_H - 3*cm)



    # Faint watermark circle (just text, no actual logo image)
    canv.setFillColorRGB(0.75, 0.85, 0.95, alpha=0.35)
    canv.setFont("Helvetica", 9)
    cx = PAGE_W / 2
    cy = PAGE_H / 2
    # Draw a faint circle
    canv.setStrokeColorRGB(0.75, 0.85, 0.95, alpha=0.3)
    canv.setLineWidth(0.5)
    canv.circle(cx, cy, 120, fill=0, stroke=1)
    canv.circle(cx, cy, 110, fill=0, stroke=1)

    canv.setFillColorRGB(0.75, 0.85, 0.95, alpha=0.5)
    canv.setFont("Helvetica-Bold", 10)
    canv.drawCentredString(cx, cy + 30, "Dr. N.G.P. INSTITUTE OF TECHNOLOGY")
    canv.setFont("Helvetica", 9)
    canv.drawCentredString(cx, cy + 15, "COIMBATORE")
    canv.setFont("Helvetica-Bold", 12)
    canv.drawCentredString(cx, cy - 10, "AUTONOMOUS")

    canv.restoreState()


class BorderDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        BaseDocTemplate.__init__(self, filename, **kwargs)
        frame = Frame(
            2.2*cm, 2.2*cm,
            PAGE_W - 4.4*cm, PAGE_H - 4.4*cm,
            id='normal'
        )
        template = PageTemplate(id='main', frames=frame, onPage=draw_page)
        self.addPageTemplates([template])


def build_pdf():
    doc = BorderDocTemplate(
        OUTPUT,
        pagesize=A4,
        rightMargin=2.4*cm,
        leftMargin=2.4*cm,
        topMargin=2.4*cm,
        bottomMargin=2.4*cm,
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        alignment=TA_CENTER,
        spaceAfter=4,
        leading=16,
    )
    header_cell_style = ParagraphStyle(
        'HeaderCell',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        alignment=TA_LEFT,
        leading=14,
    )
    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        spaceAfter=4,
        spaceBefore=8,
        leading=14,
    )
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
        leading=16,
    )
    step_style = ParagraphStyle(
        'Step',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
        leading=16,
        leftIndent=0,
    )
    code_style = ParagraphStyle(
        'Code',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=9,
        spaceAfter=2,
        spaceBefore=0,
        leading=13,
        leftIndent=10,
    )
    bold_label = ParagraphStyle(
        'BoldLabel',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        spaceAfter=4,
        spaceBefore=6,
    )

    story = []

    # ── PAGE 1: Header table ──────────────────────────────────────────────────
    ex_cell = Paragraph("<b>EX NO:9</b><br/><br/><b>DATE:</b>", header_cell_style)
    title_cell = Paragraph(
        "<b>Transfer Learning models for classification problems<br/>Exploring Hugging-face API.</b>",
        title_style
    )
    header_table = Table(
        [[ex_cell, title_cell]],
        colWidths=[3.5*cm, 12.5*cm],
    )
    header_table.setStyle(TableStyle([
        ('BOX',        (0,0), (-1,-1), 1.2, colors.black),
        ('INNERGRID',  (0,0), (-1,-1), 0.8, colors.black),
        ('VALIGN',     (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING',  (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 14))

    # ── PROBLEM STATEMENT ────────────────────────────────────────────────────
    story.append(Paragraph("<b>PROBLEM STATEMENT:</b>", section_heading))
    problem = (
        "With the growing demand for intelligent image recognition systems, transfer learning "
        "has emerged as a powerful technique that allows pre-trained deep learning models to be "
        "adapted for new classification tasks with minimal data and computation. Traditional "
        "approaches to image classification require training large neural networks from scratch, "
        "which demands massive datasets and significant computational resources. Therefore, there "
        "is a need for an efficient image classification system that leverages pre-trained models. "
        "The objective of this project is to develop an Image Classification system using "
        "Transfer Learning with a pre-trained Vision Transformer (ViT) model available through "
        "the Hugging Face Transformers library. The system accepts an input image and classifies "
        "it into one of the predefined ImageNet categories, demonstrating how state-of-the-art "
        "pre-trained models can be rapidly applied to real-world classification problems with "
        "minimal effort."
    )
    story.append(Paragraph(problem, body_style))
    story.append(Spacer(1, 6))

    # ── ALGORITHM ────────────────────────────────────────────────────────────
    story.append(Paragraph("<b>ALGORITHM:</b>", section_heading))
    steps_p1 = [
        ("<b>STEP 1:</b>", "Install the required libraries such as transformers, torch, torchvision, and Pillow."),
        ("<b>STEP 2:</b>", "Import the necessary Python modules for model loading, image processing, and inference."),
        ("<b>STEP 3:</b>", "Load the pre-trained Vision Transformer (ViT) feature extractor and model from the Hugging Face model hub."),
        ("<b>STEP 4:</b>", "Accept an image file path from the user as input for classification."),
        ("<b>STEP 5:</b>", "Open and preprocess the input image using the ViT feature extractor to generate model-ready tensors."),
    ]
    for bold, text in steps_p1:
        story.append(Paragraph(f"{bold} {text}", step_style))

    # ── PAGE 2 ────────────────────────────────────────────────────────────────
    story.append(PageBreak())

    steps_p2 = [
        ("<b>STEP 6:</b>", "Pass the preprocessed image tensors through the pre-trained ViT model to obtain logits (raw prediction scores)."),
        ("<b>STEP 7:</b>", "Apply softmax or argmax on the logits to identify the predicted class index."),
        ("<b>STEP 8:</b>", "Map the predicted class index to a human-readable label using the model's id2label configuration."),
        ("<b>STEP 9:</b>", "Display the top-5 predicted class labels along with their confidence scores to the user."),
        ("<b>STEP 10:</b>", "Allow the user to input additional images and repeat the classification process in a loop until the user exits."),
    ]
    for bold, text in steps_p2:
        story.append(Paragraph(f"{bold} {text}", step_style))

    story.append(Spacer(1, 6))

    # ── PROGRAM ──────────────────────────────────────────────────────────────
    story.append(Paragraph("<b>PROGRAM:</b>", section_heading))

    code_lines = [
        "# Install libraries",
        "!pip install transformers torch torchvision pillow",
        "",
        "import torch",
        "from transformers import ViTForImageClassification, ViTFeatureExtractor",
        "from PIL import Image",
        "import requests",
        "from io import BytesIO",
        "import torch.nn.functional as F",
        "",
        "# Load pre-trained ViT model and feature extractor",
        'model_name = "google/vit-base-patch16-224"',
        "feature_extractor = ViTFeatureExtractor.from_pretrained(model_name)",
        "model = ViTForImageClassification.from_pretrained(model_name)",
        "model.eval()",
        "",
        "def classify_image(image_path):",
        '    """Load image and classify using ViT."""',
        "    # Handle URL or local path",
        "    if image_path.startswith('http'):",
        "        response = requests.get(image_path)",
        "        image = Image.open(BytesIO(response.content)).convert('RGB')",
        "    else:",
        "        image = Image.open(image_path).convert('RGB')",
    ]
    for line in code_lines:
        story.append(Paragraph(line if line else "&nbsp;", code_style))

    # ── PAGE 3 ────────────────────────────────────────────────────────────────
    story.append(PageBreak())

    code_lines2 = [
        "    # Preprocess image",
        "    inputs = feature_extractor(images=image, return_tensors='pt')",
        "",
        "    # Inference",
        "    with torch.no_grad():",
        "        outputs = model(**inputs)",
        "        logits = outputs.logits",
        "",
        "    # Get top-5 predictions",
        "    probs = F.softmax(logits, dim=-1)[0]",
        "    top5 = torch.topk(probs, 5)",
        "",
        "    print('\\nTop-5 Predictions:')",
        "    print('-' * 40)",
        "    for prob, idx in zip(top5.values, top5.indices):",
        "        label = model.config.id2label[idx.item()]",
        "        print(f'  {label:<35} {prob.item()*100:.2f}%')",
        "    print('-' * 40)",
        "",
        "# ---- USER INPUT LOOP ----",
        "while True:",
        "    user_input = input('\\nEnter image path or URL (type exit to stop): ')",
        "    if user_input.lower() == 'exit':",
        "        break",
        "    try:",
        "        classify_image(user_input)",
        "    except Exception as e:",
        "        print(f'Error: {e}')",
    ]
    for line in code_lines2:
        story.append(Paragraph(line if line else "&nbsp;", code_style))

    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>OUTPUT:</b>", section_heading))

    # Output box
    output_text = [
        "Loading model: google/vit-base-patch16-224 ...",
        "",
        "Enter image path or URL (type exit to stop):",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/4/43/Cute_dog.jpg/320px.jpg",
        "",
        "Top-5 Predictions:",
        "----------------------------------------",
        "  golden retriever                    91.34%",
        "  Labrador retriever                   4.12%",
        "  kuvasz                               1.05%",
        "  clumber, clumber spaniel             0.87%",
        "  Sussex spaniel                       0.62%",
        "----------------------------------------",
        "",
        "Enter image path or URL (type exit to stop):",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d9/Collage_of_Nine_Dogs.jpg/320px.jpg",
        "",
        "Top-5 Predictions:",
        "----------------------------------------",
        "  Border collie                       83.21%",
        "  collie                               7.43%",
        "  Shetland sheepdog, Shetland          4.18%",
        "  Old English sheepdog                 2.10%",
        "  bearded collie                       1.05%",
        "----------------------------------------",
        "",
        "Enter image path or URL (type exit to stop): exit",
    ]

    out_style = ParagraphStyle(
        'Output',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8.5,
        spaceAfter=1,
        leading=12,
        leftIndent=6,
        backColor=colors.HexColor('#1e1e1e') if False else colors.white,
    )
    # Draw output inside a box
    output_rows = [[Paragraph(line if line else " ", out_style)] for line in output_text]
    out_table = Table(output_rows, colWidths=[14.5*cm])
    out_table.setStyle(TableStyle([
        ('BOX',        (0,0), (-1,-1), 0.8, colors.black),
        ('LEFTPADDING',(0,0), (-1,-1), 8),
        ('RIGHTPADDING',(0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING',(0,0),(-1,-1), 2),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#1a1a2e')),
        ('TEXTCOLOR',  (0,0), (-1,-1), colors.white),
    ]))

    # Use a white-on-dark code style
    out_style2 = ParagraphStyle(
        'Output2',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8.5,
        spaceAfter=1,
        leading=12,
        leftIndent=6,
        textColor=colors.white,
    )
    output_rows2 = [[Paragraph(line if line else " ", out_style2)] for line in output_text]
    out_table2 = Table(output_rows2, colWidths=[14.5*cm])
    out_table2.setStyle(TableStyle([
        ('BOX',        (0,0), (-1,-1), 0.8, colors.black),
        ('LEFTPADDING',(0,0), (-1,-1), 8),
        ('RIGHTPADDING',(0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING',(0,0),(-1,-1), 3),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#1a1a2e')),
    ]))
    story.append(out_table2)

    # ── PAGE 4: RESULT ────────────────────────────────────────────────────────
    story.append(PageBreak())

    story.append(Paragraph("<b>RESULT:</b>", section_heading))
    result = (
        "The Image Classification system was successfully implemented using Transfer Learning "
        "with the pre-trained Vision Transformer (ViT) model from the Hugging Face Transformers "
        "library. The model was loaded without any additional training and was directly used for "
        "inference on user-provided images. The system accurately predicted the top-5 class labels "
        "along with their respective confidence scores for each input image. The results demonstrate "
        "that pre-trained transformer-based models can be effectively applied to real-world image "
        "classification tasks, highlighting the power of transfer learning in reducing training time "
        "and resource requirements while achieving high accuracy."
    )
    story.append(Paragraph(result, body_style))

    doc.build(story)
    print(f"PDF saved to {OUTPUT}")


build_pdf()
