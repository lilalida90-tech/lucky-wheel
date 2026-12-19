#!/usr/bin/env python3
"""สร้าง index.html (หน้าหมุนจริง) และ admin.html (หน้าตั้งค่า) จาก template.html
แก้โค้ดที่ template.html แล้วรัน: python3 build.py"""
import io
t = io.open('template.html', encoding='utf-8').read()
io.open('index.html', 'w', encoding='utf-8').write(t.replace('@@MODE@@', 'spin'))
a = t.replace('@@MODE@@', 'admin').replace('<title>กงล้อจับฉลาก', '<title>ตั้งค่ากงล้อ').replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1)
io.open('admin.html', 'w', encoding='utf-8').write(a)

# เว็บแยกอีกชุดที่ไม่มีจุดลับ: /nodot/ (เก็บข้อมูลคนละที่กับเว็บหลัก)
import os
n = t.replace("const noDot=/nodot/.test(location.search+location.hash);", "const noDot=true;").replace("const KEY='lucky-wheel-v1';", "const KEY='lucky-wheel-nodot-v1';")
assert n != t and 'noDot=true' in n and 'lucky-wheel-nodot-v1' in n
os.makedirs('nodot', exist_ok=True)
io.open('nodot/index.html', 'w', encoding='utf-8').write(n.replace('@@MODE@@', 'spin'))
na = n.replace('@@MODE@@', 'admin').replace('<title>กงล้อจับฉลาก', '<title>ตั้งค่ากงล้อ').replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1)
io.open('nodot/admin.html', 'w', encoding='utf-8').write(na)
print('built index.html admin.html nodot/')
