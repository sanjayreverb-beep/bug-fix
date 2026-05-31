from fpdf import FPDF
from fpdf.enums import XPos, YPos
import datetime

class AegisReport(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 20)
        self.set_text_color(0, 50, 150)
        self.cell(0, 15, 'Aegis-Predict: System Features Report', align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()} | Generated on {datetime.date.today()}', align='C')

def create_pdf():
    pdf = AegisReport()
    pdf.add_page()
    pdf.set_font('helvetica', '', 12)
    pdf.set_text_color(0, 0, 0)
    
    w = pdf.epw # Effective page width

    # Overview
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '1. System Overview', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', '', 11)
    pdf.multi_cell(w, 7, 'Aegis-Predict is a next-generation software reliability and diagnostic suite. It combines static analysis, security auditing, system monitoring, and AI-driven healing to ensure maximum application uptime and code quality.')
    pdf.ln(5)

    # Diagnostic Capabilities
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '2. Diagnostic Capabilities', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', 'B', 12)
    pdf.cell(0, 8, 'A. Static Analysis (Radon)', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', '', 11)
    pdf.multi_cell(w, 7, '- Cyclomatic Complexity check for every function.\n- Maintainability Index (MI) calculation for overall file health.')
    
    pdf.ln(2)
    pdf.set_font('helvetica', 'B', 12)
    pdf.cell(0, 8, 'B. Security Auditing (Bandit)', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', '', 11)
    pdf.multi_cell(w, 7, '- Automated detection of common security flaws (e.g., hardcoded passwords, unsafe shell execution).\n- Vulnerability reports integrated directly into the dashboard.')
    pdf.ln(5)

    # AI Healing
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '3. AI Healing Intelligence', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', '', 11)
    pdf.multi_cell(w, 7, 'The system supports dual-provider AI healing for autonomous bug fixing and code optimization:')
    pdf.multi_cell(w, 7, '- OpenAI (GPT-4) support for high-precision logic patches.\n- Google Gemini support for rapid analysis and alternative fixes.\n- Multi-provider configuration via simple environment variables.')
    pdf.ln(5)

    # Monitoring
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '4. Real-time Monitoring (Rich UI)', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', '', 11)
    pdf.multi_cell(w, 7, '- High-performance system stress monitoring using psutil.\n- Premium CLI visualization utilizing the Rich library (Tables, Live displays).\n- Automated failure prediction (OOM, CPU Throttling).')
    pdf.ln(5)

    # Grading System
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '5. Code Health Grading', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', '', 11)
    pdf.multi_cell(w, 7, 'Aegis-Predict provides an instant health grade (A-F) for every scanned file based on industry-standard maintainability metrics, allowing developers to prioritize refactoring efforts effectively.')
    pdf.ln(5)

    # How it Works
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '6. System Architecture (How it Works)', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('helvetica', '', 11)
    pdf.multi_cell(w, 7, 'The Aegis-Predict ecosystem operates as a cohesive pipeline:')
    pdf.multi_cell(w, 7, '1. Scan Phase: The analyzer uses Python AST nodes to calculate complexity while Radon evaluates maintainability. Bandit simultaneously performs a multi-pass security audit of the source code.')
    pdf.multi_cell(w, 7, '2. Decision Phase: The system compares scans against health thresholds. If the Maintainability Index is low or critical vulnerabilities are found, the system triggers the predictive bug engine.')
    pdf.multi_cell(w, 7, '3. Healing Phase: The bug engine feeds the problematic code and the vulnerability report into the AI Healer (OpenAI or Gemini). The AI generates a logic-safe patch.')
    pdf.multi_cell(w, 7, '4. Reporting Phase: All results are served via a FastAPI dashboard or rendered in a premium CLI using Rich.')
    pdf.ln(5)

    # Technology Manifest
    pdf.set_font('helvetica', 'B', 14)
    pdf.cell(0, 10, '7. Technology Manifest', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    tech_data = [
        ("FastAPI", "Web framework providing the dashboard API."),
        ("Radon", "Calculates Cyclomatic Complexity and Maintainability Index."),
        ("Bandit", "Finds common security issues in Python code."),
        ("OpenAI / Gemini", "AI providers used for autonomous code healing."),
        ("Rich", "Premium CLI rendering for system simulations."),
        ("Psutil", "Real-time system resource monitoring (CPU/RAM)."),
        ("Loguru", "Structured, timestamped auditing of system events."),
        ("FPDF2", "Automated professional PDF report generation.")
    ]
    
    for lib, desc in tech_data:
        pdf.set_font('helvetica', 'B', 11)
        pdf.cell(35, 7, lib + ":", new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.set_font('helvetica', '', 11)
        pdf.cell(0, 7, desc, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    filename = 'Aegis_Predict_Features.pdf'
    pdf.output(filename)
    return filename

if __name__ == "__main__":
    print(f"Generating PDF report...")
    created_file = create_pdf()
    print(f"Report successfully saved to: {created_file}")

if __name__ == "__main__":
    print(f"Generating PDF report...")
    created_file = create_pdf()
    print(f"Report successfully saved to: {created_file}")
