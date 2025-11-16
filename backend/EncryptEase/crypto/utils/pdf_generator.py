from fpdf import FPDF

def create_pdf(text: str, output_path: str = "output.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Times New Roman", size=12)
    pdf.multi_cell(0, 10, text)
    pdf.output(output_path)
    return output_path
