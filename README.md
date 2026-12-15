# กงล้อจับฉลาก

หน้าเว็บกงล้อหมุนจับฉลากสำหรับงานวันที่ 25 ธ.ค. 2026 เป็นไฟล์เดียว (`index.html`) ไม่ต้องติดตั้งอะไร

## ใช้งาน
- คนที่เปิดเว็บจะเห็นแค่กงล้อกับปุ่ม "หมุน!"
- เจ้าของเปิดส่วนตั้งค่าได้โดยเติม `#admin` ท้ายลิงก์ การแก้ตรงนั้นมีผลแค่เครื่องที่แก้
- ถ้าจะเปลี่ยนรายการรางวัลให้ทุกคนเห็น ต้องแก้รายการในฟังก์ชัน `defaults()` ใน `index.html`
- ปุ่ม "จอใหญ่" ใช้ตอนฉายขึ้นจอ

## เปิดเป็นเว็บด้วย GitHub Pages
1. Settings > General > Danger Zone > Change visibility > Public
2. Settings > Pages > Build and deployment > Source: Deploy from a branch, Branch: main, / (root) > Save
3. รอสักพัก เว็บจะอยู่ที่ https://lilalida90-tech.github.io/lucky-wheel/
