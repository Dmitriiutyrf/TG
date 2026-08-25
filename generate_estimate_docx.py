import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_template_filled_docx():
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.6)
        section.right_margin = Inches(0.6)

    # Title Header
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("СМЕТНЫЙ РАСЧЕТ ПО РАЗДЕЛАМ ОБЪЕКТА")
    run_title.bold = True
    run_title.font.size = Pt(14)
    run_title.font.name = 'Calibri'
    run_title.font.color.rgb = RGBColor(31, 78, 121)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("Заполнено по требованиям РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ")
    run_sub.font.size = Pt(11)
    run_sub.font.italic = True
    run_sub.font.name = 'Calibri'
    run_sub.font.color.rgb = RGBColor(89, 89, 89)

    doc.add_paragraph()

    # Exact Table specified by user
    table_data = [
        ("1", "Автоматическая пожарная сигнализация (АПС)", "Монтаж системы (АПС) согласно требований РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ", "1", "шт", 1435400.0),
        ("2", "Оборудование и материалы", "Монтаж системы (АПС) (оборудование и материалы) согласно требований РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ", "1", "шт", 2545112.08),
        ("3", "Системы оповещения и управления эвакуацией людей при пожаре (СОУЭ)", "Монтаж системы (СОУЭ) согласно требований РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ", "1", "шт", 84500.0),
        ("4", "Оборудование и материалы", "Монтаж системы (СОУЭ) (оборудование и материалы) согласно требований РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ", "1", "шт", 114280.0),
        ("5", "Автоматическая установка пожаротушения (АУПТ) модульного типа (порошкового/газового)", "Монтаж системы (АУПТ) модульного типа (порошкового/газового) согласно требований РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ", "1", "шт", 1086600.0),
        ("6", "Оборудование и материалы", "Монтаж системы (АУПТ) (Оборудование и материалы) модульного типа (порошкового/газового) согласно требований РД. ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ", "1", "шт", 1133507.10),
        ("7", "Проведение пусконаладочных работ", "Пусконаладка I категории сложности, исполнительная документация, протоколы, ГСМ", "1", "шт", 362000.0),
        ("8", "Разработка и оформление декларации пожарной безопасности на объект Заказчика.", "Разработка и оформление декларации пожарной безопасности на объект Заказчика.", "1", "шт", "По договору"),
    ]

    table = doc.add_table(rows=1, cols=7)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    col_widths = [Inches(0.4), Inches(2.2), Inches(2.6), Inches(0.5), Inches(0.5), Inches(1.1), Inches(1.2)]
    headers = ["№", "Наименование раздела", "Требования / Описание", "Кол-во", "Ед.", "Цена, ₽", "Сумма, ₽"]

    hdr_cells = table.rows[0].cells
    for i, t in enumerate(headers):
        hdr_cells[i].width = col_widths[i]
        p = hdr_cells[i].paragraphs[0]
        p.text = t
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 3, 4] else (WD_ALIGN_PARAGRAPH.RIGHT if i >= 5 else WD_ALIGN_PARAGRAPH.LEFT)
        run = p.runs[0]
        run.bold = True
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(hdr_cells[i], "1F4E79")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=80, right=80)

    grand_total = 0.0

    for idx, row_item in enumerate(table_data):
        num_str, name, req, qty, unit, cost = row_item
        row_cells = table.add_row().cells
        bg_col = "F2F5F8" if idx % 2 == 1 else "FFFFFF"

        if isinstance(cost, (int, float)):
            grand_total += cost
            price_str = f"{cost:,.2f}".replace(",", " ").replace(".", ",")
            cost_str = f"{cost:,.2f}".replace(",", " ").replace(".", ",")
        else:
            price_str = str(cost)
            cost_str = str(cost)

        vals = [num_str, name, req, qty, unit, price_str, cost_str]
        aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT]

        for i, val in enumerate(vals):
            row_cells[i].width = col_widths[i]
            p = row_cells[i].paragraphs[0]
            p.text = val
            p.alignment = aligns[i]
            run = p.runs[0]
            run.font.size = Pt(9)
            run.font.name = 'Calibri'
            set_cell_background(row_cells[i], bg_col)
            set_cell_margins(row_cells[i], top=80, bottom=80, left=80, right=80)

    # Grand Total Row
    tot_cells = table.add_row().cells
    tot_cells[0].merge(tot_cells[5])
    p_tot = tot_cells[0].paragraphs[0]
    p_tot.text = "ИТОГО ПО ВСЕМ РАЗДЕЛАМ СМЕТЫ:"
    p_tot.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_tot = p_tot.runs[0]
    run_tot.bold = True
    run_tot.font.size = Pt(10)
    run_tot.font.color.rgb = RGBColor(31, 78, 121)
    set_cell_background(tot_cells[0], "B4C6E7")

    p_val = tot_cells[6].paragraphs[0]
    p_val.text = f"{grand_total:,.2f}".replace(",", " ").replace(".", ",")
    p_val.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_val = p_val.runs[0]
    run_val.bold = True
    run_val.font.size = Pt(10)
    run_val.font.color.rgb = RGBColor(31, 78, 121)
    set_cell_background(tot_cells[6], "B4C6E7")

    doc.save("Смета_по_шаблону.docx")
    doc.save("Смета_по_8_разделам.docx")
    doc.save("Смета_по_разделам.docx")
    doc.save("Смета.docx")
    print("Filled Word table document generated successfully.")

if __name__ == "__main__":
    create_template_filled_docx()
