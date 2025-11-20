# ppt_agent.py

from pptx import Presentation
import os
import uuid

def run(message):
    content = message.get("content", {})

    if not content.get("ok", False):
        return {
            "sender": "PPTAgent",
            "receiver": "UI",
            "type": "PPT",
            "content": {
                "ok": False,
                "issues": content.get("issues", [])
            }
        }

    # Extract data safely
    pkg = content.get("pkg", {})
    table = content.get("table", [])

    # Create PPT
    prs = Presentation()

    # Slide 1 — Title
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = pkg.get("name", "Startup Pitch")
    slide.placeholders[1].text = "AI-generated Startup Pitch Deck"

    # Slide 2 — Problem
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Problem"
    slide.placeholders[1].text = pkg.get("problem", "")

    # Slide 3 — Solution
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Solution"
    slide.placeholders[1].text = pkg.get("solution", "")

    # Slide 4 — Target Customers
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Target Customers"
    slide.placeholders[1].text = "\n".join(pkg.get("target_customers", []))

    # Slide 5 — Top Features
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Top Features"
    slide.placeholders[1].text = "\n".join(pkg.get("top_features", []))

    # Slide 6 — Market Opportunity
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Market Opportunity"
    slide.placeholders[1].text = pkg.get("market_opportunity", "")

    # Slide 7 — Business Model
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Business Model"
    slide.placeholders[1].text = pkg.get("business_model", "")

    # Slide 8 — Why It Will Succeed
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Why It Will Succeed"
    slide.placeholders[1].text = pkg.get("why_it_will_succeed", "")

    # Generate file path
    filename = f"pitchdeck_{uuid.uuid4().hex}.pptx"
    output_path = os.path.join("generated_ppt", filename)

    os.makedirs("generated_ppt", exist_ok=True)
    prs.save(output_path)

    return {
        "sender": "PPTAgent",
        "receiver": "UI",
        "type": "PPT",
        "content": {
            "ok": True,
            "ppt_path": output_path
        }
    }
