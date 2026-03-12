#!/usr/bin/env python3
"""
Modern CV for Osmar Rafael Garcia Marquez
Colors: Black, White, Light Gray (maintaining original scheme)
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch, mm
from reportlab.lib.colors import Color, black, white, HexColor
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import Paragraph, Frame, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

# ── Colors ──────────────────────────────────────────────────────────
BLACK = HexColor("#1a1a1a")
DARK_GRAY = HexColor("#2d2d2d")
MED_GRAY = HexColor("#555555")
LIGHT_GRAY = HexColor("#f0f0f0")
ACCENT_GRAY = HexColor("#e0e0e0")
SIDEBAR_BG = HexColor("#f2f2f2")
WHITE = white

# ── Page Setup ──────────────────────────────────────────────────────
PAGE_W, PAGE_H = letter  # 612 x 792
MARGIN = 40
SIDEBAR_W = 185
CONTENT_X = SIDEBAR_W + 20
CONTENT_W = PAGE_W - CONTENT_X - MARGIN

# ── Styles ──────────────────────────────────────────────────────────
style_name = ParagraphStyle('Name', fontName='Helvetica-Bold', fontSize=22, textColor=WHITE, leading=26)
style_subtitle = ParagraphStyle('Subtitle', fontName='Helvetica', fontSize=10, textColor=HexColor("#cccccc"), leading=14, spaceAfter=2)
style_section = ParagraphStyle('Section', fontName='Helvetica-Bold', fontSize=11, textColor=BLACK, leading=14, spaceBefore=6, spaceAfter=4)
style_sidebar_label = ParagraphStyle('SideLabel', fontName='Helvetica-Bold', fontSize=7.5, textColor=MED_GRAY, leading=10)
style_sidebar_value = ParagraphStyle('SideValue', fontName='Helvetica', fontSize=8, textColor=BLACK, leading=11)
style_year = ParagraphStyle('Year', fontName='Helvetica-Bold', fontSize=8, textColor=MED_GRAY, leading=10)
style_job_title = ParagraphStyle('JobTitle', fontName='Helvetica-Bold', fontSize=9, textColor=BLACK, leading=12)
style_company = ParagraphStyle('Company', fontName='Helvetica', fontSize=8.5, textColor=MED_GRAY, leading=11)
style_body = ParagraphStyle('Body', fontName='Helvetica', fontSize=8, textColor=DARK_GRAY, leading=11)
style_project = ParagraphStyle('Project', fontName='Helvetica', fontSize=7.5, textColor=DARK_GRAY, leading=10)
style_project_bold = ParagraphStyle('ProjectBold', fontName='Helvetica-Bold', fontSize=7.5, textColor=DARK_GRAY, leading=10)
style_course = ParagraphStyle('Course', fontName='Helvetica', fontSize=7.5, textColor=DARK_GRAY, leading=10)


class CVBuilder:
    def __init__(self, filename):
        self.c = canvas.Canvas(filename, pagesize=letter)
        self.c.setTitle("CV - Osmar Rafael Garcia Marquez")
        self.c.setAuthor("Osmar Rafael Garcia Marquez")
        self.page_num = 0
        self.y = PAGE_H - MARGIN  # current y position on content side

    def draw_sidebar_bg(self):
        """Draw the sidebar background"""
        self.c.setFillColor(SIDEBAR_BG)
        self.c.rect(0, 0, SIDEBAR_W, PAGE_H, fill=True, stroke=False)
        # thin accent line on sidebar edge
        self.c.setStrokeColor(ACCENT_GRAY)
        self.c.setLineWidth(0.5)
        self.c.line(SIDEBAR_W, 0, SIDEBAR_W, PAGE_H)

    def draw_header(self):
        """Draw the header bar with name"""
        header_h = 80
        # Black header bar across full width
        self.c.setFillColor(BLACK)
        self.c.rect(0, PAGE_H - header_h, PAGE_W, header_h, fill=True, stroke=False)

        # Name
        self.c.setFillColor(WHITE)
        self.c.setFont("Helvetica-Bold", 24)
        self.c.drawString(MARGIN + 10, PAGE_H - 40, "OSMAR RAFAEL")
        self.c.drawString(MARGIN + 10, PAGE_H - 64, "GARCÍA MÁRQUEZ")

        # Title on right
        self.c.setFont("Helvetica", 10)
        self.c.setFillColor(HexColor("#cccccc"))
        self.c.drawRightString(PAGE_W - MARGIN, PAGE_H - 40, "INGENIERO ELECTROMECÁNICO")
        self.c.setFont("Helvetica", 9)
        self.c.drawRightString(PAGE_W - MARGIN, PAGE_H - 55, "Mención Eléctrico")
        
        # Decorative line
        self.c.setStrokeColor(HexColor("#888888"))
        self.c.setLineWidth(0.5)
        self.c.line(PAGE_W - MARGIN - 200, PAGE_H - 46, PAGE_W - MARGIN - 1, PAGE_H - 46)

        return PAGE_H - header_h

    def draw_page_footer(self):
        """Draw footer with page number"""
        self.page_num += 1
        self.c.setFillColor(BLACK)
        self.c.rect(0, 0, PAGE_W, 25, fill=True, stroke=False)
        self.c.setFillColor(WHITE)
        self.c.setFont("Helvetica", 7)
        self.c.drawString(MARGIN, 9, "OSMAR GARCÍA MÁRQUEZ  |  CURRICULUM VITAE")
        self.c.drawRightString(PAGE_W - MARGIN, 9, f"Página {self.page_num}")

    def new_page(self, with_header=False):
        """Start a new page"""
        if self.page_num > 0:
            self.c.showPage()
        self.draw_sidebar_bg()
        if with_header:
            top = self.draw_header()
        else:
            top = PAGE_H - 30
        self.draw_page_footer()
        self.y = top - 15
        self.sidebar_y = top - 15
        return top

    # ── Sidebar Drawing ─────────────────────────────────────────────
    def draw_sidebar_section(self, title, y_start):
        """Draw a section title in the sidebar"""
        self.c.setFillColor(BLACK)
        self.c.setFont("Helvetica-Bold", 8.5)
        y = y_start
        # Section title with underline
        self.c.drawString(15, y, title.upper())
        y -= 3
        self.c.setStrokeColor(BLACK)
        self.c.setLineWidth(1)
        self.c.line(15, y, SIDEBAR_W - 15, y)
        y -= 12
        return y

    def draw_sidebar_item(self, label, value, y):
        """Draw a label-value pair in sidebar"""
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica-Bold", 6.5)
        self.c.drawString(15, y, label.upper())
        y -= 10
        self.c.setFillColor(BLACK)
        self.c.setFont("Helvetica", 8)
        # Handle multi-line values
        lines = value.split('\n')
        for line in lines:
            # Word wrap long lines
            words = line.split()
            current_line = ""
            for word in words:
                test = current_line + " " + word if current_line else word
                if self.c.stringWidth(test, "Helvetica", 8) > SIDEBAR_W - 35:
                    self.c.drawString(15, y, current_line)
                    y -= 10
                    current_line = word
                else:
                    current_line = test
            if current_line:
                self.c.drawString(15, y, current_line)
                y -= 10
        y -= 4
        return y

    def draw_sidebar_icon_item(self, icon_char, value, y):
        """Draw an item with a small circle bullet"""
        self.c.setFillColor(BLACK)
        self.c.circle(20, y + 3, 2, fill=True, stroke=False)
        self.c.setFont("Helvetica", 7.5)
        words = value.split()
        current_line = ""
        for word in words:
            test = current_line + " " + word if current_line else word
            if self.c.stringWidth(test, "Helvetica", 7.5) > SIDEBAR_W - 45:
                self.c.drawString(28, y, current_line)
                y -= 10
                current_line = word
            else:
                current_line = test
        if current_line:
            self.c.drawString(28, y, current_line)
            y -= 10
        y -= 2
        return y

    # ── Content Area Drawing ────────────────────────────────────────
    def draw_section_title(self, title):
        """Draw a section title in the main content area"""
        if self.y < 80:
            self.new_page()
        self.y -= 8
        self.c.setFillColor(BLACK)
        self.c.setFont("Helvetica-Bold", 11)
        self.c.drawString(CONTENT_X, self.y, title.upper())
        self.y -= 3
        # Underline
        self.c.setStrokeColor(BLACK)
        self.c.setLineWidth(1.2)
        self.c.line(CONTENT_X, self.y, PAGE_W - MARGIN, self.y)
        self.y -= 14
        # Thin secondary line
        self.c.setStrokeColor(ACCENT_GRAY)
        self.c.setLineWidth(0.3)
        self.c.line(CONTENT_X, self.y + 11, PAGE_W - MARGIN, self.y + 11)

    def draw_experience_entry(self, year, title, company, location):
        """Draw a work experience entry"""
        if self.y < 70:
            self.new_page()
        # Year on the left
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica-Bold", 8)
        self.c.drawString(CONTENT_X, self.y, year)
        # Title
        self.c.setFillColor(BLACK)
        self.c.setFont("Helvetica-Bold", 9)
        self.c.drawString(CONTENT_X + 90, self.y, title)
        self.y -= 12
        # Company & location
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica", 8)
        self.c.drawString(CONTENT_X + 90, self.y, f"{company}")
        self.y -= 10
        self.c.setFont("Helvetica", 7.5)
        self.c.drawString(CONTENT_X + 90, self.y, location)
        self.y -= 16

    def _measure_item_lines(self, text, max_w, font="Helvetica", size=6.8):
        """Count how many lines a text item needs given max width."""
        if self.c.stringWidth(text, font, size) <= max_w:
            return 1
        words = text.split()
        lines = 1
        current = ""
        for w in words:
            test = current + " " + w if current else w
            if self.c.stringWidth(test, font, size) > max_w:
                lines += 1
                current = w
            else:
                current = test
        return lines

    def _draw_wrapped_bullet(self, text, x, y, max_w, font="Helvetica", size=6.8):
        """Draw a bullet item with word wrapping. Returns new y."""
        self.c.setFillColor(BLACK)
        self.c.circle(x + 3, y + 2.5, 1.5, fill=True, stroke=False)
        self.c.setFillColor(DARK_GRAY)
        self.c.setFont(font, size)
        if self.c.stringWidth(text, font, size) <= max_w:
            self.c.drawString(x + 10, y, text)
            return y - 10
        words = text.split()
        current = ""
        first = True
        for w in words:
            test = current + " " + w if current else w
            if self.c.stringWidth(test, font, size) > max_w:
                draw_x = x + 10 if first else x + 10
                self.c.drawString(draw_x, y, current)
                y -= 9
                current = w
                first = False
            else:
                current = test
        if current:
            self.c.drawString(x + 10, y, current)
            y -= 10
        return y

    def draw_project_group(self, year, projects):
        """Draw a group of projects for a given year using single-column layout"""
        if self.y < 80:
            self.new_page()
        
        # Year header badge
        self.c.setFillColor(BLACK)
        self.c.rect(CONTENT_X, self.y - 2, 40, 14, fill=True, stroke=False)
        self.c.setFillColor(WHITE)
        self.c.setFont("Helvetica-Bold", 8)
        self.c.drawCentredString(CONTENT_X + 20, self.y + 1, str(year))
        self.y -= 18

        content_w = PAGE_W - MARGIN - CONTENT_X
        col_width = (content_w - 10) / 2
        col1_x = CONTENT_X
        col2_x = CONTENT_X + col_width + 10
        item_max_w = col_width - 15

        # Calculate line heights for each item to properly lay out two columns
        items_per_col = (len(projects) + 1) // 2
        
        # Compute y offsets for each column
        col1_items = projects[:items_per_col]
        col2_items = projects[items_per_col:]
        
        col1_offsets = []
        col2_offsets = []
        
        cy = 0
        for item in col1_items:
            col1_offsets.append(cy)
            n_lines = self._measure_item_lines(item, item_max_w)
            cy += n_lines * 9 + 1
        col1_total = cy
        
        cy = 0
        for item in col2_items:
            col2_offsets.append(cy)
            n_lines = self._measure_item_lines(item, item_max_w)
            cy += n_lines * 9 + 1
        col2_total = cy
        
        total_height = max(col1_total, col2_total)
        
        # Check if we need a new page
        if self.y - total_height < 40:
            self.new_page()
        
        start_y = self.y
        
        # Draw column 1
        for i, item in enumerate(col1_items):
            y = start_y - col1_offsets[i]
            self._draw_wrapped_bullet(item, col1_x, y, item_max_w)
        
        # Draw column 2
        for i, item in enumerate(col2_items):
            y = start_y - col2_offsets[i]
            self._draw_wrapped_bullet(item, col2_x, y, item_max_w)
        
        self.y = start_y - total_height - 6

    def draw_project_single(self, year, title, location):
        """Draw a single project entry"""
        if self.y < 55:
            self.new_page()
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica-Bold", 7.5)
        self.c.drawString(CONTENT_X, self.y, str(year))
        self.c.setFillColor(DARK_GRAY)
        self.c.setFont("Helvetica", 7.5)
        text = title
        max_w = PAGE_W - MARGIN - CONTENT_X - 50
        if self.c.stringWidth(text, "Helvetica", 7.5) > max_w:
            while self.c.stringWidth(text + "...", "Helvetica", 7.5) > max_w:
                text = text[:-1]
            text += "..."
        self.c.drawString(CONTENT_X + 35, self.y, text)
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica", 6.5)
        self.c.drawRightString(PAGE_W - MARGIN, self.y, location)
        self.y -= 12

    def draw_course_entry(self, year, title, institution):
        """Draw a course/certification entry"""
        if self.y < 55:
            self.new_page()
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica-Bold", 7.5)
        self.c.drawString(CONTENT_X, self.y, str(year))
        self.c.setFillColor(BLACK)
        self.c.setFont("Helvetica-Bold", 7.5)
        self.c.drawString(CONTENT_X + 35, self.y, title)
        self.y -= 10
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica", 7)
        self.c.drawString(CONTENT_X + 35, self.y, institution)
        self.y -= 13

    def draw_supervision_entry(self, year, title, location):
        """Draw a supervision/installation entry"""
        if self.y < 55:
            self.new_page()
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica-Bold", 7.5)
        self.c.drawString(CONTENT_X, self.y, str(year))
        self.c.setFillColor(DARK_GRAY)
        self.c.setFont("Helvetica", 7.5)
        # Handle long text
        text = title
        max_w = PAGE_W - MARGIN - CONTENT_X - 45
        x = CONTENT_X + 35
        if self.c.stringWidth(text, "Helvetica", 7.5) > max_w:
            # wrap
            words = text.split()
            line = ""
            first_line = True
            for w in words:
                test = line + " " + w if line else w
                if self.c.stringWidth(test, "Helvetica", 7.5) > max_w:
                    self.c.drawString(x, self.y, line)
                    self.y -= 10
                    line = w
                    first_line = False
                else:
                    line = test
            if line:
                self.c.drawString(x, self.y, line)
                self.y -= 10
        else:
            self.c.drawString(x, self.y, text)
            self.y -= 10
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica", 6.5)
        self.c.drawString(x, self.y, location)
        self.y -= 13

    def build(self):
        # ═══════════════════════════════════════════════════════════
        # PAGE 1 - Header + Personal Info sidebar + Experience
        # ═══════════════════════════════════════════════════════════
        self.new_page(with_header=True)

        # ── SIDEBAR: Personal Data ─────────────────────────────────
        sy = self.sidebar_y
        sy = self.draw_sidebar_section("DATOS PERSONALES", sy)
        sy = self.draw_sidebar_item("Nombre", "Osmar Rafael\nGarcía Márquez", sy)
        sy = self.draw_sidebar_item("Nacimiento", "12 de febrero, 1987", sy)
        sy = self.draw_sidebar_item("Nacionalidad", "Dominicana", sy)
        sy = self.draw_sidebar_item("Cédula", "001-1834029-8", sy)
        sy = self.draw_sidebar_item("Estado Civil", "Unión Libre", sy)
        sy = self.draw_sidebar_item("Teléfono", "809-518-0596", sy)
        sy = self.draw_sidebar_item("Celular", "809-405-9420", sy)
        sy = self.draw_sidebar_item("Dirección", "Calle Isla Cabritos #6,\nRes. Paseo del Parque,\nVilla Mella, Sto. Dgo. Norte", sy)

        sy -= 10
        sy = self.draw_sidebar_section("IDIOMAS", sy)
        sy = self.draw_sidebar_item("Español", "Lengua materna", sy)
        sy = self.draw_sidebar_item("Inglés", "Comprensión completa.\nExpresión oral intermedia.", sy)

        sy -= 10
        sy = self.draw_sidebar_section("FORMACIÓN ACADÉMICA", sy)
        self.c.setFillColor(BLACK)
        self.c.setFont("Helvetica-Bold", 8)
        self.c.drawString(15, sy, "Ing. Electromecánico")
        sy -= 10
        self.c.setFont("Helvetica-Bold", 7.5)
        self.c.drawString(15, sy, "Mención Eléctrico")
        sy -= 11
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica", 7)
        self.c.drawString(15, sy, "UASD | 2015")
        sy -= 10
        self.c.drawString(15, sy, "Universidad Autónoma de")
        sy -= 9
        self.c.drawString(15, sy, "Santo Domingo")

        # ── MAIN CONTENT: Trayectoria Profesional ──────────────────
        self.draw_section_title("TRAYECTORIA PROFESIONAL")

        self.draw_experience_entry(
            "2020 - Actual", "Desarrollo de Proyectos",
            "ORGM E.I.R.L.", "Distrito Nacional | República Dominicana")
        self.draw_experience_entry(
            "2014 - 2020", "Diseño y Supervisión de Proyectos",
            "ENNOVA S.R.L.", "Distrito Nacional | República Dominicana")
        self.draw_experience_entry(
            "2013 - 2014", "Diseño de Instalaciones Eléctricas",
            "INCONSERCA S.R.L.", "Distrito Nacional | República Dominicana")
        self.draw_experience_entry(
            "2013", "Diseño de Instalaciones Eléctricas",
            "CADELEC S.R.L.", "Distrito Nacional | República Dominicana")
        self.draw_experience_entry(
            "2012 - 2013", "Supervisión de Instalaciones Eléctricas",
            "CRUZLORA Y ASOC.", "Distrito Nacional | República Dominicana")

        # ── MAIN: Formación Complementaria ─────────────────────────
        self.draw_section_title("FORMACIÓN COMPLEMENTARIA")
        courses = [
            ("2022", "Desarrollador de Aplicaciones en Python", "Udemy"),
            ("2019", "Modelos de Presentación de Proyectos en 3D", "Lynda.com"),
            ("2016", "Diseño de Sistemas de Puesta a Tierra", "INPROCA SRL"),
            ("2015", "Revit Básico", "Lynda.com"),
            ("2014", "Microsoft Project 2013", "Lynda.com"),
            ("2013", "Dialux – Light Building Software", "—"),
            ("2013", "SKM Power Tools – DAPPER", "SKM TVMG"),
            ("2013", "Presto – Presupuesto y Medición", "Videos2brain"),
            ("2012", "Excel Avanzado para Ingenieros", "CODIA"),
            ("2012", "Electricista en PLC", "SENA"),
            ("2012", "Electricista en Controles Eléctricos", "INFOTEP"),
            ("2012", "AutoCAD", "Infiniteskills"),
            ("2011", "Electricidad Industrial", "INFOTEP"),
            ("2011", "Bobinado de Transformadores BT", "INFOTEP"),
            ("2011", "Electricidad Residencial", "INFOTEP"),
        ]
        for year, title, inst in courses:
            self.draw_course_entry(year, title, inst)

        # ═══════════════════════════════════════════════════════════
        # PAGES 2+ - Projects
        # ═══════════════════════════════════════════════════════════
        self.new_page()

        # Sidebar on project pages - key competencies
        sy = self.sidebar_y
        sy = self.draw_sidebar_section("COMPETENCIAS", sy)
        competencies = [
            "Diseño Eléctrico MT/BT",
            "Subestaciones de Alta Tensión",
            "Líneas de Transmisión",
            "Parques Solares Fotovoltaicos",
            "Parques Eólicos",
            "Sistemas de Climatización",
            "Supervisión de Obras",
            "Gestión de Aprobaciones",
            "Presupuestos y Mediciones",
            "Diseño de Puesta a Tierra",
            "Análisis de Sistemas Eléctricos",
            "AutoCAD / Revit / BricsCAD",
            "Dialux / SKM Power Tools",
            "Python / Automatización",
        ]
        for comp in competencies:
            sy = self.draw_sidebar_icon_item("•", comp, sy)

        sy -= 10
        sy = self.draw_sidebar_section("SOFTWARE", sy)
        software = [
            "AutoCAD", "Revit", "BricsCAD",
            "Dialux", "SKM Power Tools",
            "Microsoft Project", "Presto",
            "Python", "Excel Avanzado",
        ]
        for sw in software:
            sy = self.draw_sidebar_icon_item("•", sw, sy)

        # ── MAIN: Proyectos Destacados ─────────────────────────────
        self.draw_section_title("PARTICIPACIÓN EN DISEÑOS DESTACADOS")

        # 2025
        self.draw_project_group("2025", [
            "Diseño Eléctrico - Escuelas en Puerto Rico (INTEGRA PR)",
            "Diseño Electromecánico - Parque Solar Peravia I (Gran Escala)",
            "Diseño Electromecánico - Parque Solar Peravia II (Gran Escala)",
            "Diseño Electromecánico - Parque Solar Mirasol (Gran Escala)",
        ])

        # 2024
        self.draw_project_group("2024", [
            "Diseño Electromecánico - Proyecto Solar Rayo Fotovoltaico Mirasol",
            "Diseño Eléctrico - MINISO",
            "Diseño Eléctrico - SPORTLINE",
            "Diseño Electromecánico - Subestación Alta Tensión Payita",
        ])

        # 2023
        self.draw_project_group("2023", [
            "Diseño Electromecánico - Subestación Mirasol 138kV",
            "Gestión de Aprobación - Subestación Mirasol 138kV",
            "Diseño Eléctrico - Miniso Blue Mall",
            "Diseño Eléctrico - VITA NOVA (Higüey)",
            "Diseño Eléctrico - TAMAN FASE I y II (Higüey)",
            "Diseño Eléctrico - ZAYES I (Higüey)",
            "Diseño Eléctrico - Iglesia Adventista Central Linaje Real",
            "Diseño Eléctrico - MOON TOWER",
        ])

        # 2023 Residences
        self.draw_project_group("2023", [
            "Residencia Anny Williams",
            "Residencia Antoine Sosúa",
            "Residencia Anton Plantation",
            "Casa Billy Joel",
            "Casa Juan Bautista",
            "Casa Nizao",
            "Edificio Darlin",
            "Pamelyn Sánchez",
            "Rafael Santos",
            "Residencia Blanchery",
            "Residencia Moore",
            "Residencia Mirelsa",
            "Villa Caletón Cap Cana",
        ])

        # 2022
        self.draw_project_group("2022", [
            "Levantamiento Infraestructura - Alaska Planta I",
            "Diseño Eléctrico - Subestación Payita 138kV (Nagua)",
            "Diseño Eléctrico - Urb. Monte Verde (Puerto Plata)",
            "Diseño Electromecánico - Parque Solar Samaná",
            "Diseño Eléctrico - Kicks Megacentro",
            "Diseño Eléctrico - Sportline Colina Centro",
            "Diseño Eléctrico - Fideicomiso Des. Inmobiliario",
            "Diseño Eléctrico - Centro Comercial MINISO",
            "Traducciones Diseño - Expansión Terminal GAS AES Andrés",
        ])

        # 2022 Residences
        self.draw_project_group("2022", [
            "Residencia David", "Residencia Juanives",
            "Residencia Doralis", "Villa Yudry",
            "Residencia Victoria", "Residencia Frank",
            "Villa Henry", "Residencia Mindre",
            "Residencia Reinoso", "Residencia Rosalía",
            "Vivienda José Familia", "Vivienda Simone",
        ])

        # 2021
        self.draw_project_group("2021", [
            "Diseño LT Alta Tensión - Santana Solar (Baní)",
            "Diseño Expansión Subestación Cemex 138kV",
            "Memorias de Cálculo - PFV Calabaza Fase I (Azua)",
            "Diseño Electromecánico - Parque Solar Los Negros",
            "Diseño Electromec. - Subestación y LT LAESA 138kV",
            "Vista Cana (Punta Cana)",
            "Plaza Napolis (Santo Domingo)",
            "Diseño Eléctrico - Local Kicks Agora",
        ])

        # 2021 Residences
        self.draw_project_group("2021", [
            "Vivienda Monte Bravo", "Casa Francisca",
            "Casa Kenia", "Casa Aleyda",
            "Vivienda José Felipe", "Vivienda Luis Elías",
            "Vivienda de la Rosa", "Proyecto Gabriela",
            "Viv. Daniel Paulino Castillo", "Apartamento David",
            "Apartamentos Jaquelin", "Apartamentos Jhorleny",
            "Residencia Melba", "Residencia Refelito",
            "Residencia Carlos", "Residencia Thomas",
            "Villa la Mulata", "Villa Loma Mirona",
        ])

        # 2020
        self.draw_project_group("2020", [
            "Diseño Electromecánico - Subestación Girasol 138kV (Barahona)",
            "Diseño Electromecánico - Subestación Block Khoury 69kV",
        ])

        # 2019
        self.draw_project_group("2019", [
            "Diseño Electromecánico - Parque Eólico Jasper 138kV (Pto. Plata)",
        ])

        # 2018
        self.draw_project_group("2018", [
            "Diseño Electromecánico - Parque Solar Canoa 69kV (Barahona)",
        ])

        # 2017
        self.draw_project_group("2017", [
            "Monte Grande - Centro Poblado (Azua)",
            "Diseño Electromecánico - Parque Eólico Matafongo 138kV (Baní)",
        ])

        # 2015
        self.draw_project_group("2015", [
            "Rediseño Sistema Eléctrico AILA - AERODOM",
        ])

        # 2014
        self.draw_project_group("2014", [
            "Rediseño Sistema Eléctrico AILA - AERODOM",
            "Aprobación y Supervisión Repotenciación Subestación 69kV - ZF Víctor Espaillat",
            "Sistema de Climatización - Fac. Ingeniería y Medicina PUCMM",
        ])

        # 2013
        self.draw_project_group("2013", [
            "Ampliación Parque ZF Industrial Víctor Espaillat Mera",
            "Proyecto Readecuación La Nueva Barquita",
            "Torre Residencial Tapia Brea",
            "Torre Residencial Hábitat Senior",
            "Almacén Cesar Iglesias (San Pedro de Macorís)",
            "Remodelación Cotojulica Zona Industrial",
            "Torre Residencial Retiro 7",
            "Interconexión Melcon VII, VIII y Torre LB2",
            "Parque Recreativo San Pedro de Macorís",
            "Laboratorio Planta Aceites - Cesar Iglesias",
        ])

        # ═══════════════════════════════════════════════════════════
        # INSTALLATIONS & SUPERVISIONS (continues on current page)
        # ═══════════════════════════════════════════════════════════
        # Add some spacing
        self.y -= 10
        
        # If too little space, start new page
        if self.y < 200:
            self.new_page()
        
        # Draw sidebar content for this section area
        sy = self.y
        sy = self.draw_sidebar_section("SECTORES", sy)
        sectors = [
            "Energía Renovable",
            "Subestaciones Eléctricas",
            "Comercial / Retail",
            "Residencial",
            "Industrial",
            "Institucional / Educativo",
            "Hotelería",
            "Infraestructura Pública",
        ]
        for s in sectors:
            sy = self.draw_sidebar_icon_item("•", s, sy)

        sy -= 10
        sy = self.draw_sidebar_section("REFERENCIAS", sy)
        self.c.setFillColor(MED_GRAY)
        self.c.setFont("Helvetica", 7.5)
        self.c.drawString(15, sy, "Disponibles bajo solicitud")

        # Main content - Installations & Supervisions
        self.draw_section_title("PARTICIPACIÓN EN INSTALACIONES Y SUPERVISIONES")

        supervisions = [
            ("2025", "Instalaciones Eléctricas y A/A - MINISO Galería 360", "República Dominicana"),
            ("2024", "Ampliación de Subestación Metropolitana", "República Dominicana"),
            ("2024", "Ampliación de Subestación Arroyo Hondo", "República Dominicana"),
            ("2023", "Instalaciones Eléctricas y A/A - Miniso Blue Mall (Abastek Marketing)", "República Dominicana"),
            ("2023", "Instalaciones Eléctricas de Emergencia - BON AGROINDUSTRIAL", "República Dominicana"),
            ("2023", "Inspección y Pruebas Mantenimiento Subestación Monte Cristi (F&S Solar)", "Monte Cristi"),
            ("2022", "Ejecución Infraestructura Eléctrica Transformadores Secos - Hotel Radisson", "Santo Domingo"),
            ("2022", "Ejecución Infraestructura Eléctrica - Kicks Megacentro", "Santo Domingo"),
            ("2021", "Cambio de Tensión 208 a 480 Infraestructura MT/BT - Hotel Radisson", "Santo Domingo"),
            ("2017", "Supervisión de Construcción - Parque Eólico Matafongo", "Baní"),
            ("2015", "Instalación Sistema Distribución MT - Quala Dominicana", "San Cristóbal"),
            ("2015", "Levantamiento Infraestructura Eléctrica y Climatización - Parque Cibernético SD", "Santo Domingo"),
            ("2015", "Instalación Chiller 200 Ton. - Parque Cibernético SD", "Santo Domingo"),
            ("2014", "Supervisión Instalaciones Eléctricas - Ampliación Parque Industrial V. Espaillat Mera", "Santiago"),
            ("2013", "Supervisión Instalaciones Eléctricas - Edificio Administrativo UASD", "Santo Domingo"),
            ("2012", "Supervisión Instalaciones Eléctricas - Edificio Tecnológico UASD", "Santo Domingo"),
        ]

        for year, title, location in supervisions:
            self.draw_supervision_entry(year, title, location)

        # ── Save ───────────────────────────────────────────────────
        self.c.save()


# ── Build the CV ────────────────────────────────────────────────────
output_path = "/home/claude/ORGM_CV_2025.pdf"
cv = CVBuilder(output_path)
cv.build()
print(f"CV created: {output_path}")
