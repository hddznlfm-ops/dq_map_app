"""
ECOTOX 数据库爬虫 - 使用 Selenium (Edge) 抓取农药毒性数据
目标：搜索 Atrazine（阿特拉津）的急性和慢性毒性数据
"""

import time
import json
import re
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import pandas as pd

# ========== 配置 ==========
CHEMICAL_NAME = "Atrazine"  # 阿特拉津（一种常用除草剂）
OUTPUT_FILE = "ecotox_atrazine_data.xlsx"
MAX_RECORDS = 50  # 最多抓取50条记录

# ========== 设置 Edge 驱动 ==========
options = webdriver.EdgeOptions()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
options.binary_location = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

print("正在启动 Edge 浏览器...")
driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()), options=options)
wait = WebDriverWait(driver, 30)

def wait_for_page_load():
    """等待页面加载完成"""
    time.sleep(2)
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

def extract_table_data():
    """从当前页面提取表格数据"""
    records = []
    try:
        time.sleep(1)
        # 查找数据表格
        table = driver.find_element(By.CSS_SELECTOR, "#searchDataTableDiv table")
        rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")
        
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) >= 10:
                # ECOTOX 表格列结构:
                # 0: CAS号\n化学物质名
                # 1: Purity
                # 2: Purity Type
                # 3: Purity %
                # 4: 拉丁名\n常用名
                # 5: Species Group
                # 6: Life Stage
                # 7: Duration
                # 8: Exposure Type
                # 9: Media
                # 10: Location (Lab/Field)
                
                chem_text = cells[0].text.strip()
                # ECOTOX 格式: CAS号\n化学物质名
                chem_parts = chem_text.split("\n", 1)
                cas_number = chem_parts[0].strip() if chem_parts else ""
                chem_name = chem_parts[1].strip() if len(chem_parts) > 1 else chem_parts[0].strip()
                
                species_text = cells[4].text.strip()
                species_parts = species_text.split("\n", 1)
                species_latin = species_parts[0].strip() if species_parts else species_text
                species_common = species_parts[1].strip() if len(species_parts) > 1 else ""
                
                record = {
                    "chemical": chem_name,
                    "cas": cas_number,
                    "purity": cells[1].text.strip(),
                    "purity_type": cells[2].text.strip(),
                    "purity_pct": cells[3].text.strip(),
                    "species": species_latin,
                    "common_name": species_common,
                    "species_group": cells[5].text.strip(),
                    "life_stage": cells[6].text.strip(),
                    "duration": cells[7].text.strip(),
                    "exposure_type": cells[8].text.strip(),
                    "media": cells[9].text.strip(),
                    "location": cells[10].text.strip() if len(cells) > 10 else "",
                }
                records.append(record)
    except Exception as e:
        print(f"  提取表格数据时出错: {e}")
    
    return records

