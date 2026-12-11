from reportlab.pdfgen import canvas
c = canvas.Canvas("resume.pdf")
with open("resume.text","r") as file:
    content = file.read()
text = c.beginText(50,750)
for line in content.split("\n"):
    text.textLine(line)
c.drawText(text)
c.save()
