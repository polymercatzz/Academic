# งานข้ามทีม

เอกสารที่ทีม A ใช้ประสานกับทีม B (Registry: ข้อมูลหลัก ทะเบียน บุคลากร สิทธิ์) และทีม C (Student Care: ดูแลนักเรียน) แยกตามประเภทงาน

## plan/ · แผนรวม

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| [timeline.html](plan/timeline.html) | แผนงานแบบภาพ ทั้งเทอมและรายสัปดาห์ของเดือนธันวาคม เปิดในเบราว์เซอร์ |
| [overall-plan.md](plan/overall-plan.md) | ร่างแผนภาพรวม 3 ทีมในโครงงาน 2 กำหนดการ บทบาท เรื่องที่ต้องตกลง และที่ deploy |

## api/ · API ระหว่างทีม

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| [academic-api-for-others.md](api/academic-api-for-others.md) | ร่าง Internal API ที่ทีม A ให้ทีม B และ C |

## db/ · ฐานข้อมูล

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| [cross-team.md](db/cross-team.md) | ข้อตกลงทั้งหมด: ใครเป็นเจ้าของตารางไหน ใช้ของทีม B อะไร ข้อมูลที่ทีมอื่นดึงจากเรา คีย์หลัก และการตั้งชื่อ |
| [pending.md](db/pending.md) | เรื่องที่ยังค้าง แยกตามทีม ใช้เปิดตอนประชุม |
| [data-dict-academic.md](db/data-dict-academic.md) | Data dictionary รวม 50 ตารางของทีม A สำหรับส่งทีม B และ C · สร้างด้วย `db/tools/build_data_dict.py` ห้ามแก้มือ |
| [archive/](db/archive/) | จดหมายโต้ตอบกับทีม B เมื่อ 13 ธ.ค. 2569 เก็บเป็นหลักฐาน ไม่แก้เนื้อหา |

## docs/ · เอกสารของทีมอื่น

| ไฟล์ | ทีม |
|---|---|
| [DEVELOPMENT OF MASTER DATA AND REGISTRATION MANAGEMENT SYSTEM FOR SCHOOLS.pdf](docs/DEVELOPMENT%20OF%20MASTER%20DATA%20AND%20REGISTRATION%20MANAGEMENT%20SYSTEM%20FOR%20SCHOOLS.pdf) | ทีม B เล่มโครงงาน 1 |
| [Student Care Track.pdf](docs/Student%20Care%20Track.pdf) | ทีม C เล่มโครงงาน 1 |

งานข้ามทีมประเภทอื่นในอนาคต เช่น API หรือการทดสอบรวม ให้เปิดโฟลเดอร์ย่อยใหม่ตามประเภท
