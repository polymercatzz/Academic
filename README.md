# ระบบบริหารจัดการงานวิชาการภายในโรงเรียน (Service A)

ระบบงานวิชาการ 1 ใน 3 service ของระบบโรงเรียน มี 5 ระบบย่อย ได้แก่ หลักสูตร ตารางสอน เช็คชื่อ บันทึกคะแนน และออกรายงาน

**เทอม 2:** ทำหลังบ้านทั้งหมดและขึ้นระบบใช้งานจริง เริ่มจากฐานข้อมูล
Stack ตามเล่ม: FastAPI + SQLAlchemy · PostgreSQL · Redis + Celery · Docker · Nginx · หน้าเว็บอยู่ใน Unified Web Portal (Next.js) ที่ใช้ร่วมกัน 3 ทีม

## โครงสร้าง

```
db/          ★ ฐานข้อมูลของทีม A: ข้อตกลง, design/ (ขอบเขต 0–5), er/
cross-team/  งานข้ามทีมกับทีม B และ C แยกตามประเภท: db/ (ข้อตกลงฐานข้อมูล), docs/ (เล่มของทีมอื่น)
docs/        เอกสารออกแบบที่ใช้เป็น requirement: use case, activity, state, algorithm, ADR
plan/        แผนเทอม 2 และข้อเสนอแนะของอาจารย์
term1/       งานเทอม 1 เก็บไว้อ้างอิง ไม่แก้อีก
  prototype/   ต้นแบบ HTML + ข้อมูลจำลอง
  report/      เล่มรายงาน (docx อยู่นอก git) และแผนการเขียนเล่ม
  db-v1/       ER ฉบับเก่า
  presentation/, Rule/
```

`backend/` และ `db/migrations/` จะสร้างเมื่อเริ่มเขียนโค้ด ไฟล์วิดีโอเดโมและภาพหน้าจอเก็บนอก repo ที่ `Documents\Academic_media\`

## เปิดต้นแบบเทอม 1

```
python -m http.server 8765 -d term1/prototype
```

แล้วเข้า `http://localhost:8765/` รายละเอียดอยู่ที่ [term1/prototype/README.md](term1/prototype/README.md)
