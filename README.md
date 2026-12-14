# ระบบบริหารจัดการงานวิชาการภายในโรงเรียน (Service A)

ระบบงานวิชาการ 1 ใน 3 service ของระบบโรงเรียน มี 5 ระบบย่อย ได้แก่ หลักสูตร ตารางสอน เช็คชื่อ บันทึกคะแนน และออกรายงาน

**เทอม 2:** ทำหลังบ้านทั้งหมดและขึ้นระบบใช้งานจริง เริ่มจากฐานข้อมูล
Stack ตามเล่ม: FastAPI + SQLAlchemy · PostgreSQL · Redis + Celery · Docker · Nginx · หน้าเว็บอยู่ใน Unified Web Portal (Next.js) ที่ใช้ร่วมกัน 3 ทีม

## เปิดดูผลงาน

### เทอม 1 · โครงงาน 1

| | ลิงก์ |
|---|---|
| **Demo** ต้นแบบระบบ 5 ระบบย่อย ใช้ข้อมูลจำลอง | [เปิด Demo](https://polymercatzz.github.io/Academic/term1/prototype/index.html) |
| เข้าแต่ละระบบย่อยโดยตรง | [หลักสูตร](https://polymercatzz.github.io/Academic/term1/prototype/curriculum/curriculum-management.html) · [ตารางสอน](https://polymercatzz.github.io/Academic/term1/prototype/timetable/timetable.html) · [บันทึกคะแนน](https://polymercatzz.github.io/Academic/term1/prototype/grading/scores.html) · [เช็คชื่อ](https://polymercatzz.github.io/Academic/term1/prototype/grading/attendance.html) · [รายงาน](https://polymercatzz.github.io/Academic/term1/prototype/reports/overview.html) |

### เทอม 2 · โครงงาน 2

| | ลิงก์ |
|---|---|
| **Plan** แผนงาน 3 ทีม ทั้งเทอมและรายสัปดาห์ของเดือนธันวาคม | [เปิด Plan](https://polymercatzz.github.io/Academic/term2/cross-team/plan/timeline.html) |
| แผนภาพรวมฉบับเต็ม | [overall-plan.md](term2/cross-team/plan/overall-plan.md) |
| ภาพรวมงานเทอม 2 | [term2/README.md](term2/README.md) |

## โครงสร้าง

```
term2/       ★ งานเทอม 2 ดู term2/README.md
  db/          ฐานข้อมูลของทีม A: ข้อตกลง, design/ (ขอบเขต 0–5), er/
  cross-team/  งานข้ามทีมกับทีม B และ C: plan/ (แผนรวม), api/, db/, docs/ (เล่มของทีมอื่น)
  plan/        แผนภายในทีมและข้อเสนอแนะของอาจารย์
docs/        เอกสารออกแบบที่ใช้เป็น requirement ทั้งสองเทอม: use case, activity, state, algorithm, ADR
term1/       งานเทอม 1 เก็บไว้อ้างอิง ไม่แก้อีก
  prototype/   ต้นแบบ HTML + ข้อมูลจำลอง
  report/      เล่มรายงาน (docx อยู่นอก git) และแผนการเขียนเล่ม
  db-v1/       ER ฉบับเก่า
  presentation/, Rule/
```

ไฟล์วิดีโอเดโมและภาพหน้าจอเก็บนอก repo ที่ `Documents\Academic_media\`

## เปิดต้นแบบเทอม 1

```
python -m http.server 8765 -d term1/prototype
```

แล้วเข้า `http://localhost:8765/` รายละเอียดอยู่ที่ [term1/prototype/README.md](term1/prototype/README.md)