def save_to_excel(all_records, filename):
    """保存数据到 Excel 文件"""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Atrazine毒性数据"
    
    header_font = Font(name="微软雅黑", bold=True, size=11, color="FFFFFF")
    header_fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
    header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell_alignment = Alignment(vertical="center", wrap_text=True)
    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )
    
    columns = [
        ("序号", 8),
        ("化学物质", 30),
        ("CAS号", 25),
        ("纯度", 15),
        ("纯度类型", 12),
        ("纯度(%)", 10),
        ("物种（拉丁名）", 30),
        ("物种（常用名）", 25),
        ("物种分组", 25),
        ("生命阶段", 15),
        ("暴露时长", 15),
        ("暴露类型", 15),
        ("介质", 12),
        ("测试地点", 12),
    ]
    
    for col_idx, (col_name, col_width) in enumerate(columns, 1):
        cell = ws.cell(row=1, column=col_idx, value=col_name)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = thin_border
        ws.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = col_width
    
    for row_idx, record in enumerate(all_records, 2):
        values = [
            row_idx - 1,
            record.get("chemical", ""),
            record.get("cas", ""),
            record.get("purity", ""),
            record.get("purity_type", ""),
            record.get("purity_pct", ""),
            record.get("species", ""),
            record.get("common_name", ""),
            record.get("species_group", ""),
            record.get("life_stage", ""),
            record.get("duration", ""),
            record.get("exposure_type", ""),
            record.get("media", ""),
            record.get("location", ""),
        ]
        for col_idx, value in enumerate(values, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.alignment = cell_alignment
            cell.border = thin_border
    
    wb.save(filename)
    print(f"\n✅ 数据已保存到: {filename}")
    print(f"   共 {len(all_records)} 条记录")

try:
    # ========== 步骤1: 打开搜索页面 ==========
    print("\n📡 正在打开 ECOTOX 搜索页面...")
    driver.get("https://cfpub.epa.gov/ecotox/search.cfm")
    wait_for_page_load()
    time.sleep(3)
    print("✅ 页面加载完成")
    
    # ========== 步骤2: 展开 Chemicals 参数面板 ==========
    print("\n🔧 展开 Chemicals 参数面板...")
    chem_toggle = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-toggle="chemicalsParamsSidebar"]'))
    )
    driver.execute_script("arguments[0].click();", chem_toggle)
    time.sleep(1)
    print("✅ Chemicals 面板已展开")
    
    # ========== 步骤3: 输入化学物质名称 ==========
    print(f"\n🔍 正在搜索化学物质: {CHEMICAL_NAME}")
    
    chem_input = wait.until(
        EC.presence_of_element_located((By.ID, "txAdvancedChemicalEntries"))
    )
    chem_input.clear()
    chem_input.send_keys(CHEMICAL_NAME)
    print("✅ 已输入化学物质名称")
    
    # 选择搜索类型为 "Contains"
    try:
        contains_radio = driver.find_element(By.ID, "RBCHEMSEARCHTYPE_C")
        if not contains_radio.is_selected():
            driver.execute_script("arguments[0].click();", contains_radio)
        print("✅ 已选择搜索类型: Contains")
    except Exception as e:
        print(f"⚠️ 设置搜索类型时出错: {e}")
    
    # ========== 步骤4: 点击 Update Search 按钮 ==========
    print("\n🔄 正在执行搜索...")
    update_btn = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.update-search"))
    )
    driver.execute_script("arguments[0].click();", update_btn)
    
    time.sleep(5)
    wait_for_page_load()
    print("✅ 搜索完成")
    
    # ========== 步骤5: 等待结果表格出现 ==========
    print("\n📊 正在等待结果表格...")
    try:
        wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#searchDataTableDiv table"))
        )
        print("✅ 结果表格已加载")
    except Exception as e:
        print(f"⚠️ 结果表格未出现: {e}")
        with open("debug_page.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("   已保存页面源码到 debug_page.html")
    
    # ========== 步骤6: 提取数据 ==========
    all_records = []
    
    try:
        count_elem = driver.find_element(By.CSS_SELECTOR, "#recordCount-results")
        total_text = count_elem.text
        print(f"📈 总记录数: {total_text}")
    except:
        print("⚠️ 无法获取总记录数")
    
    records = extract_table_data()
    all_records.extend(records)
    print(f"📝 当前页提取到 {len(records)} 条记录")
    
    # 翻页
    page_num = 1
    while len(all_records) < MAX_RECORDS:
        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, ".paginate_button.next:not(.disabled)")
            if "disabled" in next_btn.get_attribute("class"):
                break
            
            driver.execute_script("arguments[0].click();", next_btn)
            page_num += 1
            time.sleep(3)
            wait_for_page_load()
            
            records = extract_table_data()
            all_records.extend(records)
            print(f"📝 第 {page_num} 页提取到 {len(records)} 条记录 (累计: {len(all_records)})")
            
            if len(records) == 0:
                break
        except Exception as e:
            print(f"⚠️ 翻页结束: {e}")
            break
    
    # ========== 步骤7: 保存数据 ==========
    if all_records:
        save_to_excel(all_records[:MAX_RECORDS], OUTPUT_FILE)
    else:
        print("\n❌ 未提取到任何数据")
        with open("debug_page.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("   已保存页面源码到 debug_page.html")

except Exception as e:
    print(f"\n❌ 发生错误: {e}")
    import traceback
    traceback.print_exc()
    with open("debug_error.html", "w", encoding="utf-8") as f:
        f.write(driver.page_source)
    print("   已保存错误页面源码到 debug_error.html")

finally:
    print("\n🔚 关闭浏览器...")
    driver.quit()
    print("✅ 程序结束")

# ========== 额外步骤: 用 pandas 导出 clean_data.xlsx ==========
if all_records:
    print("\n📦 正在用 pandas 导出 clean_data.xlsx ...")
    # 构建 DataFrame
    rows_for_df = []
    for i, rec in enumerate(all_records[:MAX_RECORDS], 1):
        rows_for_df.append({
            "序号": i,
            "化学物质": rec.get("chemical", ""),
            "CAS号": rec.get("cas", ""),
            "纯度": rec.get("purity", ""),
            "纯度类型": rec.get("purity_type", ""),
            "纯度(%)": rec.get("purity_pct", ""),
            "物种（拉丁名）": rec.get("species", ""),
            "物种（常用名）": rec.get("common_name", ""),
            "物种分组": rec.get("species_group", ""),
            "生命阶段": rec.get("life_stage", ""),
            "暴露时长": rec.get("duration", ""),
            "暴露类型": rec.get("exposure_type", ""),
            "介质": rec.get("media", ""),
            "测试地点": rec.get("location", ""),
        })
    df_clean = pd.DataFrame(rows_for_df)
    df_clean.to_excel("clean_data.xlsx", index=False)
    print(f"✅ 已保存 clean_data.xlsx，共 {len(df_clean)} 条记录")
else:
    print("\n⚠️ 没有数据，跳过 clean_data.xlsx 导出")
