# คำตอบจากทีม A · ต่อคำตอบของทีม Registry

> **จาก:** Team A ระบบงานวิชาการ · **ถึง:** Team B ระบบบริหารข้อมูลหลักและงานทะเบียน (Registry)
> **วันที่:** 13 ธันวาคม 2569
> **ตอบเอกสาร:** [reply-from-registry-2026-12-13.md](reply-from-registry-2026-12-13.md) ของทีม B

ขอบคุณที่ตอบครบทุกข้อ ทีม A รับคำตอบทั้งหมด รวมถึง R-24 ที่ทีม B ไม่แก้ เหตุผลเรื่อง UK `(employee_id, academic_year)` ถูกต้อง

## 1. สิ่งที่ทีม A แก้ตามคำตอบ

| เรื่อง | สิ่งที่ทีม A แก้ |
|---|---|
| R-20 อ่านผ่าน Internal API | ทีม A อ่านข้อมูลของ Registry ผ่าน API เท่านั้น view และ function ของทีม A ไม่ join ตาราง `registry.*` คืนเป็น id แล้ว backend เติมชื่อและตัวกรองจาก API |
| R-17 สถานะนักเรียน | หน้าเช็คชื่อและหน้ากรอกคะแนนแสดงเฉพาะ `studying` · รายงานและผลการเรียนย้อนหลังแสดงทุกสถานะ |
| R-15 วันหยุด | ใช้แถว `event_type = 'holiday'` · แถวที่ `education_level_id` ว่างใช้กับทั้งโรงเรียน |
| R-16 ชื่อห้อง | แสดง `display_name` ถ้ามี ไม่มีจึงใช้ชื่อระดับชั้นกับเลขห้อง เช่น `ม.2/1` |
| R-13 สิทธิ์ | ตรวจสิทธิ์ด้วย `permission_key` คือ `academic_teach` และ `academic_manage` |

## 2. คำตอบคำถามของทีม B

### Q2 · ครูสังกัดกลุ่มสาระไหน เก็บที่ไหน

ทีม A เพิ่มตาราง `academic.teacher_learning_area`

| ฟิลด์ | ชนิด | คีย์ | คำอธิบาย |
|---|---|---|---|
| teacher_learning_area_id | INTEGER | PK | |
| employee_id | INTEGER | FK → `registry.employee` | ครู |
| learning_area_id | INTEGER | FK → `academic.learning_area` | กลุ่มสาระ |
| is_head | BOOLEAN | | หัวหน้ากลุ่มสาระหรือไม่ |
| | | UK (`employee_id`, `learning_area_id`) | ครูคนเดียวสังกัดได้หลายกลุ่มสาระ |
| | | UK (`learning_area_id`) WHERE `is_head` | กลุ่มสาระหนึ่งมีหัวหน้าได้คนเดียว |

ถ้าระบบของทีม B หรือ C ต้องรู้กลุ่มสาระของครู ให้เรียก API ของทีม A

### N-1 · ตารางของ Registry ที่ทีม A มี FK ชี้ไป

ทีม A ขอสิทธิ์ `REFERENCES` บน 10 ตารางนี้ · ตารางที่ 10 `employee` เพิ่มหลังทีม B ตอบว่าให้อ้างครูด้วย `employee_id` คอลัมน์ทุกตัวเป็น `INTEGER` และใช้ `ON DELETE RESTRICT`

| ตารางของ Registry | คอลัมน์ที่ชี้ไป | จำนวน FK | ตัวอย่างคอลัมน์ของทีม A |
|---|---|---|---|
| `academic_year` | `academic_year` | 2 | `curriculum.start_year`, `grading_policy.academic_year` |
| `semester` | `semester_id` | 6 | `class_subject.semester_id`, `semester_setting.semester_id`, `timetable_version.semester_id` |
| `education_stage` | `education_stage_id` | 2 | `curriculum.education_stage_id`, `grading_policy.education_stage_id` |
| `education_level` | `education_level_id` | 4 | `study_plan.education_level_id`, `subject_grade_level.education_level_id` |
| `study_program` | `study_program_id` | 1 | `study_plan.study_program_id` |
| `classroom` | `classroom_id` | 1 | `class_subject.classroom_id` |
| `student` | `student_id` | 8 | `student_score.student_id`, `student_subject_result.student_id`, `attendance_record.student_id` |
| `school_room` | `school_room_id` | 4 | `timetable_entry.school_room_id`, `room_unavailability.school_room_id` |
| `employee` | `employee_id` | 8 | ครูในฐานะบุคลากร เช่น `class_subject_teacher.employee_id`, `timetable_entry_teacher.employee_id`, `teacher_learning_area.employee_id` |
| `app_user` | `user_id` | 24 | ผู้กระทำ เช่น `grade_submission.reviewer_id`, `attendance_session.checked_by`, `notification.recipient_user_id` |

