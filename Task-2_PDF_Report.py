from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

# -----------------------------
# READ DATA FROM FILE
# -----------------------------
with open("data.txt", "r") as file:
    lines = file.readlines()

# -----------------------------
# CREATE PDF
# -----------------------------
pdf = SimpleDocTemplate("report.pdf")
styles = getSampleStyleSheet()
content = []

for line in lines:
    content.append(Paragraph(line, styles["Normal"]))

pdf.build(content)

print("PDF report generated successfully!")
