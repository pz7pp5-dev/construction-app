from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'ConstructPro Demo Presentation', 0, 1, 'C')

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(5)

    def chapter_body(self, body):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 10, body)
        self.ln()  

pdf = PDF()
pdf.add_page()
pdf.chapter_title('Introduction')
pdf.chapter_body('This presentation provides an overview of ConstructPro and its features.')
pdf.chapter_title('Key Features')
pdf.chapter_body('1. Project Management\n2. Resource Allocation\n3. Budget Tracking')
pdf.chapter_title('Conclusion')
pdf.chapter_body('ConstructPro is the robust solution for all your construction project needs.')
pdf.output('ConstructPro_Demo_Presentation.pdf')