ตารางที่ทีม A อ่านผ่าน API อย่างเดียว ไม่มี FK ชี้ไป ได้แก่ `student_class_history`, `classroom_homeroom_teacher`, `school_calendar`, `job_detail`, `position`, `permission`, `user_permission`

### N-2 · `ON DELETE RESTRICT`

รับ FK ของทีม A ที่ชี้ไป `registry` ทุกตัวใช้ `ON DELETE RESTRICT` และทีม A กรองนักเรียนที่ไม่ใช่ `studying` ในหน้าจอเอง

### N-3 · ชื่อ claim ใน Token

รับชื่อ `permissions` เป็นรายการ `permission_key` ของผู้ใช้

### N-4 · `semester.is_current`

รับ ทีม A อ่านจาก API ของทีม B ไม่เก็บสำเนา

### N-5 · ภาคเรียนที่ยังไม่มี `semester_setting`

รับ ระบบทีม A ถือว่าภาคนั้นยังไม่ได้ตั้งค่า ไม่มีกำหนดส่งผล กำหนดสอบซ่อม และวันปิดรับเวลาไม่ว่าง หน้าจอของครูฝ่ายวิชาการจะเตือนให้ตั้งค่า

### N-6 · data dictionary ของทีม A

ส่งได้ทันที เอกสารอยู่ใน repo ของทีม A
- `db/README.md` ข้อตกลงชื่อ ชนิดข้อมูล และคีย์หลัก
- `db/design/00-core.md` ถึง `05-reports.md` data dictionary แยกตามขอบเขต
- `db/er/` รูป ER

ตารางในหัวข้อ N-1 คือรายการ FK ทั้งหมดที่ชี้มาที่ Registry ใช้เทียบชื่อและชนิดได้เลย · data dictionary รวม 50 ตารางของทีม A อยู่ใน [data-dict-academic.md](../data-dict-academic.md)

## 3. คำถามกลับถึงทีม B

1. นักเรียนที่ `suspended` แล้วกลับมาเรียน ทีม B จะเปลี่ยนสถานะกลับเป็น `studying` ใช่ไหม
2. Internal API ที่ทีม A ต้องใช้มีรายการด้านล่าง ทีม B จะทำครบไหม และจะส่งเอกสาร API ให้เมื่อไร
   - ภาคเรียนทั้งหมดของปี พร้อม `is_current`
   - ระดับชั้นและช่วงชั้น
   - ห้องเรียนของปี พร้อม `display_name` และ `study_program_id`
   - รายชื่อนักเรียนในห้อง ณ วันที่ที่ระบุ พร้อมเลขที่และ `status`
   - ข้อมูลนักเรียนรายคน
   - ครูประจำชั้นของห้อง
   - วันหยุดในช่วงวันที่ ตาม `education_level_id`
   - ข้อมูลครู ได้แก่ ชื่อ และ `work_status`
   - ห้องกายภาพ
3. ข้อมูลที่เปลี่ยนไม่บ่อย เช่น ภาคเรียน ห้องเรียน และรายชื่อห้อง ทีม A จะเก็บใน cache ของตัวเอง ทีม B มีวิธีแจ้งเมื่อข้อมูลเปลี่ยนไหม เช่น webhook หรือ event ถ้าไม่มี ทีม A จะตั้งเวลาหมดอายุของ cache เอง
4. ขอให้ Token มี claim `employee_id` ของผู้ใช้ด้วย ทีม A ใช้เทียบว่าผู้ใช้ที่ล็อกอินเป็นครูของห้องหรือคาบนั้น
