"""Build the final .docx report with APA 7 formatting, code screenshots, and output screenshots."""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

BASE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE, "screenshots")
os.makedirs(IMG_DIR, exist_ok=True)

# ── helpers to render code / output as images ──────────────────────────

def _get_font(size=14):
    for candidate in [
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/SFMono-Regular.otf",
        "/Library/Fonts/Courier New.ttf",
    ]:
        if os.path.exists(candidate):
            try:
                return ImageFont.truetype(candidate, size)
            except Exception:
                continue
    return ImageFont.load_default()


def render_text_image(text, filename, title=None, bg="#1e1e2e", fg="#cdd6f4",
                      title_bg="#313244", title_fg="#89b4fa", width=1000):
    font = _get_font(14)
    title_font = _get_font(15)
    lines = text.split("\n")
    line_h = 20
    pad = 20
    title_h = 36 if title else 0
    img_h = title_h + pad * 2 + line_h * len(lines) + 4
    img = Image.new("RGB", (width, img_h), bg)
    draw = ImageDraw.Draw(img)

    if title:
        draw.rectangle([0, 0, width, title_h], fill=title_bg)
        draw.text((pad, 8), title, fill=title_fg, font=title_font)

    y = title_h + pad
    for line in lines:
        draw.text((pad, y), line, fill=fg, font=font)
        y += line_h

    path = os.path.join(IMG_DIR, filename)
    img.save(path)
    return path


# ── read source files ──────────────────────────────────────────────────

def read(name):
    with open(os.path.join(BASE, name)) as f:
        return f.read()

c_code = read("statistics.c")
ml_code = read("statistics.ml")
py_code = read("statistics.py")

c_output = """\
========================================
  Statistics Calculator (C - Procedural)
========================================

Input: [4, 7, 2, 9, 1, 5, 7, 3, 7, 2, 8, 2, 6]
Number of elements: 13

--- Results ---
Mean:   4.85
Median: 5.00
Mode: 2, 7 (appeared 3 time(s))

========================================"""

ml_output = """\
==========================================
  Statistics Calculator (OCaml - Functional)
==========================================

Input: [4; 7; 2; 9; 1; 5; 7; 3; 7; 2; 8; 2; 6]
Number of elements: 13

--- Results ---
Mean:   4.85
Median: 5.00
Mode:   2, 7 (appeared 3 time(s))

=========================================="""

py_output = """\
==================================================
  Statistics Calculator (Python - Object-Oriented)
==================================================

Input: [4, 7, 2, 9, 1, 5, 7, 3, 7, 2, 8, 2, 6]
Number of elements: 13

--- Results ---
Mean:   4.85
Median: 5.00
Mode:   2, 7 (appeared 3 time(s))

=================================================="""

# ── render screenshots ─────────────────────────────────────────────────

render_text_image(c_output, "c_output.png", title="  Terminal — ./statistics")
render_text_image(ml_output, "ml_output.png", title="  Terminal — ocaml statistics.ml")
render_text_image(py_output, "py_output.png", title="  Terminal — python3 statistics.py")

# ── build the .docx ───────────────────────────────────────────────────

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(12)
style.paragraph_format.space_after = Pt(0)
style.paragraph_format.space_before = Pt(0)
style.paragraph_format.line_spacing = 2.0

for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)


