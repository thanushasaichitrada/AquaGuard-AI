from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_report(
    filename,
    object_name,
    confidence,
    risk,
    latitude,
    longitude,
    size
):

    pdf = canvas.Canvas(filename, pagesize=A4)

    # Title
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(50, 800, "AquaGuard AI")

    pdf.setFont("Helvetica", 13)
    pdf.drawString(
        50,
        775,
        "Underwater Marine Detection Report"
    )

    pdf.line(50, 755, 545, 755)

    # Detection information
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(
        50,
        720,
        "Detection Information"
    )

    pdf.setFont("Helvetica", 12)

    y = 690

    information = [
        f"Object: {object_name}",
        f"Confidence: {confidence * 100:.0f}%",
        f"Risk Level: {risk}",
        f"Estimated Size: {size}",
        f"Latitude: {latitude}",
        f"Longitude: {longitude}"
    ]

    for item in information:
        pdf.drawString(70, y, item)
        y -= 30

    # Recommendation
    y -= 20

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(
        50,
        y,
        "Recommended Action"
    )

    y -= 30

    pdf.setFont("Helvetica", 12)

    pdf.drawString(
        70,
        y,
        "Priority inspection and cleanup recommended."
    )

    pdf.save()