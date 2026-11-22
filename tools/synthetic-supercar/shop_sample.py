"""Create a compact, repeatable SuperCar shop data set for the --shop mode."""
from datetime import date, timedelta
from pathlib import Path


def write_rows(folder: Path):
    folder.mkdir(parents=True, exist_ok=True)
    tables = {}

    def add(file, table, columns, rows):
        tables.setdefault(file, []).append((table, columns, rows))

    names = ["陳先生", "林小姐", "黃先生", "張小姐", "李先生", "王小姐", "吳先生", "劉小姐", "蔡先生", "楊小姐", "許先生", "鄭小姐", "謝先生", "郭小姐", "洪先生", "曾小姐", "邱先生", "廖小姐", "賴先生", "周小姐", "徐先生", "蘇小姐", "葉先生", "莊小姐", "呂先生", "江小姐", "何先生", "蕭小姐", "羅先生", "高小姐"]
    roads = ["基隆市仁愛區仁一路", "基隆市信義區東信路", "基隆市中正區義一路", "基隆市中山區中山一路", "基隆市安樂區基金一路", "基隆市暖暖區源遠路", "基隆市七堵區明德一路", "臺北市松山區民生東路", "臺北市中山區南京東路", "臺北市內湖區成功路"]
    vehicles = [
        ("本田", "CR-V"), ("豐田", "Yaris"), ("豐田", "RAV4"), ("豐田", "Camry"), ("豐田", "Sienta"),
        ("豐田", "Altis"), ("本田", "Fit"), ("日產", "Sentra"), ("日產", "X-Trail"), ("三菱", "Outlander"),
        ("福特", "Focus"), ("福特", "Kuga"), ("馬自達", "Mazda3"), ("馬自達", "CX-5"), ("豐田", "Previa"),
    ]
    colors = ["珍珠白", "銀", "黑", "深灰", "藍", "紅", "白"]
    # Thirty owners and forty cars. The first ten owners each have a second car.
    customer_rows = []
    for i in range(40):
        owner = i % 30
        make, model = vehicles[i % len(vehicles)]
        plate = f"{chr(65 + i // 26)}{chr(65 + (i + 1) % 26)}C-{1234 + i * 13}"
        customer_rows.append((f"C{owner+1:03}", names[owner], plate, make, model,
                              str(2020 if i == 0 else 2010 + (i * 5) % 14), colors[i % len(colors)],
                              f"09{12 + (owner // 10) * 3}-3{45 + owner % 10:02}-xxx", roads[owner % len(roads)],
                              "", "", "", "", ""))
    add("Base.mdb", "INSURE", ["INSURENO", "INSURE", "PHONE"], [])
    add("Base.mdb", "STAFF", ["STAFFNO", "NAME", "TITLE"], [("E01", "陳師傅", "技師"), ("E02", "林師傅", "技師")])
    add("Base.mdb", "SUPPLIAR", ["SUPPNO", "SUPPLIAR", "PHONE1"], [("V01", "BB汽修店", "")])
    add("Base.mdb", "CUSTOMER", ["CUST", "NAME", "CAR_ID", "CARFACTOR2", "CAR_STYLE", "CAR_YEAR", "CAR_COLOR", "PHONE", "ADDR_H", "INSURENO1", "SUREDATE11", "SUREDATE12", "VERIFY_DAT", "RealVerify"], customer_rows)

    base_parts = [
        ("全合成機油 5W30 1L", "瓶", 320), ("全合成機油 0W20 1L", "瓶", 350), ("半合成機油 10W40 1L", "瓶", 230),
        ("機油芯 通用型", "個", 280), ("空氣芯 通用型", "個", 450), ("冷氣濾網 活性碳型", "個", 550),
        ("DOT4 煞車油 1L", "瓶", 480), ("長效水箱精 1L", "瓶", 360), ("自動變速箱油 ATF 1L", "瓶", 420),
        ("無段變速箱油 CVT 1L", "瓶", 490), ("齒輪油 75W90 1L", "瓶", 390), ("火星塞 標準型", "支", 280),
        ("火星塞 銥合金型", "支", 520), ("電瓶 55D23L", "顆", 3100), ("電瓶 46B24L", "顆", 2650),
        ("雨刷 24 吋", "支", 350), ("雨刷 18 吋", "支", 300), ("輪胎 205/55R16", "條", 2600),
        ("輪胎 225/65R17", "條", 3500), ("輪胎氣嘴", "個", 80), ("補胎膠片", "片", 60),
        ("冷媒 R134a 200g", "罐", 450), ("冷凍油 100ml", "瓶", 280), ("節氣門清潔劑 450ml", "罐", 260),
        ("煞車清潔劑 450ml", "罐", 220), ("煞車來令片 前輪通用型", "組", 1950),
        ("煞車來令片 後輪通用型", "組", 1650), ("煞車碟盤 前輪通用型", "片", 1850),
        ("方向機油 1L", "瓶", 430), ("雨刷精 2L", "瓶", 150), ("汽油芯 通用型", "個", 780),
        ("皮帶 6PK 系列", "條", 850), ("煞車燈泡 12V 21W", "顆", 90), ("大燈燈泡 H7 12V", "顆", 480),
        ("方向燈泡 12V 21W", "顆", 90), ("保險絲 15A", "個", 40), ("保險絲 20A", "個", 40),
        ("燃油添加劑 300ml", "瓶", 320), ("噴油嘴清潔劑 300ml", "瓶", 380), ("玻璃油膜清潔劑 250ml", "瓶", 280),
        ("矽膠水管接頭", "個", 180), ("冷卻水管束環", "個", 60), ("引擎腳膠 通用型", "個", 1900),
        ("避震器防塵套", "個", 450), ("李仔串 通用型", "支", 750), ("輪軸軸承 通用型", "顆", 1800),
        ("排氣管吊耳", "個", 220), ("空調濾網 抗菌型", "個", 650), ("變速箱墊片", "片", 320),
        ("機油洩油螺絲墊片", "片", 30),
    ]
    assert len(base_parts) == 50
    part_rows = []
    part_by_name = {}
    def part(name, unit, price):
        code = f"P{len(part_rows)+1:03}"
        part_rows.append((code, name, unit, str(price), str(round(price * .62))))
        part_by_name[name] = (code, unit, price)
    for row in base_parts:
        part(*row)
    for model in ["Altis", "Yaris", "RAV4", "Camry", "Sienta", "CR-V", "Fit", "Sentra", "X-Trail", "CX-5"]:
        for label, unit, price in [
            ("機油芯", "個", 300), ("空氣芯", "個", 480), ("冷氣濾網", "個", 580),
            ("煞車來令片（前）", "組", 2100), ("煞車來令片（後）", "組", 1750),
            ("雨刷組", "組", 720), ("火星塞組", "組", 1850), ("皮帶", "條", 980),
            ("水箱上水管", "條", 780), ("電瓶固定座", "個", 520),
        ]:
            part(f"{label}（{model} 適用）", unit, price)
    assert len(part_rows) == 150 and len(part_by_name) == 150
    add("Item.MDB", "Item", ["ItemNo", "ItemName", "Unit", "Sale_A", "Sell"], part_rows)

    services = [
        ("定期保養 5W30 全合成機油套裝", 239, [("全合成機油 5W30 1L", 4), ("機油芯 通用型", 1)]),
        ("定期保養 0W20 全合成機油套裝", 239, [("全合成機油 0W20 1L", 4), ("機油芯 通用型", 1)]),
        ("定期保養 10W40 半合成機油套裝", 199, [("半合成機油 10W40 1L", 4), ("機油芯 通用型", 1)]),
        ("機油芯更換", 180, [("機油芯 通用型", 1)]), ("空氣芯更換", 180, [("空氣芯 通用型", 1)]),
        ("冷氣濾網更換", 220, [("冷氣濾網 活性碳型", 1)]),
        ("自動變速箱油更換", 900, [("自動變速箱油 ATF 1L", 4)]),
        ("無段變速箱油更換", 980, [("無段變速箱油 CVT 1L", 4)]),
        ("煞車油更換", 500, [("DOT4 煞車油 1L", 1)]),
        ("前輪煞車來令片更換", 650, [("煞車來令片 前輪通用型", 1)]),
        ("後輪煞車來令片更換", 650, [("煞車來令片 後輪通用型", 1)]),
        ("水箱精更換", 600, [("長效水箱精 1L", 2)]),
        ("火星塞更換", 600, [("火星塞 標準型", 4)]),
        ("銥合金火星塞更換", 650, [("火星塞 銥合金型", 4)]),
        ("電瓶更換 55D23L", 300, [("電瓶 55D23L", 1)]),
        ("電瓶更換 46B24L", 300, [("電瓶 46B24L", 1)]),
        ("前擋雨刷更換", 180, [("雨刷 24 吋", 1), ("雨刷 18 吋", 1)]),
        ("四輪定位", 1200, []), ("輪胎換位", 500, []),
        ("補胎", 200, [("補胎膠片", 1)]),
        ("冷媒填充", 450, [("冷媒 R134a 200g", 1)]),
        ("節氣門清洗", 600, [("節氣門清潔劑 450ml", 1)]),
        ("噴油嘴清洗", 900, [("噴油嘴清潔劑 300ml", 1)]),
        ("齒輪油更換", 500, [("齒輪油 75W90 1L", 2)]),
        ("方向機油更換", 500, [("方向機油 1L", 1)]),
        ("汽油芯更換", 300, [("汽油芯 通用型", 1)]),
        ("前輪煞車碟盤更換", 1000, [("煞車碟盤 前輪通用型", 2)]),
        ("輪胎更換 205/55R16", 500, [("輪胎 205/55R16", 2), ("輪胎氣嘴", 2)]),
        ("輪胎更換 225/65R17", 500, [("輪胎 225/65R17", 2), ("輪胎氣嘴", 2)]),
        ("引擎皮帶更換", 700, [("皮帶 6PK 系列", 1)]),
        ("大燈燈泡更換", 180, [("大燈燈泡 H7 12V", 1)]),
        ("煞車燈泡更換", 150, [("煞車燈泡 12V 21W", 1)]),
        ("方向燈泡更換", 150, [("方向燈泡 12V 21W", 1)]),
        ("雨刷精補充", 100, [("雨刷精 2L", 1)]),
        ("空調抗菌濾網更換", 220, [("空調濾網 抗菌型", 1)]),
        ("冷凍油補充", 300, [("冷凍油 100ml", 1)]),
        ("煞車系統清潔", 450, [("煞車清潔劑 450ml", 1)]),
        ("玻璃油膜清潔", 300, [("玻璃油膜清潔劑 250ml", 1)]),
        ("燃油系統保養", 350, [("燃油添加劑 300ml", 1)]),
        ("水箱上水管更換", 750, [("矽膠水管接頭", 1), ("冷卻水管束環", 2)]),
        ("引擎腳膠更換", 1200, [("引擎腳膠 通用型", 1)]),
        ("避震器防塵套更換", 900, [("避震器防塵套", 2)]),
        ("李仔串更換", 800, [("李仔串 通用型", 2)]),
        ("輪軸軸承更換", 1500, [("輪軸軸承 通用型", 1)]),
        ("排氣管吊耳更換", 350, [("排氣管吊耳", 1)]),
        ("變速箱油底殼墊片更換", 900, [("變速箱墊片", 1)]),
        ("底盤異音檢查", 600, []), ("冷氣系統檢查", 500, []),
        ("煞車系統檢查", 450, []), ("電瓶充電系統檢查", 350, []),
        ("輪胎胎壓與胎紋檢查", 250, []), ("冷卻系統壓力檢查", 500, []),
        ("發電機輸出檢查", 500, []), ("雨刷噴水系統檢查", 250, []),
        ("皮帶張力檢查", 300, []), ("煞車油含水率檢查", 250, []),
        ("節氣門積碳檢查", 350, []), ("引擎故障碼讀取", 600, []),
        ("四輪煞車分泵檢查", 650, []), ("底盤螺絲扭力檢查", 400, []),
    ]
    assert len(services) == 60, len(services)
    fix_cols = ["FIXITEMNO", "FIXITEM", "FIXCASH", "FIXCOST", "NETIC"]
    for k in range(1, 7):
        fix_cols += [f"ItemNo{k}", f"ItemName{k}", f"ItemQty{k}", f"ItemSale{k}"]
    fix_rows = []
    for i, (name, labor, recommendations) in enumerate(services, 1):
        row = [f"S{i:03}", name, str(labor), str(round(labor*.5)), ""]
        for part_name, qty in recommendations:
            code, _, price = part_by_name[part_name]
            row += [code, part_name, str(qty), str(price)]
        row += [""] * (len(fix_cols) - len(row))
        fix_rows.append(row)
    add("FixItem.MDB", "FIXITEM", fix_cols, fix_rows)

    orders, part_lines, labor_lines = [], [], []
    repairs = [9, 14, 16, 19, 20, 21, 22, 26, 27, 29, 30, 31, 32, 34, 36, 39, 40, 42, 43, 44]
    crv_plan = [
        (10000, date(2024, 1, 20), [0, 4]),
        (20000, date(2024, 6, 18), [0, 4, 8, 11]),
        (30000, date(2024, 11, 15), [0, 4, 5, 16]),
        (40000, date(2025, 4, 14), [0, 4, 7, 8, 11]),
        (50000, date(2025, 9, 11), [0, 4, 9]),
        (60000, date(2026, 2, 8), [0, 4, 5, 8, 11, 13]),
    ]
    for car_index, car in enumerate(customer_rows):
        visits = 6 if car_index == 0 else (3 if car_index < 17 else 2)
        start_km = 20000 + (car_index * 3500) % 60000
        for visit in range(visits):
            if car_index == 0:
                km, when, picks = crv_plan[visit]
            else:
                km = ((start_km // 5000) + visit * (1 if car_index % 3 else 2)) * 5000
                when = date(2024, 3, 1) + timedelta(days=(car_index * 11) % 130 + visit * 285)
                picks = [car_index % 3]
                if km % 20000 == 0:
                    picks += [4, 8, 11]
                elif km % 10000 == 0:
                    picks += [4]
                if visit == visits - 1 and car_index % 3 == 0:
                    picks += [repairs[car_index % len(repairs)]]
                picks = list(dict.fromkeys(picks))
            number = f"F-{when:%y%m%d}-{car_index+1:02}-{visit+1}"
            total = 0
            for service_index in picks:
                name, labor, recommendation = services[service_index]
                labor_lines.append((number, car[2], f"S{service_index+1:03}", f"{name}（{km:,} 公里）" if service_index < 3 else name, "1", str(labor), str(labor)))
                total += labor
                for part_name, qty in recommendation:
                    code, unit, price = part_by_name[part_name]
                    part_lines.append((number, car[2], code, part_name, unit, str(qty), str(price), str(qty * price)))
                    total += qty * price
            orders.append((number, car[2], when.isoformat(), str(total), str(total), str(total), str(sum(int(x[-1]) for x in labor_lines if x[0] == number)), str(sum(int(x[-1]) for x in part_lines if x[0] == number)), str(km)))
    assert len(orders) == 100
    assert len({r[0] for r in orders}) == 100
    add("RCar089.MDB", "RCARFIX", ["FIX_NO", "CAR_ID", "DATE", "REALTOTAL", "TOTAL", "PAYED", "FIXTOTAL", "ITEMTOTAL", "MILEAGE"], orders)
    add("SCar089.MDB", "SCarfix", ["Fix_No", "Car_Id", "ItemNo", "ItemName", "Unit", "Quantity", "Sale", "Total"], part_lines)
    add("Fixrpt.mdb", "FIXRPT", ["Fix_No", "Car_Id", "FixItemNo", "FixItemName", "FixQuantity", "FixSale", "FixTotal"], labor_lines)
    add("PreRCar089.MDB", "PreRCarFix", ["估價單號", "車牌號碼", "估價日期", "總計", "估價金額"], [])
    add("PreSCar089.MDB", "PreSCarFix", ["估價單號", "零件代號", "零件名稱", "數量", "單價", "總計", "單位"], [])
    add("Cust_Pay.MDB", "Cust_Pay", ["Fix_No", "In_Date", "Cash", "CardPay", "Total"], [])
    add("WORK.MDB", "CUSTNOTPAY", ["Fix_No", "NotPays", "Payed", "RealTotals"], [])
    for file, entries in tables.items():
        with (folder / f"{file}.rows").open("w", encoding="utf-8", newline="\n") as handle:
            for table, columns, rows in entries:
                handle.write("\t".join(["TABLE", table, *columns]) + "\n")
                for row in rows:
                    assert len(row) == len(columns), (file, table, row)
                    assert all("\t" not in str(value) and "\n" not in str(value) for value in row)
                    handle.write("\t".join(["ROW", *(str(value) for value in row)]) + "\n")
    return len(orders), len(part_lines), len(labor_lines), customer_rows[0][2]
