# แผนแก้ไขรูป ER ให้ตรงกับฐานข้อมูลฉบับที่ 3

> **สถานะ:** แก้ส่วนที่ตัดสินแล้วเสร็จ (2026-12-13) · ส่วนที่รอทีม B ยังไม่วาด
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

## รอทีม B ยอมรับ

ยังไม่วาด จะแก้เมื่อทีม B ยอมรับงานที่เกี่ยวข้อง

| งาน | ไฟล์ | สิ่งที่ต้องแก้ |
|---|---|---|
| B-5 และ A-5 | `er-attendance` | เพิ่ม `education_level_id` ใน `registry.school_calendar` และเส้นไป `registry.education_level` |
| B-6 และ A-6 | `er-core` | เพิ่ม `display_name` ใน `registry.classroom` เป็นตัวเอียงตามแบบคอลัมน์ที่ B ตกลงเพิ่ม |
| B-4 และ A-4 | ไม่มี | `permission_key` ทั้ง 2 ค่าเป็นข้อมูลในตาราง ไม่ใช่โครงสร้าง จึงไม่ต้องแก้รูป |
