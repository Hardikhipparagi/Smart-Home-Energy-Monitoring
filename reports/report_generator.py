from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import pandas as pd

df = pd.read_csv("data/energy_data.csv")

pdf = SimpleDocTemplate(
    "outputs/Energy_Report.pdf"
)

styles = getSampleStyleSheet()

content = []

content.append(
    Paragraph(
        "Smart Home Energy Monitoring Report",
        styles['Title']
    )
)

content.append(
    Paragraph(
        f"Total Energy Used: {df['Energy'].sum():.2f} kWh",
        styles['Normal']
    )
)

content.append(
    Paragraph(
        f"Estimated Cost: ₹{df['Cost'].sum():.2f}",
        styles['Normal']
    )
)

pdf.build(content)

print("PDF Generated")