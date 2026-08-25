import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def create_estimate_excel(output_filename="Смета_по_разделам.xlsx"):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Локальный сметный расчет"
    ws.views.sheetView[0].showGridLines = True

    # Styles
    font_title = Font(name="Calibri", size=14, bold=True, color="1F4E79")
    font_sub = Font(name="Calibri", size=11, italic=True, color="595959")
    font_sec_hdr = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    font_tbl_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    font_bold = Font(name="Calibri", size=10, bold=True)
    font_regular = Font(name="Calibri", size=10)

    fill_sec_work = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
    fill_sec_mat = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    fill_zebra = PatternFill(start_color="F2F5F8", end_color="F2F5F8", fill_type="solid")
    fill_total = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    fill_grand = PatternFill(start_color="B4C6E7", end_color="B4C6E7", fill_type="solid")

    thin_border = Border(
        left=Side(style='thin', color='D9D9D9'),
        right=Side(style='thin', color='D9D9D9'),
        top=Side(style='thin', color='D9D9D9'),
        bottom=Side(style='thin', color='D9D9D9')
    )
    thick_bottom_border = Border(bottom=Side(style='medium', color='1F4E79'))

    # Title Block
    ws.merge_cells("A1:F1")
    ws["A1"] = "СВОДНЫЙ ЛОКАЛЬНЫЙ СМЕТНЫЙ РАСЧЕТ"
    ws["A1"].font = font_title
    ws["A1"].alignment = Alignment(horizontal="center", vertical="center")

    ws.merge_cells("A2:F2")
    ws["A2"] = "согласно требований РД ППТ/26-15 СПС.СОУЭ.СКУД.АУПП.ПЗ"
    ws["A2"].font = font_sub
    ws["A2"].alignment = Alignment(horizontal="center", vertical="center")

    current_row = 4

    # Data definition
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

    section_totals = {}

    def add_table_section(title, items, is_work=False):
        nonlocal current_row

        # Section Header Row
        ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=6)
        cell_sec = ws.cell(row=current_row, column=1, value=title)
        cell_sec.font = font_sec_hdr
        cell_sec.fill = fill_sec_work if is_work else fill_sec_mat
        cell_sec.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        ws.row_dimensions[current_row].height = 24
        current_row += 1

        # Table Header Row
        headers = ["№ п/п", "Наименование работ / материалов", "Ед.", "Кол-во", "Цена, ₽", "Сумма, ₽"]
        ws.row_dimensions[current_row].height = 20
        for col_idx, h_text in enumerate(headers, 1):
            cell = ws.cell(row=current_row, column=col_idx, value=h_text)
            cell.font = font_tbl_hdr
            cell.fill = fill_sec_work if is_work else fill_sec_mat
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = thin_border
        current_row += 1

        start_items_row = current_row

        # Item Rows
        for idx, item in enumerate(items):
            ws.row_dimensions[current_row].height = 18
            pos_num, name, unit, qty, price = item

            c1 = ws.cell(row=current_row, column=1, value=pos_num)
            c1.alignment = Alignment(horizontal="center", vertical="center")

            c2 = ws.cell(row=current_row, column=2, value=name)
            c2.alignment = Alignment(horizontal="left", vertical="center")

            c3 = ws.cell(row=current_row, column=3, value=unit)
            c3.alignment = Alignment(horizontal="center", vertical="center")

            c4 = ws.cell(row=current_row, column=4, value=qty)
            c4.number_format = '#,##0'
            c4.alignment = Alignment(horizontal="right", vertical="center")

            c5 = ws.cell(row=current_row, column=5, value=price)
            c5.number_format = '#,##0.00'
            c5.alignment = Alignment(horizontal="right", vertical="center")

            c6 = ws.cell(row=current_row, column=6, value=f"=D{current_row}*E{current_row}")
            c6.number_format = '#,##0.00'
            c6.alignment = Alignment(horizontal="right", vertical="center")

            bg = fill_zebra if idx % 2 == 1 else PatternFill(fill_type=None)
            for col_idx in range(1, 7):
                cell = ws.cell(row=current_row, column=col_idx)
                cell.font = font_regular
                cell.border = thin_border
                if bg.fill_type:
                    cell.fill = bg

            current_row += 1

        end_items_row = current_row - 1

        # Total Row
        ws.row_dimensions[current_row].height = 20
        ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=5)
        tot_lbl = ws.cell(row=current_row, column=1, value="Итого по разделу:")
        tot_lbl.font = font_bold
        tot_lbl.alignment = Alignment(horizontal="right", vertical="center")

        tot_val = ws.cell(row=current_row, column=6, value=f"=SUM(F{start_items_row}:F{end_items_row})")
        tot_val.font = font_bold
        tot_val.number_format = '#,##0.00'
        tot_val.alignment = Alignment(horizontal="right", vertical="center")

        for col_idx in range(1, 7):
            cell = ws.cell(row=current_row, column=col_idx)
            cell.fill = fill_total
            cell.border = thin_border

        section_totals[title] = f"F{current_row}"
        current_row += 2 # Blank row after section

    # Build All Sections
    add_table_section("Раздел 1. Монтажные работы — Приборы, шкафы, питание", works_sec1, is_work=True)
    add_table_section("Раздел 2. Монтажные работы — СПС и СОУЭ", works_sec2, is_work=True)
    add_table_section("Раздел 3. Монтажные работы — Порошковое пожаротушение и СКУД", works_sec3, is_work=True)
    add_table_section("Раздел 4. Монтажные работы — Кабельные трассы и ОКЛ", works_sec4, is_work=True)

    # Section 7: PNR, ID, Transport
    ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=6)
    cell_pnr = ws.cell(row=current_row, column=1, value="Раздел 7. Пусконаладочные работы, ИД и Транспортные расходы")
    cell_pnr.font = font_sec_hdr
    cell_pnr.fill = fill_sec_work
    cell_pnr.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[current_row].height = 24
    current_row += 1

    ws.merge_cells(start_row=current_row, start_column=2, end_row=current_row, end_column=5)
    ws.cell(row=current_row, column=1, value="№ п/п").alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(row=current_row, column=2, value="Наименование видов работ и затрат").alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(row=current_row, column=6, value="Сумма, ₽").alignment = Alignment(horizontal="right", vertical="center")

    for c in range(1, 7):
        cell = ws.cell(row=current_row, column=c)
        cell.font = font_tbl_hdr
        cell.fill = fill_sec_work
        cell.border = thin_border
    ws.row_dimensions[current_row].height = 20
    current_row += 1

    pnr_items = [
        ("1", "Пусконаладка автоматизированной системы I категории технической сложности", 247000.0),
        ("2", "Исполнительная документация, маркировка, протоколы испытаний", 85000.0),
        ("3", "Транспортные расходы и ГСМ по Красноярску", 30000.0),
    ]

    pnr_start_row = current_row
    for idx, (num, name, cost) in enumerate(pnr_items):
        ws.row_dimensions[current_row].height = 18
        ws.cell(row=current_row, column=1, value=num).alignment = Alignment(horizontal="center", vertical="center")

        ws.merge_cells(start_row=current_row, start_column=2, end_row=current_row, end_column=5)
        ws.cell(row=current_row, column=2, value=name).alignment = Alignment(horizontal="left", vertical="center")

        c6 = ws.cell(row=current_row, column=6, value=cost)
        c6.number_format = '#,##0.00'
        c6.alignment = Alignment(horizontal="right", vertical="center")

        bg = fill_zebra if idx % 2 == 1 else PatternFill(fill_type=None)
        for c in range(1, 7):
            cell = ws.cell(row=current_row, column=c)
            cell.font = font_regular
            cell.border = thin_border
            if bg.fill_type:
                cell.fill = bg
        current_row += 1

    pnr_end_row = current_row - 1

    ws.row_dimensions[current_row].height = 20
    ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=5)
    tot_pnr_lbl = ws.cell(row=current_row, column=1, value="Итого по ПНР, ИД и ТР:")
    tot_pnr_lbl.font = font_bold
    tot_pnr_lbl.alignment = Alignment(horizontal="right", vertical="center")

    tot_pnr_val = ws.cell(row=current_row, column=6, value=f"=SUM(F{pnr_start_row}:F{pnr_end_row})")
    tot_pnr_val.font = font_bold
    tot_pnr_val.number_format = '#,##0.00'
    tot_pnr_val.alignment = Alignment(horizontal="right", vertical="center")

    for col_idx in range(1, 7):
        cell = ws.cell(row=current_row, column=col_idx)
        cell.fill = fill_total
        cell.border = thin_border

    section_totals["Раздел 7. ПНР, ИД и ТР"] = f"F{current_row}"
    current_row += 2

    # Equipment Sections
    add_table_section("Раздел 2. Оборудование и материалы — АПС", equip_sec_aps, is_work=False)
    add_table_section("Раздел 4. Оборудование и материалы — СОУЭ", equip_sec_soue, is_work=False)
    add_table_section("Раздел 6. Оборудование и материалы — АУПТ", equip_sec_aupt, is_work=False)
    add_table_section("Доп. Раздел М-1. Оборудование — СКУД и Электропитание", equip_sec_skud, is_work=False)
    add_table_section("Доп. Раздел М-2. Кабельная продукция и монтажные материалы", equip_sec_cables, is_work=False)

    # Grand Summary Table
    ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=6)
    cell_sum_title = ws.cell(row=current_row, column=1, value="СВОДНЫЙ ИТОГОВЫЙ РАСЧЕТ СТОИМОСТИ (РАБОТЫ И МАТЕРИАЛЫ)")
    cell_sum_title.font = font_title
    cell_sum_title.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[current_row].height = 26
    current_row += 1

    summary_structure = [
        ("Раздел 1 (Работы)", "Раздел 1. Монтажные работы — Приборы, шкафы, питание"),
        ("Раздел 2 (Работы)", "Раздел 2. Монтажные работы — СПС и СОУЭ"),
        ("Раздел 3 (Работы)", "Раздел 3. Монтажные работы — Порошковое пожаротушение и СКУД"),
        ("Раздел 4 (Работы)", "Раздел 4. Монтажные работы — Кабельные трассы и ОКЛ"),
        ("ИТОГО СМР", "=SUM(F{r1}:F{r4})", "SUBTOTAL_SMR"),
        ("Раздел 7 (ПНР/ИД)", "Раздел 7. ПНР, ИД и ТР"),
        ("ВСЕГО РАБОТЫ", "=F{r_smr}+F{r_pnr}", "SUBTOTAL_WORKS"),
        ("Раздел 2 (Материалы)", "Раздел 2. Оборудование и материалы — АПС"),
        ("Раздел 4 (Материалы)", "Раздел 4. Оборудование и материалы — СОУЭ"),
        ("Раздел 6 (Материалы)", "Раздел 6. Оборудование и материалы — АУПТ"),
        ("Доп. М-1", "Доп. Раздел М-1. Оборудование — СКУД и Электропитание"),
        ("Доп. М-2", "Доп. Раздел М-2. Кабельная продукция и монтажные материалы"),
        ("ВСЕГО МАТЕРИАЛЫ", "=SUM(F{m1},F{m2},F{m3},F{m4},F{m5})", "SUBTOTAL_MAT"),
    ]

    # Summary Table Headers
    ws.merge_cells(start_row=current_row, start_column=2, end_row=current_row, end_column=5)
    ws.cell(row=current_row, column=1, value="Раздел").alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(row=current_row, column=2, value="Наименование комплекса работ / материалов").alignment = Alignment(horizontal="left", vertical="center")
    ws.cell(row=current_row, column=6, value="Сумма, ₽").alignment = Alignment(horizontal="right", vertical="center")

    for c in range(1, 7):
        cell = ws.cell(row=current_row, column=c)
        cell.font = font_tbl_hdr
        cell.fill = fill_sec_mat
        cell.border = thin_border
    ws.row_dimensions[current_row].height = 20
    current_row += 1

    sum_row_map = {}

    for item in summary_structure:
        ws.row_dimensions[current_row].height = 20
        tag = item[0]
        sec_key = item[1]

        ws.cell(row=current_row, column=1, value=tag).alignment = Alignment(horizontal="center", vertical="center")
        ws.merge_cells(start_row=current_row, start_column=2, end_row=current_row, end_column=5)

        is_subtotal = "ИТОГО" in tag or "ВСЕГО" in tag

        if sec_key in section_totals:
            ws.cell(row=current_row, column=2, value=sec_key).alignment = Alignment(horizontal="left", vertical="center")
            val_cell = ws.cell(row=current_row, column=6, value=f"={section_totals[sec_key]}")
        elif len(item) == 3 and item[2] == "SUBTOTAL_SMR":
            ws.cell(row=current_row, column=2, value="ИТОГО СТРОИТЕЛЬНО-МОНТАЖНЫЕ РАБОТЫ (Разделы 1-4)").alignment = Alignment(horizontal="left", vertical="center")
            r1 = sum_row_map["Раздел 1 (Работы)"]
            r4 = sum_row_map["Раздел 4 (Работы)"]
            val_cell = ws.cell(row=current_row, column=6, value=f"=SUM(F{r1}:F{r4})")
        elif len(item) == 3 and item[2] == "SUBTOTAL_WORKS":
            ws.cell(row=current_row, column=2, value="ИТОГО МОНТАЖ + ПНР + ИД + ГСМ").alignment = Alignment(horizontal="left", vertical="center")
            r_smr = sum_row_map["ИТОГО СМР"]
            r_pnr = sum_row_map["Раздел 7 (ПНР/ИД)"]
            val_cell = ws.cell(row=current_row, column=6, value=f"=F{r_smr}+F{r_pnr}")
        elif len(item) == 3 and item[2] == "SUBTOTAL_MAT":
            ws.cell(row=current_row, column=2, value="ИТОГО ОБОРУДОВАНИЕ И МАТЕРИАЛЫ").alignment = Alignment(horizontal="left", vertical="center")
            m1 = sum_row_map["Раздел 2 (Материалы)"]
            m5 = sum_row_map["Доп. М-2"]
            val_cell = ws.cell(row=current_row, column=6, value=f"=SUM(F{m1}:F{m5})")

        val_cell.number_format = '#,##0.00'
        val_cell.alignment = Alignment(horizontal="right", vertical="center")

        bg = fill_total if is_subtotal else PatternFill(fill_type=None)
        f_style = font_bold if is_subtotal else font_regular

        for c in range(1, 7):
            cell = ws.cell(row=current_row, column=c)
            cell.font = f_style
            cell.border = thin_border
            if bg.fill_type:
                cell.fill = bg

        sum_row_map[tag] = current_row
        current_row += 1

    # Final Grand Total Row
    ws.row_dimensions[current_row].height = 24
    ws.merge_cells(start_row=current_row, start_column=1, end_row=current_row, end_column=5)
    p_g_lbl = ws.cell(row=current_row, column=1, value="ОБЩАЯ СУММА СМЕТЫ (РАБОТЫ + МАТЕРИАЛЫ):")
    p_g_lbl.alignment = Alignment(horizontal="right", vertical="center")
    p_g_lbl.font = Font(name="Calibri", size=11, bold=True, color="1F4E79")

    r_w = sum_row_map["ВСЕГО РАБОТЫ"]
    r_m = sum_row_map["ВСЕГО МАТЕРИАЛЫ"]
    p_g_val = ws.cell(row=current_row, column=6, value=f"=F{r_w}+F{r_m}")
    p_g_val.number_format = '#,##0.00'
    p_g_val.alignment = Alignment(horizontal="right", vertical="center")
    p_g_val.font = Font(name="Calibri", size=11, bold=True, color="1F4E79")

    for c in range(1, 7):
        cell = ws.cell(row=current_row, column=c)
        cell.fill = fill_grand
        cell.border = thin_border

    # Column Widths Setup
    column_widths = {
        'A': 12, # № п/п / Раздел
        'B': 60, # Наименование
        'C': 10, # Ед.
        'D': 12, # Кол-во
        'E': 15, # Цена
        'F': 18, # Сумма
    }
    for col_letter, width in column_widths.items():
        ws.column_dimensions[col_letter].width = width

    wb.save(output_filename)
    print(f"Excel document successfully created: {output_filename}")

if __name__ == "__main__":
    create_estimate_excel("Смета_по_разделам.xlsx")
    create_estimate_excel("Смета.xlsx")