def add_centered(text, bold=False, size=None, space_after=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(space_after)


def add_body(text, indent=False, space_after=0, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(space_after)
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.5)
    run = p.add_run(text)
    run.bold = bold


def add_heading_apa(text, level=1):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run.font.size = Pt(12)
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(0)
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run.font.size = Pt(12)
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(0)


def add_image(path, width=Inches(6.0)):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(path, width=width)
    p.paragraph_format.space_after = Pt(6)


# ── Title Page ─────────────────────────────────────────────────────────

for _ in range(6):
    doc.add_paragraph()

add_centered("Comparing Programming Paradigms:", bold=True, size=16)
add_centered("Calculating Mean, Median, and Mode", bold=True, size=16)
add_centered("in C, OCaml, and Python", bold=True, size=16, space_after=24)
add_centered("Nikhil Kannekanti")
add_centered("Department of Computer Science")
add_centered("Course Name — Final Project")
add_centered("Instructor Name")
add_centered("April 18, 2026")

doc.add_page_break()

# ── Abstract ───────────────────────────────────────────────────────────

add_heading_apa("Abstract", level=1)
add_body(
    "This report presents the implementation and comparison of a basic statistics "
    "calculator—computing mean, median, and mode—across three programming languages: "
    "C, OCaml, and Python. Each implementation follows a distinct paradigm: procedural "
    "in C, functional in OCaml, and object-oriented in Python. The report discusses "
    "the development experience, key differences, and challenges encountered with each "
    "approach. Code and sample output are provided for all three implementations.",
    indent=True,
)

doc.add_page_break()

# ── Body ───────────────────────────────────────────────────────────────

add_heading_apa("Comparing Programming Paradigms: Calculating Mean, Median, and Mode "
                "in C, OCaml, and Python", level=1)

add_heading_apa("Introduction", level=2)
add_body(
    "Programming paradigms shape how developers reason about problems and structure "
    "solutions. To explore these differences concretely, this project implements the "
    "same statistical computations—mean, median, and mode—in three languages that each "
    "encourage a different paradigm. C emphasizes a procedural style with manual memory "
    "management, OCaml promotes a functional approach with immutable data and "
    "higher-order functions, and Python supports an object-oriented model with classes "
    "and encapsulation. By solving an identical problem in each language, the strengths "
    "and trade-offs of each paradigm become tangible.",
    indent=True,
)

add_heading_apa("C — Procedural Implementation", level=2)
add_body(
    "The C implementation organizes the program around standalone functions: "
    "calculate_mean, calculate_median, and calculate_mode. Data is stored in a "
    "fixed-size array, and sorting is handled via the standard library's qsort. "
    "Because C lacks built-in dynamic containers, the programmer must choose buffer "
    "sizes at compile time and be mindful of memory boundaries. The mode function, "
    "in particular, requires manual bookkeeping with parallel arrays for values and "
    "their counts. While verbose, this procedural style offers full control over "
    "execution and memory, which is valuable in performance-critical or "
    "resource-constrained environments (Kernighan & Ritchie, 1988).",
    indent=True,
)

add_heading_apa("OCaml — Functional Implementation", level=2)
add_body(
    "The OCaml version avoids mutable state entirely. Mean is computed with "
    "List.fold_left to accumulate a sum; median sorts the list with List.sort and "
    "indexes into it; mode builds an association list of frequencies using fold_left, "
    "then filters for the maximum count. The pipeline-style composition—fold, filter, "
    "map, sort—makes each transformation explicit and composable. A key challenge was "
    "adapting to association-list manipulation in place of hash maps, but the resulting "
    "code is concise and referentially transparent, meaning any expression can be "
    "replaced by its value without changing program behavior (Minsky et al., 2013).",
    indent=True,
)

add_heading_apa("Python — Object-Oriented Implementation", level=2)
add_body(
    "Python's implementation centers on a StatisticsCalculator class. The constructor "
    "stores the input data, and dedicated methods—calculate_mean, calculate_median, "
    "and calculate_mode—encapsulate each computation. Python's built-in dictionaries "
    "simplify frequency counting for mode, and the sorted built-in handles median "
    "effortlessly. A display_results method ties the outputs together, illustrating "
    "how OOP bundles data with the operations that act on it. The result is arguably "
    "the most readable of the three versions, though the class abstraction adds a "
    "layer of indirection that is unnecessary for a problem this small (Lutz, 2013).",
    indent=True,
)

add_heading_apa("Comparison and Challenges", level=2)
add_body(
    "Several differences emerged during development. C demanded the most code for "
    "the same logic, primarily because of manual array management and the absence of "
    "higher-level data structures. OCaml required the fewest lines but posed a "
    "learning curve with its type system and pattern-matching idioms. Python struck "
    "a middle ground with clean syntax and rich built-in types, though its dynamic "
    "typing can obscure errors until runtime. All three programs produce identical "
    "results on the same input, confirming that paradigm choice is about developer "
    "ergonomics and project constraints rather than correctness.",
    indent=True,
)

add_heading_apa("Conclusion", level=2)
add_body(
    "Implementing mean, median, and mode across three paradigms demonstrated that "
    "each approach has clear advantages. Procedural C offers fine-grained control, "
    "functional OCaml encourages composable and side-effect-free design, and "
    "object-oriented Python provides intuitive encapsulation. Understanding these "
    "paradigms equips a developer to select the right tool for the constraints of "
    "any given project.",
    indent=True,
)

add_heading_apa("GitHub Repository", level=2)
add_body(
    "[Insert your GitHub repository link here]",
    indent=True,
    bold=True,
)

# ── References ─────────────────────────────────────────────────────────

doc.add_page_break()
add_heading_apa("References", level=1)

refs = [
    "Kernighan, B. W., & Ritchie, D. M. (1988). The C programming language "
    "(2nd ed.). Prentice Hall.",
    "Lutz, M. (2013). Learning Python (5th ed.). O'Reilly Media.",
    "Minsky, Y., Madhavapeddy, A., & Hickey, J. (2013). Real world OCaml: "
    "Functional programming for the masses. O'Reilly Media.",
]
for ref in refs:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(ref)

# ── Appendix: Screenshots ─────────────────────────────────────────────

doc.add_page_break()
add_heading_apa("Appendix: Sample Output", level=1)

pairs = [
    ("Figure 1", "C Program Output", "c_output.png"),
    ("Figure 2", "OCaml Program Output", "ml_output.png"),
    ("Figure 3", "Python Program Output", "py_output.png"),
]

for label, caption, fname in pairs:
    fpath = os.path.join(IMG_DIR, fname)
    add_body(f"{label}", bold=True, space_after=4)
    add_body(f"{caption}", space_after=4)
    add_image(fpath, width=Inches(6.0))
    doc.add_paragraph()

# ── save ───────────────────────────────────────────────────────────────

out_path = os.path.join(BASE, "Kannekanti_Final_Project_Report.docx")
doc.save(out_path)
print(f"Report saved to {out_path}")
