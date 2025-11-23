from docx import Document as Docx
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_TABLE_DIRECTION
from docx.oxml import OxmlElement
import string
import random
import os
from pathlib import Path
import subprocess
import platform
from docx2pdf import convert as docx2pdf_convert
from typing import List

from utils.config import Config
from schemas.schemas import QuestionSchema

class Documents:
    @staticmethod
    def _create_name(pre:str="") -> str:
        """Create a name with an extension and prefix + random letters"""
        return f"{pre}_" + "".join(random.choice(string.ascii_lowercase) for _ in range(10))

    @staticmethod
    def _create_path(ext:str, pre:str="") -> str | bool:
        """Create a path with a name in the source output directory"""
        name = Documents._create_name(pre) + f".{ext}"
        directory = Path(__file__).parent.parent / Config.get()["source"]["output_dir"]
        while os.path.exists(directory / name):
            name = Documents._create_name(pre) + f".{ext}"
        return directory / name

    @staticmethod
    def set_b_nazanin_style(run, font_name="B Nazanin"):
        """Apply font with correct RTL settings."""
        run.font.name = font_name
        run.font.size = Pt(14)
        r = run._r
        r.rPr.rFonts.set(qn('w:ascii'), font_name)
        r.rPr.rFonts.set(qn('w:hAnsi'), font_name)
        r.rPr.rFonts.set(qn('w:cs'), font_name)
        r.rPr.rFonts.set(qn('w:eastAsia'), font_name)

    @staticmethod
    def make_paragraph_rtl(paragraph):
        """Force RTL direction + align RIGHT."""
        p = paragraph._p
        pPr = p.get_or_add_pPr()

        # RTL direction
        bidi = OxmlElement('w:bidi')
        bidi.set(qn('w:val'), '1')
        pPr.append(bidi)

        # Align right
        paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    @staticmethod
    def write_to_word(questions: List[QuestionSchema], output:str=None):
        doc = Docx()

        # Title
        title = doc.add_heading(f'{len(questions)} سوال از {questions[0].source}', level=1)
        Documents.make_paragraph_rtl(title)
        for run in title.runs:
            Documents.set_b_nazanin_style(run)

        # "Questions" heading
        hq = doc.add_heading('سوالات:', level=2)
        Documents.make_paragraph_rtl(hq)
        for run in hq.runs:
            Documents.set_b_nazanin_style(run)

        # Numbered question list
        for question in questions:
            q_p = doc.add_paragraph(style='List Number')
            Documents.make_paragraph_rtl(q_p)

            run_q = q_p.add_run(f"{question.question} ({question.difficulty_level})")
            Documents.set_b_nazanin_style(run_q)

            # Numbered choices list under each question
            for i, ch in enumerate(question.choices, start=1):
                ch_p = doc.add_paragraph()
                Documents.make_paragraph_rtl(ch_p)
                run_c = ch_p.add_run(f"\t{i} - {ch.value}")
                Documents.set_b_nazanin_style(run_c)

        doc.add_page_break()

        # "Key Answers" heading
        hka = doc.add_heading('پاسخ نامه کلیدی:', level=2)
        Documents.make_paragraph_rtl(hka)
        for run in hka.runs:
            Documents.set_b_nazanin_style(run)

        # Answers section
        answer_table = doc.add_table(rows=1, cols=4)
        head_table = answer_table.rows[0].cells
        for i, head in enumerate(head_table):
            head.text = "سوال" if i%2==0 else "گزینه"

        row_needed = int(len(questions) / 2)
        if len(questions) % 2 != 0:
            row_needed += 1

        for q_1, q_2 in zip(questions[0:row_needed], questions[row_needed:]):
            row = answer_table.add_row().cells
            row[0].text = str(q_1.id)
            row[1].text = str(q_1.correct_answer.id)
            row[2].text = str(q_2.id)
            row[3].text = str(q_2.correct_answer.id)

        if len(questions) % 2 != 0:
            row = answer_table.add_row().cells
            row[0].text = str(questions[row_needed-1].id)
            row[1].text = str(questions[row_needed-1].correct_answer.id)

        answer_table.style = 'Table Grid'
        answer_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        answer_table.table_direction = WD_TABLE_DIRECTION.RTL

        # "Annotated Answers" heading
        haa = doc.add_heading('پاسخ نامه تشریحی:', level=2)
        Documents.make_paragraph_rtl(haa)
        for run in haa.runs:
            Documents.set_b_nazanin_style(run)

        # Answers section
        for question in questions:
            p1 = doc.add_paragraph()
            Documents.make_paragraph_rtl(p1)
            run1 = p1.add_run(f"سوال {question.id} - گزینه صحیح: {question.correct_answer.id}")
            Documents.set_b_nazanin_style(run1)

            p2 = doc.add_paragraph(question.description)
            Documents.make_paragraph_rtl(p2)
            for run in p2.runs:
                Documents.set_b_nazanin_style(run)

            p3 = doc.add_paragraph(f"صفحه {question.page_number}")
            Documents.make_paragraph_rtl(p3)
            for run in p3.runs:
                Documents.set_b_nazanin_style(run)

        if output is None:
            name = Documents._create_name("questions")
            output = Documents._create_path("docx", name)

        doc.save(output)
        return output

    @staticmethod
    def convert_docx_to_pdf(docx_path: str) -> str:
        """Convert DOCX to PDF using docx2pdf or LibreOffice fallback."""
        pdf_path = str(docx_path).replace(".docx", ".pdf")

        # Try docx2pdf first (best quality, works on Windows & Mac)
        try:
            if platform.system() in ["Windows", "Darwin"]:  # Windows or macOS
                docx2pdf_convert(docx_path, pdf_path)
                return pdf_path
        except Exception:
            pass

        # Fallback: LibreOffice (works everywhere)
        try:
            subprocess.run([
                "libreoffice",
                "--headless",
                "--convert-to", "pdf",
                "--outdir", str(Path(pdf_path).parent),
                docx_path
            ], check=True)
            return pdf_path
        except Exception as e:
            raise Exception(f"PDF conversion failed: {e}")
