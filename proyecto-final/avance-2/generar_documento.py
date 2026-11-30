from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import (Image as RLImage, KeepTogether, PageBreak, Paragraph,
                                Preformatted, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

pdfmetrics.registerFontFamily(
    "Times-Roman",
    normal="Times-Roman",
    bold="Times-Bold",
    italic="Times-Italic",
    boldItalic="Times-BoldItalic",
)

BASE = Path(__file__).resolve().parent
CAP = BASE / "capturas"
LOGO = Path("/home/roger/Proyectos/personal/parcial_web_semantica/logo_web.png")
OUT = BASE / "AVANCE_2_PROYECTO_FINAL_WSO.pdf"

styles = getSampleStyleSheet()
h1 = ParagraphStyle(
    "h1_times",
    parent=styles["Heading1"],
    fontName="Times-Bold",
    fontSize=15,
    leading=19,
    spaceBefore=10,
    spaceAfter=6,
    keepWithNext=1,
)
h2 = ParagraphStyle(
    "h2_times",
    parent=styles["Heading2"],
    fontName="Times-Bold",
    fontSize=13,
    leading=17,
    spaceBefore=8,
    spaceAfter=4,
    keepWithNext=1,
)
normal = ParagraphStyle(
    "normal",
    parent=styles["Normal"],
    fontName="Times-Roman",
    fontSize=12,
    leading=17.5,
    alignment=TA_JUSTIFY,
    spaceAfter=7,
)
bullet_s = ParagraphStyle(
    "bullet_s",
    parent=normal,
    leftIndent=16,
    firstLineIndent=-9,
    spaceAfter=5,
)
code_style = ParagraphStyle(
    "code",
    parent=styles["Code"],
    fontName="Courier",
    fontSize=8.2,
    leading=11.0,
    leftIndent=8,
    backColor=HexColor("#f6f8fa"),
)
center = ParagraphStyle(
    "center",
    parent=styles["Normal"],
    fontName="Times-Roman",
    fontSize=12,
    alignment=TA_CENTER,
    leading=17,
)
title_big = ParagraphStyle(
    "title_big",
    parent=styles["Title"],
    fontName="Times-Bold",
    alignment=TA_CENTER,
    fontSize=19,
    leading=24,
)
univ = ParagraphStyle(
    "univ",
    parent=styles["Normal"],
    fontName="Times-Roman",
    alignment=TA_CENTER,
    fontSize=13.5,
    leading=17,
)
caption = ParagraphStyle(
    "caption",
    parent=styles["Normal"],
    fontName="Times-Italic",
    fontSize=9.5,
    leading=12.5,
    alignment=TA_CENTER,
    textColor=HexColor("#555555"),
    spaceBefore=3,
    spaceAfter=10,
)
cell_s = ParagraphStyle("cell", parent=styles["Normal"], fontName="Times-Roman", fontSize=9.2, leading=12)
cell_bold = ParagraphStyle("cell_b", parent=cell_s, fontName="Times-Bold")


def add_page_number(canvas, doc):
    page_num = canvas.getPageNumber()
    if page_num == 1:
        return
    canvas.saveState()
    canvas.setFont("Times-Roman", 9.5)
    canvas.setFillColor(HexColor("#666666"))
    canvas.drawRightString(A4[0] - 2.0 * cm, 1.2 * cm, f"Página {page_num}")
    canvas.drawString(2.0 * cm, 1.2 * cm, "Web Semántica y Ontologías — Avance 2 del Proyecto Final")
    canvas.restoreState()


doc = SimpleDocTemplate(
    str(OUT),
    pagesize=A4,
    topMargin=1.85 * cm,
    bottomMargin=1.85 * cm,
    leftMargin=2.0 * cm,
    rightMargin=2.0 * cm,
    title="Avance 2 del Proyecto Final - Web Semántica y Ontologías",
    author="Marco Gabriel Macedo Torres, Favio Andre Solorzano Vilca, Roger Euclides Infa Sanchez",
)

story = []
A = story.append


def imagen_ajustada(path: Path, max_ancho_cm: float, max_alto_cm: float | None = None) -> RLImage:
    iw, ih = ImageReader(str(path)).getSize()
    ancho = max_ancho_cm * cm
    alto = ancho * ih / iw
    if max_alto_cm is not None and alto > max_alto_cm * cm:
        alto = max_alto_cm * cm
        ancho = alto * iw / ih
    return RLImage(str(path), width=ancho, height=alto)


def figura(path: Path, max_ancho_cm: float, max_alto_cm: float | None, pie: str):
    A(KeepTogether([
        imagen_ajustada(path, max_ancho_cm, max_alto_cm),
        Paragraph(pie, caption),
    ]))


def tabla_estilizada(filas, col_widths):
    t = Table(filas, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#9a9a9a")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#e9edf2")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


# ------------------------------------------------------------------ Carátula
A(Spacer(1, 0.7 * cm))
A(RLImage(str(LOGO), width=4.6 * cm, height=4.6 * cm, kind="proportional"))
A(Spacer(1, 0.6 * cm))
A(Paragraph("UNIVERSIDAD LA SALLE", univ))
A(Paragraph("FACULTAD DE INGENIERÍA Y ARQUITECTURA", univ))
A(Paragraph("CARRERA PROFESIONAL DE INGENIERÍA DE SOFTWARE", univ))
A(Spacer(1, 0.9 * cm))
A(Paragraph("AVANCE 2 DEL PROYECTO FINAL:<br/>DISEÑO SEMÁNTICO Y GENERACIÓN DE ENLACES RDF", title_big))
A(Spacer(1, 0.3 * cm))
A(Paragraph("Ontología OWL 2, representación Turtle, pruebas con RDFLib/SPARQL y alineación con Schema.org, DBpedia y Wikidata para el dominio de Videojuegos", center))
A(Spacer(1, 0.9 * cm))

datos = [
    ["Integrantes:", "Marco Gabriel Macedo Torres\nFavio Andre Solorzano Vilca\nRoger Euclides Infa Sanchez"],
    ["Curso:", "Web Semántica y Ontologías"],
    ["Docente:", "Josue Miguel Flores Parra"],
    ["Fecha:", "30-11-2026"],
]
td = Table(datos, colWidths=[4.2 * cm, 10.2 * cm])
td.setStyle(TableStyle([
    ("FONTNAME", (0, 0), (-1, -1), "Times-Roman"),
    ("ALIGN", (0, 0), (0, -1), "RIGHT"),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("FONTSIZE", (0, 0), (-1, -1), 12),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
A(td)
A(PageBreak())

# ------------------------------------------------------------------ 1. Descripción de la ontología
A(Paragraph("1. Descripción de la Ontología Desarrollada", h1))
A(Paragraph(
    "En continuidad directa con la propuesta presentada en la semana 13 (dominio de <b>Industria y "
    "Catálogo de Videojuegos</b>), se construyó la ontología inicial bajo el estándar <b>OWL 2</b> en "
    "el espacio de nombres <font face='Courier'>http://ejemplo.org/ontologia/videojuegos#</font> "
    "(prefijo <font face='Courier'>vg:</font>). La ontología se distribuye en dos serializaciones "
    "semánticamente idénticas (254 tripletas base): <font face='Courier'>videojuegos.owl</font> "
    "(RDF/XML compatible con Protégé) y <font face='Courier'>videojuegos.ttl</font> (Turtle).", normal))

# ------------------------------------------------------------------ 2. Clases, propiedades e individuos
A(Paragraph("2. Clases, Propiedades e Individuos", h1))
A(Paragraph(
    "Se modelaron las <b>6 clases principales</b> definidas en el diseño conceptual, conectadas por "
    "<b>6 propiedades de objeto</b> y descritas mediante <b>16 propiedades de datos</b> con tipos XSD "
    "explícitos (<font face='Courier'>xsd:string</font>, <font face='Courier'>xsd:integer</font> y "
    "<font face='Courier'>xsd:float</font>):", normal))

clases_rows = [
    [Paragraph("<b>Clase OWL</b>", cell_bold), Paragraph("<b>Propiedades de datos</b>", cell_bold),
     Paragraph("<b>Individuos creados</b>", cell_bold)],
    [Paragraph("<font face='Courier'>vg:Videojuego</font>", cell_s),
     Paragraph("titulo, anioLanzamiento, clasificacionESRB, puntuacionMetacritic", cell_s),
     Paragraph("TheLegendOfZeldaBOTW, TheLegendOfZeldaTOTK, EldenRing, HollowKnight, TheWitcher3", cell_s)],
    [Paragraph("<font face='Courier'>vg:EstudioDesarrollador</font>", cell_s),
     Paragraph("nombreEstudio, paisOrigen, anioFundacion", cell_s),
     Paragraph("NintendoEPD, FromSoftware, TeamCherry, CDProjektRed", cell_s)],
    [Paragraph("<font face='Courier'>vg:Distribuidora</font>", cell_s),
     Paragraph("nombreDistribuidora, sedePrincipal", cell_s),
     Paragraph("Nintendo, BandaiNamco, TeamCherryPub, CDProjekt", cell_s)],
    [Paragraph("<font face='Courier'>vg:Plataforma</font>", cell_s),
     Paragraph("nombrePlataforma, fabricante, generacion", cell_s),
     Paragraph("NintendoSwitch, PC, PlayStation5", cell_s)],
    [Paragraph("<font face='Courier'>vg:Genero</font>", cell_s),
     Paragraph("nombreGenero, descripcion", cell_s),
     Paragraph("AccionAventura, RPG, Metroidvania", cell_s)],
    [Paragraph("<font face='Courier'>vg:Franquicia</font>", cell_s),
     Paragraph("nombreFranquicia, creador", cell_s),
     Paragraph("TheLegendOfZelda, TheWitcher", cell_s)],
]
A(tabla_estilizada(clases_rows, [4.2 * cm, 6.2 * cm, 6.6 * cm]))
A(Paragraph("Tabla 1. Resumen de las 6 clases, 16 propiedades de datos y 21 individuos modelados.", caption))

A(Paragraph(
    "Las <b>6 propiedades de objeto</b> articulan las relaciones del grafo: "
    "<font face='Courier'>vg:esDesarrolladoPor</font>, <font face='Courier'>vg:esPublicadoPor</font>, "
    "<font face='Courier'>vg:estaDisponibleEn</font>, <font face='Courier'>vg:perteneceAGenero</font>, "
    "<font face='Courier'>vg:formaParteDe</font> y la relación reflexiva "
    "<font face='Courier'>vg:esSecuelaDe</font> (declarada como <font face='Courier'>owl:IrreflexiveProperty</font> "
    "y <font face='Courier'>owl:AsymmetricProperty</font> para impedir que un juego sea secuela de sí mismo o "
    "de forma bidireccional, demostrada entre <i>Tears of the Kingdom</i> y <i>Breath of the Wild</i>).", normal))

# ------------------------------------------------------------------ 3. Prueba con Python y RDFLib
A(PageBreak())
A(Paragraph("3. Prueba Realizada con Python y RDFLib", h1))
A(Paragraph(
    "Se implementó el script <font face='Courier'>prueba_rdflib.py</font> utilizando <b>Python 3.14</b> "
    "y <b>RDFLib 7.6.0</b> para validar el ciclo completo de carga, serialización OWL/XML, exploración "
    "del grafo y ejecución de <b>cuatro consultas SPARQL</b>: (1) búsqueda multicriterio de videojuegos "
    "con Metacritic &ge; 90 cruzando estudio y género; (2) detección de relaciones de secuela y franquicia; "
    "(3) recuperación de correspondencias de <i>Schema Alignment</i>; y (4) listado de enlaces "
    "<font face='Courier'>owl:sameAs</font> hacia Wikidata.", normal))

figura(CAP / "01-ejecucion-rdflib.png", 16.8, 13.0,
       "Figura 1. Captura real de consola: ejecución de prueba_rdflib.py (270 tripletas totales y 4 consultas SPARQL).")

# ------------------------------------------------------------------ 4. Alineación y enlaces RDF
A(PageBreak())
A(Paragraph("4. Justificación Semántica de Alineación y Enlaces RDF", h1))
A(Paragraph(
    "En el archivo independiente <font face='Courier'>enlaces_alineacion.ttl</font> se separaron "
    "explícitamente las declaraciones de <b>Schema Alignment</b> (nivel terminológico TBox) y de "
    "<b>RDF Link Generation</b> (nivel asertivo ABox), aplicando criterios estrictos de equivalencia:", normal))

A(Paragraph(
    "• <b>Equivalencias de clases (<font face='Courier'>owl:equivalentClass</font>):</b> "
    "<font face='Courier'>vg:Videojuego</font> se alineó con <font face='Courier'>schema:VideoGame</font> "
    "y <font face='Courier'>dbo:VideoGame</font>, y <font face='Courier'>vg:Genero</font> con "
    "<font face='Courier'>dbo:Genre</font>, porque representan exactamente el mismo concepto del dominio.", bullet_s))
A(Paragraph(
    "• <b>Subsumción en lugar de equivalencia (<font face='Courier'>rdfs:subClassOf</font>):</b> "
    "<b>No</b> se declaró <font face='Courier'>owl:equivalentClass</font> entre "
    "<font face='Courier'>vg:EstudioDesarrollador</font> o <font face='Courier'>vg:Distribuidora</font> "
    "y <font face='Courier'>schema:Organization</font>, ya que toda distribuidora es una organización, "
    "pero no toda organización es una distribuidora de videojuegos. Lo mismo aplica a "
    "<font face='Courier'>vg:Franquicia rdfs:subClassOf schema:CreativeWorkSeries</font>.", bullet_s))
A(Paragraph(
    "• <b>Equivalencias de propiedades (<font face='Courier'>owl:equivalentProperty</font>):</b> "
    "<font face='Courier'>vg:esPublicadoPor</font> &equiv; <font face='Courier'>schema:publisher</font>, "
    "<font face='Courier'>vg:estaDisponibleEn</font> &equiv; <font face='Courier'>schema:gamePlatform</font> "
    "y <font face='Courier'>vg:titulo</font> &equiv; <font face='Courier'>schema:name</font>.", bullet_s))
A(Paragraph(
    "• <b>Enlaces de identidad (<font face='Courier'>owl:sameAs</font>):</b> Se generaron <b>7 enlaces</b> "
    "hacia URIs verificadas en Wikidata (<font face='Courier'>wd:Q17185964</font>, "
    "<font face='Courier'>wd:Q64577191</font>, <font face='Courier'>wd:Q64826862</font>, "
    "<font face='Courier'>wd:Q29300592</font>, <font face='Courier'>wd:Q4267401</font>, "
    "<font face='Courier'>wd:Q2414469</font> y <font face='Courier'>wd:Q8093</font>), habilitando "
    "futuras consultas federadas <font face='Courier'>SERVICE</font> sin duplicar metadatos locales.", bullet_s))

figura(CAP / "02-grafo-ontologia.png", 16.8, 9.2,
       "Figura 2. Resumen visual del modelo semántico, alineación de esquemas y enlaces owl:sameAs verificados.")

figura(CAP / "03-enlaces-ttl.png", 16.8, 8.2,
       "Figura 3. Captura real del archivo enlaces_alineacion.ttl con las correspondencias OWL/RDFS y Wikidata.")

doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
print("Documento generado:", OUT)
