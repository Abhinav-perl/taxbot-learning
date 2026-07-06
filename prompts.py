def build_person_prompt(document: str):
    return f"""
Extract the person's information.

Return ONLY structured data.

Document:

{document}
"""


def build_invoice_prompt(document: str):
    return f"""
Extract the invoice information.

Return ONLY structured data.

Document:

{document}
"""