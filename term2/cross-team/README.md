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
| [data-dict-academic.md](db/data-dict-academic.md) | Data dictionary รวม 50 ตารางของทีม A สำหรับส่งทีม B และ C · สร้างด้วย `db/tools/build_data_dict.py` ห้ามแก้มือ |
| [cross-team.md](db/cross-team.md) | ข้อตกลงหลัก: ตารางที่ใช้ของทีม B แทน ตารางที่ทับกัน และข้อมูลที่ทีมอื่นดึงจากเรา |
| [cross-team-table-ownership.md](db/cross-team-table-ownership.md) | เทียบเจ้าของตารางทั้ง 3 ทีม |
| [cross-team-change-summary.md](db/cross-team-change-summary.md) | สรุปการแก้ฐานข้อมูลสำหรับทีม B และ C ส่งครั้งแรก 11 พ.ย. 2569 อัปเดต 15 ธ.ค. 2569 ตามข้อตกลงกับทีม B |
| [meeting-prep-v3.md](db/meeting-prep-v3.md) | เตรียมคุยรวม DB หลังทบทวน ER v3 ของทีม B |
| [change-list-by-team.md](db/change-list-by-team.md) | ข้อสรุปของทีม A ข้อตกลงคีย์หลัก และงานที่แต่ละทีมต้องแก้ |
| [for-registry-team.md](db/for-registry-team.md) | เอกสารส่งทีม B: สิ่งที่ขอให้แก้ใน ER v3 และจุดที่ชนกับทีม C |
| [reply-from-registry-2026-12-13.md](db/reply-from-registry-2026-12-13.md) | คำตอบของทีม B ต่อ `for-registry-team.md` |
| [reply-to-registry-2026-12-13.md](db/reply-to-registry-2026-12-13.md) | คำตอบของทีม A ต่อคำตอบของทีม B: N-1 ถึง N-6 รายการ FK ที่ชี้ไป `registry` และ API ที่ต้องใช้ |

## docs/ · เอกสารของทีมอื่น

| ไฟล์ | ทีม |
|---|---|
| [DEVELOPMENT OF MASTER DATA AND REGISTRATION MANAGEMENT SYSTEM FOR SCHOOLS.pdf](docs/DEVELOPMENT%20OF%20MASTER%20DATA%20AND%20REGISTRATION%20MANAGEMENT%20SYSTEM%20FOR%20SCHOOLS.pdf) | ทีม B เล่มโครงงาน 1 |
| [Student Care Track.pdf](docs/Student%20Care%20Track.pdf) | ทีม C เล่มโครงงาน 1 |

งานข้ามทีมประเภทอื่นในอนาคต เช่น API หรือการทดสอบรวม ให้เปิดโฟลเดอร์ย่อยใหม่ตามประเภท
