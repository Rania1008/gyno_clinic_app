from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def export_consultation_pdf(patient_name, consultation):
    filename = f"consultation_{patient_name.replace(' ', '_')}.pdf"
    c = canvas.Canvas(filename, pagesize=A4)

    c.drawString(50, 800, "Consultation médicale")
    c.drawString(50, 770, f"Patiente : {patient_name}")
    c.drawString(50, 740, f"Date : {consultation['date']}")
    c.drawString(50, 710, f"Motif : {consultation['motif']}")
    c.drawString(50, 680, "Notes :")
    c.drawString(50, 650, consultation['notes'])

    c.save()
    return filename
