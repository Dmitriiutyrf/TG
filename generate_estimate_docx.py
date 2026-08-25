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

def create_estimate_docx(output_filename="Смета_по_разделам.docx"):
    doc = docx.Document()

    # Set page margins
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.6)
        section.right_margin = Inches(0.6)

    # Title Header
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("СВОДНЫЙ ЛОКАЛЬНЫЙ СМЕТНЫЙ РАСЧЕТ\n(Монтажные работы, Пусконаладка, Оборудование и Материалы)")
    run_title.bold = True
    run_title.font.size = Pt(14)
    run_title.font.name = 'Calibri'
    run_title.font.color.rgb = RGBColor(31, 78, 121)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("согласно требований РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ")
    run_sub.font.size = Pt(11)
    run_sub.font.italic = True
    run_sub.font.name = 'Calibri'
    run_sub.font.color.rgb = RGBColor(89, 89, 89)

    doc.add_paragraph() # Spacing

    # Section 1: Монтаж приборов и питания (АПС/СКУД)
    works_sec1 = [
        ("1", "Монтаж ППКУП «Сириус»", "шт.", 1, 12000.0),
        ("2", "Монтаж и подключение пульта С2000-М", "шт.", 1, 5000.0),
        ("3", "Монтаж и подключение С2000-КДЛ-С", "шт.", 1, 5000.0),
        ("4", "Монтаж и подключение С2000-КПБ", "шт.", 12, 4000.0),
        ("5", "Монтаж и подключение С2000-СП2 исп.03", "шт.", 17, 3000.0),
        ("6", "Монтаж и подключение С2000-БКИ", "шт.", 5, 4000.0),
        ("7", "Монтаж и подключение С2000-АР2", "шт.", 2, 2500.0),
        ("8", "Монтаж и подключение «Сигнал-10»", "шт.", 1, 5000.0),
        ("9", "Монтаж и подключение С2000-РПИ исп.02", "шт.", 4, 3500.0),
        ("10", "Монтаж наружной антенны REMO BAS-2301 с кронштейном", "шт.", 4, 3500.0),
        ("11", "Установка переходника RP-SMA / SMA", "шт.", 4, 400.0),
        ("12", "Монтаж соединителя SMA-male", "шт.", 4, 400.0),
        ("13", "Монтаж соединителя SMA-female", "шт.", 4, 400.0),
        ("14", "Прокладка и оконцевание RG-58", "м", 40, 120.0),
        ("15", "Монтаж и подключение С2000-2", "шт.", 4, 4000.0),
        ("16", "Монтаж ШПС-24 исп.12 с внутренней компоновкой", "шт.", 4, 8000.0),
        ("17", "Установка АКБ 12 В, 17 А·ч", "шт.", 14, 600.0),
        ("18", "Монтаж и подключение РИП-24 исп.56", "шт.", 3, 6000.0),
        ("19", "Установка АКБ 12 В, 26 А·ч", "шт.", 4, 800.0),
        ("20", "Установка АКБ 12 В, 40 А·ч", "шт.", 2, 1000.0),
        ("21", "Монтаж и подключение РИП-24 исп.51", "шт.", 3, 4500.0),
        ("22", "Монтаж и подключение РИП-12 исп.15", "шт.", 4, 4000.0),
        ("23", "Установка АКБ 12 В, 7 А·ч", "шт.", 14, 500.0),
        ("24", "Монтаж устройства коммутационного УК-ВК исп.14", "шт.", 2, 2500.0),
    ]

    # Section 2: Монтаж СПС и СОУЭ
    works_sec2 = [
        ("25", "Монтаж адресного дымового извещателя ДИП-34А-04", "шт.", 68, 1100.0),
        ("26", "Монтаж адресного ручного извещателя ИПР-513-3АМ", "шт.", 17, 1000.0),
        ("27", "Монтаж адресного теплового извещателя С2000-ИП-03", "шт.", 3, 1100.0),
        ("28", "Монтаж термокабеля ИП 102-2Х2 ДПТ-R, включая крепление", "м", 600, 230.0),
        ("29", "Монтаж блока сопряжения БС(А)", "шт.", 3, 4000.0),
        ("30", "Монтаж адресного устройства дистанционного пуска УДП 513-3АМ-С", "шт.", 6, 1200.0),
        ("31", "Монтаж адресного извещателя пламени С2000-Спектрон-608", "шт.", 2, 4500.0),
        ("32", "Монтаж адресного магнитоконтактного извещателя С2000-СМК", "шт.", 11, 1000.0),
        ("33", "Монтаж звукового оповещателя «Марс-24-ЗП»", "шт.", 49, 1100.0),
        ("34", "Монтаж светового оповещателя «Кристалл-24 Выход»", "шт.", 21, 900.0),
        ("35", "Монтаж светового оповещателя «Кристалл-24 Стрелка влево»", "шт.", 1, 900.0),
        ("36", "Монтаж светового оповещателя «Кристалл-24 Стрелка вправо»", "шт.", 1, 900.0),
        ("37", "Монтаж табло «Кристалл-24 Порошок уходи»", "шт.", 9, 1000.0),
        ("38", "Монтаж табло «Кристалл-24 Порошок не входи»", "шт.", 3, 1000.0),
        ("39", "Монтаж табло «Кристалл-24 Автоматика отключена»", "шт.", 3, 1000.0),
        ("40", "Монтаж уличного табло «Сфера Порошок не входи», IP66", "шт.", 5, 2200.0),
        ("41", "Монтаж уличного табло «Сфера Автоматика отключена», IP66", "шт.", 5, 2200.0),
    ]

    # Section 3: Монтаж Порошковое пожаротушение и СКУД
    works_sec3 = [
        ("42", "Монтаж МПП «Тунгус-9», подключение и маркировка", "шт.", 38, 4500.0),
        ("43", "Установка комплекта МК-1 ШПС", "шт.", 2, 1200.0),
        ("44", "Установка потолочного комплекта МК-3", "шт.", 33, 900.0),
        ("45", "Монтаж считывателя PROXY-4E", "шт.", 7, 1800.0),
        ("46", "Монтаж кнопки выхода EXIT 500", "шт.", 7, 700.0),
        ("47", "Монтаж электромагнитного замка TS-ML300-RU2", "шт.", 7, 3200.0),
        ("48", "Монтаж магнитоконтактного извещателя ИО 102-40 Б3М", "шт.", 7, 900.0),
        ("49", "Монтаж доводчика VIZIT-DC505S ARCTIC", "шт.", 7, 2500.0),
        ("50", "Программирование и выдача карты Falcon Eye EM-Marine", "шт.", 20, 150.0),
        ("51", "Огнезаделка проходок пеной DN1201", "шт.", 3, 2500.0),
        ("52", "Подготовка и применение пистолета DN1202", "шт.", 1, 1000.0),
        ("53", "Монтаж кросс-модуля на DIN-рейку", "шт.", 2, 1500.0),
        ("54", "Монтаж мембранного кабельного ввода IP65", "шт.", 2, 1200.0),
        ("55", "Оконцевание НШВИ 4,0-09, упаковка", "уп.", 4, 1000.0),
        ("56", "Монтаж автоматического выключателя 1P, 6 А", "шт.", 14, 800.0),
        ("57", "Монтаж щита DKC 4 модуля IP65", "шт.", 3, 2500.0),
        ("58", "Монтаж щита DKC FRAME, 2 модуля", "шт.", 7, 1800.0),
        ("59", "Монтаж светозвукового оповещателя «Маяк-24К»", "шт.", 2, 1800.0),
        ("60", "Монтаж и подключение модуля подключения нагрузки", "шт.", 120, 650.0),
        ("61", "Установка резистора 91 Ом, 10 Вт", "шт.", 32, 250.0),
        ("62", "Установка резистора 8,2 кОм, 5 Вт", "шт.", 64, 250.0),
        ("63", "Установка резистора 1 кОм, 5 Вт", "шт.", 14, 250.0),
    ]

    # Section 4: Монтаж кабельных трасс
    works_sec4 = [
        ("64", "Прокладка КПСнг(А)-FRLS 1×2×0,75 в гофре / по ОКЛ", "м", 4100, 115.0),
        ("65", "Прокладка КПСнг(А)-FRLS 2×2×0,75 в гофре / по ОКЛ", "м", 800, 130.0),
        ("66", "Прокладка ППГнг(А)-FRLS 3×1,5", "м", 200, 145.0),
        ("67", "Прокладка ПуГВнг(В)-LS 1×4", "м", 1200, 75.0),
        ("68", "Прокладка UTP Cat.5e для СКУД", "м", 60, 100.0),
        ("69", "Прокладка КПСнг(А)-FRLS 1×2×1,5 для СКУД", "м", 60, 120.0),
        ("70", "Прокладка КПСнг(А)-FRLS 1×2×0,5 для СКУД", "м", 120, 110.0),
        ("71", "Монтаж ПВХ-гофры Ø20 мм с креплением ОКЛ", "м", 2760, 100.0),
        ("72", "Монтаж ПВХ-гофры Ø25 мм с креплением ОКЛ", "м", 200, 120.0),
        ("73", "Монтаж кабель-канала 25×16 мм", "м", 150, 150.0),
        ("74", "Монтаж перфорированного лотка 150×80 с крышкой, траверсами и подвесами", "м", 222, 850.0),
        ("75", "Монтаж угла лотка 90°", "шт.", 2, 1500.0),
        ("76", "Монтаж ответвителя Т-образного вертикального", "шт.", 1, 2000.0),
        ("77", "Монтаж ответвителя горизонтального 150×80", "шт.", 4, 2000.0),
        ("78", "Монтаж заглушки лотка", "шт.", 6, 500.0),
        ("79", "Монтаж огнестойкой монтажной коробки 100×100×40", "шт.", 83, 1100.0),
        ("80", "Монтаж подвеса на тросе: трос, талрепы, коуши, зажимы", "м", 600, 250.0),
    ]

    # Equipment Data
    equip_sec_aps = [
        ("1", "Прибор приемно-контрольный и управления пожарный Сириус", "шт.", 1, 33045.00),
        ("2", "Пульт приемно-контрольный управления С2000-М", "шт.", 1, 11626.20),
        ("3", "Контроллер двухпроводной линии связи С2000-КДЛ-С", "шт.", 1, 3515.40),
        ("4", "Контрольно-пусковой блок С2000-КПБ", "шт.", 12, 4665.60),
        ("5", "Блок сигнально-пусковой адресный С2000-СП2 исп.03", "шт.", 17, 2844.70),
        ("6", "Блок индикации с клавиатурой С2000-БКИ 2RS485", "шт.", 5, 7840.00),
        ("7", "Адресный расширитель С2000-АР2", "шт.", 2, 858.60),
        ("8", "Блок приемно-контрольный охранно пожарный Сигнал-10", "шт.", 1, 3944.20),
        ("9", "Радиоповторитель интерфейсов RS-485 С2000-РПИ исп.02", "шт.", 4, 5730.00),
        ("10", "Антенна уличная REMO BAS-2301 WiFi", "шт.", 4, 2299.00),
        ("11", "Переходник RP-SMA-male / SMA-female", "шт.", 4, 275.00),
        ("12", "Коаксиальные соединители SMA-male", "шт.", 4, 389.00),
        ("13", "Коаксиальные соединители SMA-female", "шт.", 4, 198.00),
        ("14", "Кабель коаксиальный RG-58", "м", 40, 42.09),
        ("25", "Извещатель пожарный дымовой адресный ДИП-34А-04", "шт.", 68, 1841.40),
        ("26", "Извещатель пожарный ручной адресный ИПР-513-3АМ исп. 01", "шт.", 17, 1044.40),
        ("27", "Извещатель пожарный тепловой адресный С2000-ИП-03", "шт.", 3, 1282.00),
        ("28", "Датчик пожарный термоэлектрический многоточечный ИП 102-2Х2 ДПТ-Р", "м", 600, 319.00),
        ("29", "Блок сопряжения БС (А) Пл.1, исп. 1", "шт.", 3, 9060.00),
        ("30", "Устройство дистанционного пуска адресное УДП 513-3АМ-С", "шт.", 6, 1198.80),
        ("31", "Извещатель пожарный пламени С2000-Спектрон-608", "шт.", 2, 28697.80),
        ("32", "Извещатель охранный точечный магнитоконтактный С2000-СМК исп. 01", "шт.", 11, 945.00),
        ("48", "Извещатель охранный точечный магнитоконтактный ИО 102-40 Б3М", "шт.", 7, 1270.00),
        ("1*", "Извещатель пожарный тепловой многоточечный в комплекте ИП 102-2Х2 ДПТ-Р", "м", 200, 333.91),
        ("2*", "Блок сопряжения в металлическом корпусе 2 вв, в пласт. корпусе БС (А) Пл, исп. 1", "шт.", 1, 8820.00),
    ]

    equip_sec_soue = [
        ("33", "Оповещатель охранно-пожарный звуковой Марс-24-ЗП", "шт.", 49, 370.00),
        ("34", "Оповещатель охранно-пожарный световой Кристалл-24 «Выход»", "шт.", 21, 360.00),
        ("35", "Оповещатель охранно-пожарный световой Кристалл-24 «Стрелка влево»", "шт.", 1, 360.00),
        ("36", "Оповещатель охранно-пожарный световой Кристалл-24 «Стрелка вправо»", "шт.", 1, 360.00),
        ("37", "Оповещатель охранно-пожарный световой Кристалл-24 СН «Порошок уходи»", "шт.", 9, 674.00),
        ("38", "Оповещатель охранно-пожарный световой Кристалл-24 СН «Порошок не входи»", "шт.", 3, 674.00),
        ("39", "Оповещатель охранно-пожарный световой Кристалл-24 СН «Автоматика отключена»", "шт.", 3, 674.00),
        ("40", "Световой оповещатель «Порошок не входи» (уличная установка)", "шт.", 5, 7600.00),
        ("41", "Световой оповещатель «Автоматика отключена» (уличная установка)", "шт.", 5, 7600.00),
        ("59", "Оповещатель охранно-пожарный комбинированный светозвуковой «Маяк-24К»", "шт.", 2, 880.00),
    ]

    equip_sec_aupt = [
        ("42", "Модуль порошкового пожаротушения МПП(Н)-9(п)-И-ГЭ-У2 «Тунгус-9»", "шт.", 68, 9900.00),
    ]

    equip_sec_skud = [
        ("15", "Контроллер доступа С2000-2", "шт.", 4, 5626.80),
        ("16", "Шкаф с резервированным источником питания ШПС-24 исп. 12", "шт.", 4, 28795.00),
        ("17", "Батарея резервного питания 12В, 17А*ч Delta DTM1217", "шт.", 14, 4507.00),
        ("18", "Резервированный источник питания 24В, 4А РИП-24 исп.56", "шт.", 3, 12634.90),
        ("19", "Батарея резервного питания 12В, 26 А*ч Delta DT1226", "шт.", 4, 6249.00),
        ("20", "Батарея резервного питания 12В, 40 А*ч Delta DT1240", "шт.", 2, 10902.00),
        ("21", "Резервированный источник питания 24В; 2А РИП-24 исп.51", "шт.", 3, 8105.40),
        ("22", "Резервированный источник питания 12В; 2А РИП-12 исп. 15", "шт.", 4, 7982.00),
        ("23", "Батарея резервного питания 12В, 7А*ч Delta DT1207", "шт.", 14, 1298.00),
        ("24", "Устройство коммутационное УК-ВК исп.14", "шт.", 2, 1137.20),
        ("45", "Считыватель бесконтактный PROXY-4E", "шт.", 7, 2203.20),
        ("46", "Кнопка выхода EXIT 500", "шт.", 7, 1070.00),
        ("47", "Замок электромагнитный TS-ML300-RU2", "шт.", 7, 4360.00),
        ("49", "Доводчик с рычажной тягой VIZIT-DC505S ARCTIC", "шт.", 7, 3332.00),
        ("50", "Карта доступа Falcon Eye EM-Marine 1614269", "шт.", 20, 12.00),
        ("56", "Автоматический выключатель 1Р 6А (С) 6000/6кА", "шт.", 14, 207.00),
        ("57", "Щиток настенный с дверцей 4 модуля IP65 серый", "шт.", 3, 1904.00),
        ("58", "Щиток 2 мод настенный Фрейм (FRAME) белый", "шт.", 7, 158.60),
        ("60", "Модуль подключения нагрузки", "шт.", 120, 95.00),
        ("61", "Резистор керамический цементный аксиальный 10Вт 91 Ом ±5%", "шт.", 32, 40.00),
        ("62", "Резистор 8,2 кОм 5Вт", "шт.", 64, 13.00),
        ("63", "Резистор 1 кОм 5Вт", "шт.", 14, 15.00),
    ]

    equip_sec_cables = [
        ("43", "Комплект монтажный МК-1 ШПС", "шт.", 2, 1086.50),
        ("44", "Монтажный комплект для подвесного потолка МК-3", "шт.", 33, 176.00),
        ("51", "Пена двухкомпонентная огнезащитная DN1201", "шт.", 3, 5610.20),
        ("52", "Пистолет двухкомпонентной пены DN1202", "шт.", 1, 13870.00),
        ("53", "Шины на DIN-рейку (кросс-модуль) на 28 контактов", "шт.", 2, 845.00),
        ("54", "Ввод кабельный мембранный 35 отверстий d=7-32мм IP65 серый", "шт.", 2, 2340.00),
        ("55", "Наконечник НШВИ 4,0-09 серый (20шт/упак)", "уп.", 4, 95.00),
        ("64", "Кабель огнестойкий низкотоксичный КПСнг(А)-FRLS 1х2х0,75", "м", 4100, 32.70),
        ("65", "Кабель огнестойкий низкотоксичный КПСнг(А)-FRLS 2х2х0,75", "м", 800, 63.00),
        ("66", "Кабель для монтажа систем сигнализации огнестойкий ППГнг(А)-FRLS 3х1,5", "м", 200, 104.40),
        ("67", "Провод установочный ПуГВнг(В)-LS 1х4", "м", 1200, 69.30),
        ("68", "Кабель «Витая пара» UTP cat5e 4х2х0,52", "м", 60, 28.80),
        ("69", "Кабель для монтажа систем сигнализации огнестойкий КПСнг(А)-FRLS 1х2х1,5", "м", 60, 59.40),
        ("70", "Кабель для монтажа систем сигнализации огнестойкий КПСнг(А)-FRLS 1х2х0,5", "м", 120, 23.90),
        ("71", "Труба гофрированная из ПВХ «Легкая, с зондом d=20мм»", "упак", 24, 2051.00),
        ("72", "Труба гофрированная из ПВХ «Легкая, с зондом d=25мм»", "упак", 4, 1644.00),
        ("73", "Комплект крепления ОКЛ для ГТ (СМО 19-20)", "шт.", 9200, 24.63),
        ("74", "Комплект крепления ОКЛ для ГТ (СМО 25-26)", "шт.", 700, 24.84),
        ("75", "Кабельный канал с двойным замком 25х16", "м", 150, 69.50),
        ("76a", "Комплект крепления ОКЛ для КП FR PR-25", "шт.", 500, 24.00),
        ("76b", "Хомут", "шт.", 5, 975.00),
        ("77", "Стойка настенно потолочная для средних нагрузок СП-35х30х1800", "шт.", 78, 2474.24),
        ("78", "Кабельный лоток перфорированный 150х80", "м", 222, 2080.00),
        ("79", "Крышка лотка (ширина крышки 150мм)", "шт.", 74, 353.87),
        ("80", "Угол плоский (горизонтальный) 90° (УП 90°)", "шт.", 2, 1000.38),
        ("81", "Ответвитель Т-образный вертикальный", "шт.", 1, 1409.30),
        ("82", "Ответвитель горизонтальный 150х80", "шт.", 4, 1128.32),
        ("83", "Заглушка лотка", "шт.", 6, 292.88),
        ("84", "Пластина соединительная", "шт.", 73, 76.00),
        ("85", "Траверса монтажная (С-образный профиль, 2,0 мм)", "шт.", 19, 1224.46),
        ("86", "Шпилька оцинкованная резьбовая М8х2000", "шт.", 490, 215.52),
        ("87", "Гайка с насечкой оцинкованная М8", "шт.", 2000, 4.42),
        ("88", "Шайба стальная плоская увеличенная М8", "шт.", 1600, 4.06),
        ("89", "Болт с шестигранной головкой оцинкованный DIN933 М8х30", "шт.", 500, 7.02),
        ("90", "Держатель кабеля Стандарт 150", "шт.", 500, 65.33),
        ("91", "Болт с шестигранной головкой оцинкованный DIN933 М6х20", "шт.", 1000, 2.69),
        ("92", "Гайка с насечкой оцинкованная М6", "шт.", 1000, 2.44),
        ("93", "Стяжка кабельная стальная СКС-2 (316)", "шт.", 400, 57.48),
        ("94", "Анкер забивной стальной оцинкованный", "шт.", 500, 7.75),
        ("95", "Заклепка резьбовая, стальная", "шт.", 3000, 7.29),
        ("96", "Коробка огнестойкая монтажная 100х100х40 мм", "шт.", 83, 1511.76),
        ("97", "Тройник разборный d20", "шт.", 190, 23.80),
        ("98", "Анкерный болт с крюком М6 8х45", "шт.", 48, 19.23),
        ("99", "Коуш 4 мм (100 шт)", "упак", 1, 1154.00),
        ("100", "Зажим для троса двойной Duplex d4 мм", "шт.", 200, 26.16),
        ("101", "Талреп крюк-кольцо DIN 1480 тип А М6", "шт.", 100, 88.80),
        ("102", "Трос стальной DIN 3055 d4 мм", "м", 600, 62.50),
    ]

    def render_table(doc, title, subtitle, items, is_work=False):
        h = doc.add_heading(title, level=2)
        h.style.font.color.rgb = RGBColor(31, 78, 121)
        h.style.font.name = 'Calibri'

        if subtitle:
            p_sub = doc.add_paragraph(subtitle)
            p_sub.style.font.italic = True
            p_sub.style.font.size = Pt(9.5)
            p_sub.style.font.color.rgb = RGBColor(100, 100, 100)

        table = doc.add_table(rows=1, cols=6)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        col_widths = [Inches(0.6), Inches(3.2), Inches(0.6), Inches(0.7), Inches(1.0), Inches(1.1)]

        hdr_cells = table.rows[0].cells
        header_title = "Наименование работ" if is_work else "Наименование оборудования / материала"
        headers = ["№ п/п", header_title, "Ед.", "Кол-во", "Цена, ₽", "Сумма, ₽"]

        header_bg = "1F4E79" if not is_work else "2F5597"

        for i, text in enumerate(headers):
            hdr_cells[i].width = col_widths[i]
            p = hdr_cells[i].paragraphs[0]
            p.text = text
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 2, 3] else (WD_ALIGN_PARAGRAPH.RIGHT if i >= 4 else WD_ALIGN_PARAGRAPH.LEFT)
            run = p.runs[0]
            run.bold = True
            run.font.size = Pt(9.5)
            run.font.color.rgb = RGBColor(255, 255, 255)
            set_cell_background(hdr_cells[i], header_bg)
            set_cell_margins(hdr_cells[i], top=120, bottom=120, left=100, right=100)

        total_sum = 0.0
        for idx, item in enumerate(items):
            pos_num, name, unit, qty, price = item
            cost = qty * price
            total_sum += cost

            row_cells = table.add_row().cells
            bg_color = "F2F5F8" if idx % 2 == 1 else "FFFFFF"

            row_vals = [
                pos_num,
                name,
                unit,
                f"{qty:,}".replace(",", " "),
                f"{price:,.2f}".replace(",", " ").replace(".", ","),
                f"{cost:,.2f}".replace(",", " ").replace(".", ",")
            ]

            aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT]

            for i, val in enumerate(row_vals):
                row_cells[i].width = col_widths[i]
                p = row_cells[i].paragraphs[0]
                p.text = val
                p.alignment = aligns[i]
                run = p.runs[0]
                run.font.size = Pt(9)
                run.font.name = 'Calibri'
                set_cell_background(row_cells[i], bg_color)
                set_cell_margins(row_cells[i], top=80, bottom=80, left=100, right=100)

        # Total row
        tot_cells = table.add_row().cells
        tot_cells[0].merge(tot_cells[4])
        p_tot_label = tot_cells[0].paragraphs[0]
        p_tot_label.text = "Итого по разделу:"
        p_tot_label.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run_lbl = p_tot_label.runs[0]
        run_lbl.bold = True
        run_lbl.font.size = Pt(9.5)
        set_cell_background(tot_cells[0], "D9E1F2")
        set_cell_margins(tot_cells[0], top=100, bottom=100, left=100, right=100)

        p_tot_val = tot_cells[5].paragraphs[0]
        p_tot_val.text = f"{total_sum:,.2f}".replace(",", " ").replace(".", ",")
        p_tot_val.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run_val = p_tot_val.runs[0]
        run_val.bold = True
        run_val.font.size = Pt(9.5)
        set_cell_background(tot_cells[5], "D9E1F2")
        set_cell_margins(tot_cells[5], top=100, bottom=100, left=100, right=100)

        doc.add_paragraph() # Spacing
        return total_sum

    # Build Master Structure
    # 1. Works Sections
    total_w1 = render_table(doc, "Раздел 1. Монтажные работы — Приборы, шкафы, питание", "Монтаж оборудования системы АПС, СКУД и источников питания", works_sec1, is_work=True)
    total_w2 = render_table(doc, "Раздел 2. Монтажные работы — СПС и СОУЭ", "Монтаж извещателей, термокабеля, табло и оповещателей", works_sec2, is_work=True)
    total_w3 = render_table(doc, "Раздел 3. Монтажные работы — Порошковое пожаротушение и СКУД", "Монтаж МПП «Тунгус», СКУД, замков, кнопок и аксессуаров", works_sec3, is_work=True)
    total_w4 = render_table(doc, "Раздел 4. Монтажные работы — Кабельные трассы и ОКЛ", "Прокладка кабеля, монтаж гофры, кабель-каналов, лотков и подвесов", works_sec4, is_work=True)

    # Total Works (1-4)
    total_works_base = total_w1 + total_w2 + total_w3 + total_w4

    # 2. Section 7: Commissioning, ID, Transport
    h_pnr = doc.add_heading("Раздел 7. Пусконаладочные работы, ИД и Транспортные расходы", level=2)
    h_pnr.style.font.color.rgb = RGBColor(31, 78, 121)

    pnr_table = doc.add_table(rows=1, cols=3)
    pnr_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    pnr_table.autofit = False
    pnr_widths = [Inches(0.6), Inches(5.1), Inches(1.5)]

    headers_pnr = ["№ п/п", "Наименование видов работ и затрат", "Сумма, ₽"]
    hdr_pnr_cells = pnr_table.rows[0].cells
    for i, t in enumerate(headers_pnr):
        hdr_pnr_cells[i].width = pnr_widths[i]
        p = hdr_pnr_cells[i].paragraphs[0]
        p.text = t
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 0 else (WD_ALIGN_PARAGRAPH.LEFT if i == 1 else WD_ALIGN_PARAGRAPH.RIGHT)
        run = p.runs[0]
        run.bold = True
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(hdr_pnr_cells[i], "2F5597")
        set_cell_margins(hdr_pnr_cells[i], top=120, bottom=120, left=100, right=100)

    pnr_items = [
        ("1", "Пусконаладка автоматизированной системы I категории технической сложности", 247000.0),
        ("2", "Исполнительная документация, маркировка, протоколы испытаний", 85000.0),
        ("3", "Транспортные расходы и ГСМ по Красноярску", 30000.0),
    ]

    total_pnr_id_gsm = 0.0
    for idx, (num, name, cost) in enumerate(pnr_items):
        total_pnr_id_gsm += cost
        row_cells = pnr_table.add_row().cells
        bg_col = "F2F5F8" if idx % 2 == 1 else "FFFFFF"

        row_cells[0].width = pnr_widths[0]
        row_cells[1].width = pnr_widths[1]
        row_cells[2].width = pnr_widths[2]

        p0 = row_cells[0].paragraphs[0]
        p0.text = num
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER

        p1 = row_cells[1].paragraphs[0]
        p1.text = name
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT

        p2 = row_cells[2].paragraphs[0]
        p2.text = f"{cost:,.2f}".replace(",", " ").replace(".", ",")
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT

        for c in row_cells:
            c.paragraphs[0].runs[0].font.size = Pt(9)
            set_cell_background(c, bg_col)
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)

    # Subtotal PNR
    tot_pnr_row = pnr_table.add_row().cells
    tot_pnr_row[0].merge(tot_pnr_row[1])
    p_pnr_lbl = tot_pnr_row[0].paragraphs[0]
    p_pnr_lbl.text = "Итого по ПНР, ИД и ТР:"
    p_pnr_lbl.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_pnr_lbl.runs[0].bold = True
    p_pnr_lbl.runs[0].font.size = Pt(9.5)
    set_cell_background(tot_pnr_row[0], "D9E1F2")
    set_cell_margins(tot_pnr_row[0], top=100, bottom=100, left=100, right=100)

    p_pnr_val = tot_pnr_row[2].paragraphs[0]
    p_pnr_val.text = f"{total_pnr_id_gsm:,.2f}".replace(",", " ").replace(".", ",")
    p_pnr_val.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_pnr_val.runs[0].bold = True
    p_pnr_val.runs[0].font.size = Pt(9.5)
    set_cell_background(tot_pnr_row[2], "D9E1F2")
    set_cell_margins(tot_pnr_row[2], top=100, bottom=100, left=100, right=100)

    doc.add_paragraph()

    total_all_works = total_works_base + total_pnr_id_gsm

    # 3. Materials & Equipment Sections
    total_eq_aps = render_table(doc, "Раздел 2. Оборудование и материалы — АПС", "Оборудование и извещатели пожарной сигнализации", equip_sec_aps)
    total_eq_soue = render_table(doc, "Раздел 4. Оборудование и материалы — СОУЭ", "Светозвуковые оповещатели и табло эвакуации", equip_sec_soue)
    total_eq_aupt = render_table(doc, "Раздел 6. Оборудование и материалы — АУПТ", "Модули порошкового пожаротушения Тунгус-9", equip_sec_aupt)
    total_eq_skud = render_table(doc, "Доп. Раздел М-1. Оборудование — СКУД и Электропитание", "Контроллеры СКУД, замки, доводчики, РИП и АКБ", equip_sec_skud)
    total_eq_cables = render_table(doc, "Доп. Раздел М-2. Кабельная продукция и монтажные материалы", "Кабели, гофра, лотки, траверсы, ОКЛ и метизы", equip_sec_cables)

    total_all_materials = total_eq_aps + total_eq_soue + total_eq_aupt + total_eq_skud + total_eq_cables

    # Section 8: Declaration
    h_dec = doc.add_heading("Раздел 8. Разработка и оформление декларации пожарной безопасности", level=2)
    h_dec.style.font.color.rgb = RGBColor(31, 78, 121)
    p_dec = doc.add_paragraph("Разработка и оформление декларации пожарной безопасности на объект Заказчика согласно нормативным требованиям МЧС РФ (стоимость определяется по согласованию).")
    p_dec.style.font.italic = True
    p_dec.style.font.size = Pt(9.5)

    doc.add_paragraph()

    # Grand Summary Table
    h_grand = doc.add_heading("СВОДНЫЙ ИТОГОВЫЙ РАСЧЕТ СТОИМОСТИ (РАБОТЫ И МАТЕРИАЛЫ)", level=1)
    h_grand.style.font.color.rgb = RGBColor(31, 78, 121)

    summary_table = doc.add_table(rows=1, cols=3)
    summary_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    summary_table.autofit = False
    sum_widths = [Inches(1.0), Inches(4.5), Inches(1.7)]

    headers_sum = ["Раздел", "Наименование комплекса работ / материалов", "Сумма, ₽"]
    hdr_sum_cells = summary_table.rows[0].cells
    for i, t in enumerate(headers_sum):
        hdr_sum_cells[i].width = sum_widths[i]
        p = hdr_sum_cells[i].paragraphs[0]
        p.text = t
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 0 else (WD_ALIGN_PARAGRAPH.LEFT if i == 1 else WD_ALIGN_PARAGRAPH.RIGHT)
        run = p.runs[0]
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(hdr_sum_cells[i], "1F4E79")
        set_cell_margins(hdr_sum_cells[i], top=120, bottom=120, left=120, right=120)

    summary_list = [
        ("Раздел 1 (Работы)", "Монтаж приборов, шкафов, питания и радиоканала", total_w1),
        ("Раздел 2 (Работы)", "Монтаж СПС и СОУЭ (извещатели, оповещатели, термокабель)", total_w2),
        ("Раздел 3 (Работы)", "Монтаж АУПП (Тунгус-9), СКУД и вспомогательного оборудования", total_w3),
        ("Раздел 4 (Работы)", "Монтаж кабельных трасс, гофры, кабель-каналов, лотков и ОКЛ", total_w4),
        ("Итого Монтаж", "ИТОГО СТРОИТЕЛЬНО-МОНТАЖНЫЕ РАБОТЫ (Разделы 1-4)", total_works_base),
        ("Раздел 7 (ПНР/ИД)", "Пусконаладочные работы, Исполнительная документация и ГСМ", total_pnr_id_gsm),
        ("ВСЕГО РАБОТЫ", "ИТОГО МОНТАЖ + ПНР + ИД + ГСМ", total_all_works),
        ("—", "—" * 30, "—"),
        ("Раздел 2 (Материалы)", "Оборудование и материалы — АПС", total_eq_aps),
        ("Раздел 4 (Материалы)", "Оборудование и материалы — СОУЭ", total_eq_soue),
        ("Раздел 6 (Материалы)", "Оборудование и материалы — АУПТ (Тунгус-9)", total_eq_aupt),
        ("Доп. М-1", "Оборудование — СКУД и Электропитание (РИП, АКБ, Замки)", total_eq_skud),
        ("Доп. М-2", "Кабельная продукция, лотки, крепеж, ОКЛ и метизы", total_eq_cables),
        ("ВСЕГО МАТЕРИАЛЫ", "ИТОГО ОБОРУДОВАНИЕ И МАТЕРИАЛЫ", total_all_materials),
    ]

    for idx, (r_num, r_title, r_val) in enumerate(summary_list):
        if r_num == "—":
            continue
        row_cells = summary_table.add_row().cells
        is_highlight = "ИТОГО" in r_title or "ВСЕГО" in r_title
        bg_col = "D9E1F2" if is_highlight else ("F2F5F8" if idx % 2 == 1 else "FFFFFF")

        val_str = f"{r_val:,.2f}".replace(",", " ").replace(".", ",") if isinstance(r_val, (int, float)) else str(r_val)

        for i, text in enumerate([r_num, r_title, val_str]):
            row_cells[i].width = sum_widths[i]
            p = row_cells[i].paragraphs[0]
            p.text = text
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 0 else (WD_ALIGN_PARAGRAPH.LEFT if i == 1 else WD_ALIGN_PARAGRAPH.RIGHT)
            run = p.runs[0]
            run.font.size = Pt(9.5 if not is_highlight else 10)
            if is_highlight:
                run.bold = True
            set_cell_background(row_cells[i], bg_col)
            set_cell_margins(row_cells[i], top=100, bottom=100, left=120, right=120)

    # Final Grand Total Row
    grand_row = summary_table.add_row().cells
    grand_row[0].merge(grand_row[1])
    p_g_lbl = grand_row[0].paragraphs[0]
    p_g_lbl.text = "ОБЩАЯ СУММА СМЕТЫ (РАБОТЫ + МАТЕРИАЛЫ):"
    p_g_lbl.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_g_lbl = p_g_lbl.runs[0]
    run_g_lbl.bold = True
    run_g_lbl.font.size = Pt(11)
    run_g_lbl.font.color.rgb = RGBColor(31, 78, 121)
    set_cell_background(grand_row[0], "B4C6E7")
    set_cell_margins(grand_row[0], top=140, bottom=140, left=120, right=120)

    total_grand = total_all_works + total_all_materials
    p_g_val = grand_row[2].paragraphs[0]
    p_g_val.text = f"{total_grand:,.2f}".replace(",", " ").replace(".", ",")
    p_g_val.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_g_val = p_g_val.runs[0]
    run_g_val.bold = True
    run_g_val.font.size = Pt(11)
    run_g_val.font.color.rgb = RGBColor(31, 78, 121)
    set_cell_background(grand_row[2], "B4C6E7")
    set_cell_margins(grand_row[2], top=140, bottom=140, left=120, right=120)

    doc.save(output_filename)
    print(f"Document successfully saved: {output_filename}")
    print(f"Total Works: {total_all_works:,.2f} руб.")
    print(f"Total Materials: {total_all_materials:,.2f} руб.")
    print(f"Grand Total: {total_grand:,.2f} руб.")

if __name__ == "__main__":
    create_estimate_docx()
