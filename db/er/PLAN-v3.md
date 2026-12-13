# แผนแก้ไขรูป ER ให้ตรงกับฐานข้อมูลฉบับที่ 3

> **สถานะ:** เสร็จแล้ว (2026-12-13) · รอบ 1 แก้ชื่อและชนิด · รอบ 2 แก้ตามคำตอบของทีม B
> อ้างอิง: [change-list-by-team.md](../../cross-team/db/change-list-by-team.md) งาน A-10 · ไฟล์ขอบเขต [00](../design/00-core.md)–[05](../design/05-reports.md) · แผนฉบับก่อนอยู่ที่ [PLAN-v2.md](PLAN-v2.md)

## หลักการ

ฉบับที่ 3 ไม่วาดรูปใหม่ แก้เฉพาะข้อความในช่องเดิมของไฟล์ .drawio ตำแหน่งตาราง เส้น และขนาดกล่องคงเดิม ชื่อใหม่ยาวเท่าชื่อเดิม กล่องจึงไม่ต้องขยาย export PNG ใหม่ด้วย [er_render.py](er_render.py) ได้ขนาดภาพเท่าเดิม

## แก้แล้ว 2026-12-13

แก้ 14 ช่องใน 4 ไฟล์ ตามงาน A-1 และ A-2

| ไฟล์ | ตาราง | เดิม | ใหม่ |
|---|---|---|---|
| `er-core` | `registry.academic_year` | `academic_year` SMALLINT | INTEGER |
| `er-core` | `registry.semester` | `academic_year` SMALLINT | INTEGER |
| `er-core` | `registry.classroom` | `academic_year` SMALLINT | INTEGER |
| `er-core` | `registry.education_stage` | `th_stage_name` | `stage_name_th` |
| `er-core` | `registry.education_level` | `th_level_name` | `level_name_th` |
| `er-core` | `registry.employee` | `th_title`, `th_first_name`, `th_last_name` | `title_th`, `first_name_th`, `last_name_th` |
| `er-curriculum` | `registry.academic_year` | `academic_year` SMALLINT | INTEGER |
| `er-curriculum` | `curriculum` | `start_year` SMALLINT | INTEGER |
| `er-grading` | `registry.academic_year` | `academic_year` SMALLINT | INTEGER |
| `er-grading` | `grading_policy` | `academic_year` SMALLINT | INTEGER |
| `er-attendance` | `registry.academic_year` | `academic_year` SMALLINT | INTEGER |
| `er-attendance` | `registry.school_calendar` | `academic_year` SMALLINT | INTEGER |

ไม่ต้องแก้

- `learning_area.department_id` ตามงาน A-3 มีคอลัมน์และเส้นไป `registry.department` ใน `er-core` อยู่แล้ว
- `er-timetable` มี SMALLINT ที่เป็นวันในสัปดาห์และคาบ ไม่ใช่ปีการศึกษา
- `er-overview` ไม่มีชนิดข้อมูลหรือชื่อคอลัมน์ที่เปลี่ยน

## แก้รอบ 2 · 2026-12-13 หลังทีม B ตอบรับ

รอบนี้ต้องเพิ่มและลบตาราง จึงขยับตำแหน่งบางกล่อง เส้นใหม่เป็นเส้นหักมุมฉาก

| ไฟล์ | สิ่งที่แก้ | มาจาก |
|---|---|---|
| `er-core` | 🆕 ตาราง `teacher_learning_area` ใต้ `learning_area` เส้นไป `learning_area` ทางซ้าย และเส้นไป `registry.app_user` ใต้กรอบ Registry แล้วขึ้นทางขวา | A-11 |
| `er-core` | ลบ `learning_area.department_id` ลบกล่อง `registry.department` และเส้นที่เกี่ยว ลบ `department_id` ใน `registry.job_detail` | Q2 ทีม B ให้ `department` เป็นฝ่ายงาน |
| `er-core` | `registry.classroom` เพิ่ม `display_name` ตัวเอียง | R-16 |
| `er-core` | PK ตรงกับ v3: `history_id` เป็น `student_class_history_id` · `job_id` เป็น `job_detail_id` | ER v3 ของทีม B |
| `er-core` | กรอบ Registry เตี้ยลง ย้ายคำอธิบายสัญลักษณ์ลงล่าง | |
| `er-attendance` | `registry.school_calendar` เพิ่ม `education_level_id` ตัวเอียง ไม่วาดเส้นไป `registry.education_level` เพราะไม่มีตารางนั้นในรูปนี้ · หมายเหตุใต้รูปเป็น `event_type = 'holiday'` และอ่านผ่าน API | R-14, R-15 |
| `er-overview` | กลุ่ม 0 มี 3 ตาราง เพิ่ม `teacher_learning_area` · ลบ `registry.department` จากกล่อง Registry · หมายเหตุเป็น 50 ตาราง | |


`permission_key` 2 ค่าตาม R-13 เป็นข้อมูลในตาราง ไม่ต้องแก้รูป

## แก้รอบ 3 · 2026-12-13 ครูอ้าง `employee_id` (D6)

| ไฟล์ | สิ่งที่แก้ |
|---|---|
| `er-core` | `teacher_learning_area.user_id` เป็น `employee_id` เส้นย้ายไปเข้า `registry.employee` ทางขวา ร่วมแนวกับเส้นจาก `classroom_homeroom_teacher` และ `app_user` · เส้นตัดกันจากรอบ 2 หายไปแล้ว |
| `er-curriculum` | stub `registry.app_user` เปลี่ยนเป็น `registry.employee` เพราะในรูปนี้มีแค่เส้นของครู · `class_subject_teacher.user_id` เป็น `employee_id` · `teaching_group.advisor_id` ชื่อเดิม ชี้ไป `registry.employee` |
| `er-timetable` | stub เดิมเปลี่ยนเป็น `registry.employee` เส้นจาก `teacher_subject` และ `teacher_unavailability` คงเดิม · คอลัมน์ครู 5 ตารางเป็น `employee_id` · 🆕 stub `registry.app_user` ใต้ `notification` เส้น `recipient_user_id` เดินทางซ้ายลงไป |

