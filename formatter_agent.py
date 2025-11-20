# formatter_agent.py

def run(message):
    content = message.get("content", {})

    # FIX: Extract correctly nested pkg
    pkg = (
        content.get("pkg", {})
               .get("pkg", {})   # <-- THIS IS THE CORRECT STRUCTURE
    )

    # Required fields for PPT
    required_fields = [
        "name", "problem", "solution",
        "target_customers", "top_features",
        "market_opportunity", "business_model",
        "why_it_will_succeed"
    ]

    # Detect missing fields
    missing = [f for f in required_fields if f not in pkg]

    if missing:
        return {
            "sender": "FormatterAgent",
            "receiver": "PPTAgent",
            "type": "FORMAT",
            "content": {
                "ok": False,
                "issues": [f"Missing fields: {missing}"]
            }
        }

    # Prepare the table for PPT agent
    table = [
        ["Field", "Value"],
        ["Name", pkg["name"]],
        ["Problem", pkg["problem"]],
        ["Solution", pkg["solution"]],
        ["Target Customers", ", ".join(pkg["target_customers"])],
        ["Top Features", ", ".join(pkg["top_features"])],
        ["Market Opportunity", pkg["market_opportunity"]],
        ["Business Model", pkg["business_model"]],
        ["Why It Will Succeed", pkg["why_it_will_succeed"]],
    ]

    return {
        "sender": "FormatterAgent",
        "receiver": "PPTAgent",
        "type": "FORMAT",
        "content": {
            "ok": True,
            "table": table,
            "pkg": pkg
        }
    }
