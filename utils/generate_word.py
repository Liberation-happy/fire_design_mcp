from docx import Document

template_data = {
    'factory_material': '钢铁',
    'factory_feature': '多层厂房',
    'fire_resistance_limit': '三级',
    'fire_hazard': '戊类',
    'designation_requirements': [
        {
            "designation_name": '防火墙',
            "burning_performance": '不燃性',
            "fire_resistance_rating": '3'
        },
        {
            "designation_name": '承重墙',
            "burning_performance": '不燃性',
            "fire_resistance_rating": '2'
        },
        {
            "designation_name": '楼梯间和前室的墙、电梯井的墙',
            "burning_performance": '不燃性',
            "fire_resistance_rating": '1.5'
        },
        {
            "designation_name": '疏散走道两侧的隔墙',
            "burning_performance": '不燃性',
            "fire_resistance_rating": '0.5'
        }
    ],
    'max_floors': 3,
    'max_fire_compartment_area': 3000,
    'evacuation_distance_value': 75
}


def generate_word(data):
    doc = Document("data/template/template.docx")

    # 遍历每个段落，替换占位符
    for paragraph in doc.paragraphs:
        for key, value in data.items():
            # 普通的值替换
            if not isinstance(value, list):
                if f'{{{key}}}' in paragraph.text:
                    paragraph.text = paragraph.text.replace(f'{{{key}}}', str(value))

    # 在指定位置插入表格（假设在最后一段之前）
    # 添加一个段落来描述表格
    doc.add_paragraph('指定的防火措施:')

    # 创建表格并设置列数
    table = doc.add_table(rows=1, cols=3)

    # 设置表头
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = '构件名称'
    hdr_cells[1].text = '燃烧性能'
    hdr_cells[2].text = '耐火等级（小时）'

    # 向表格中插入 `designation_requirements` 的内容
    for item in data['designation_requirements']:
        row_cells = table.add_row().cells
        row_cells[0].text = item['designation_name']
        row_cells[1].text = item['burning_performance']
        row_cells[2].text = item['fire_resistance_rating']

    # 保存生成的文档
    doc.save("output.docx")
    print("文档生成成功！")
