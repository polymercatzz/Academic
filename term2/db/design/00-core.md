# ขอบเขต 0 — ข้อมูลหลักที่ใช้ร่วมกัน

> **สถานะ:** ร่าง (2026-11-03) · **ฉบับที่ 2 (2026-11-11)** เปลี่ยนไปใช้ข้อมูลหลักของ Team B ตาม [cross-team.md](../../cross-team/db/cross-team.md) · ข้อตกลงการตั้งชื่อและชนิดข้อมูลอยู่ที่ [README.md](../README.md#ข้อตกลง)
>
> **ฉบับที่ 3 (2026-12-13):** ชื่อคอลัมน์ของ Team B ตรงกับ ER v3 เช่น `level_name_th` และ `first_name_th` · `academic_year` เป็น INTEGER · ตามคำตอบของทีม B วันเดียวกัน: อ่านข้อมูลของ B ผ่าน Internal API เท่านั้น · ตัด `learning_area.department_id` เพราะ B ให้ใช้ `learning_area` เป็นกลุ่มสาระแทน `department` · 🆕 `teacher_learning_area` · ค่าสถานะนักเรียน สิทธิ์ และ `display_name` ตกลงแล้ว ดู [cross-team.md](../../cross-team/db/cross-team.md)

ข้อมูลที่ทุกโมดูลอ้างถึง ได้แก่ ปีการศึกษา ภาคเรียน ระดับชั้น กลุ่มสาระ นักเรียน ห้องเรียน ครูประจำชั้น และผู้ใช้

**ตั้งแต่ฉบับที่ 2 ข้อมูลส่วนใหญ่ในขอบเขตนี้เป็นของ Team B** (schema `registry`) ระบบของเราอ่านอย่างเดียว ขอบเขตนี้มีตารางของเราเอง 3 ตาราง คือ `learning_area` `teacher_learning_area` และ `semester_setting` ส่วนตารางของ B ระบุไว้ในหัวข้อ 3.2 เฉพาะฟิลด์ที่เราใช้ (ไม่ใช่นิยามเต็ม นิยามเต็มอยู่ในรายงานของ B)

## 1. ที่มาในระบบจำลอง

| ข้อมูล | ใช้ที่ | ต้นทาง |
|---|---|---|
| ปีการศึกษาและภาคเรียนปัจจุบัน | `AcademicLayout.currentTerm` ใน [shared/academic-layout.js](../../../term1/prototype/shared/academic-layout.js), ตัวกรองปี / ภาคของทุกหน้ารายงาน, กำหนดส่งผลการเรียนใน grading | B (`registry.academic_year`, `registry.semester`) + `semester_setting` |
| ระดับชั้น และ ม.ต้น / ม.ปลาย | ตัวกรองระดับชั้นทุกหน้า, หลักสูตรแยกตามระดับ ([curriculum-management.html](../../../term1/prototype/curriculum/curriculum-management.html)), เกณฑ์การตัดสินผลแยกตามระดับ | B (`registry.education_level`, `registry.education_stage`) |
| กลุ่มสาระ | ตัวกรองกลุ่มสาระในหน้ารายวิชาและรายงาน | `learning_area` (ของเรา) |
| ครู | ครูผู้สอนในหลักสูตรและตารางสอน (`t01`–`t55`), ผู้ใช้ใน grading (`u1`–`u13`) | B (`registry.app_user`, `registry.employee`) |
| นักเรียน สถานะนักเรียน | grading (`seed.js`), ตัวกรองสถานะนักเรียนในทะเบียนสะสม (กำลังศึกษา / ย้ายสถานศึกษา / สำเร็จการศึกษา) | B (`registry.student`) |
| ห้องเรียน เลขที่ ครูประจำชั้น | ตารางกรอกคะแนนเรียงตามเลขที่, ห้องประจำชั้นในหน้าเช็คชื่อ (`HOMEROOM` ใน `attendance-core.js`) | B (`registry.classroom`, `registry.student_class_history`, `registry.classroom_homeroom_teacher`) |

## 2. ER

ตารางที่ขึ้นต้นด้วย `registry_` คือตารางของ Team B (`registry.<ชื่อ>`) Mermaid ใช้จุดในชื่อไม่ได้ จึงเขียนด้วยขีดล่าง

```mermaid
erDiagram
    registry_academic_year ||--o{ registry_semester : "แบ่งเป็น"
    registry_semester ||--o| semester_setting : "ค่าตั้งค่างานวิชาการ"
    registry_academic_year ||--o{ registry_classroom : "เปิดห้อง"
    registry_education_stage ||--o{ registry_education_level : "ช่วงชั้นของ"
    registry_education_level ||--o{ registry_classroom : "ระดับชั้นของ"
    registry_classroom ||--o{ registry_student_class_history : "มีนักเรียน"
    registry_student ||--o{ registry_student_class_history : "อยู่ห้อง"
    registry_classroom ||--o{ registry_classroom_homeroom_teacher : "มีครูประจำชั้น"
    registry_employee ||--o{ registry_classroom_homeroom_teacher : "เป็นครูประจำชั้น"
    registry_employee ||--o| registry_app_user : "บัญชีผู้ใช้"
    learning_area ||--o{ teacher_learning_area : "มีครู"
    registry_employee ||--o{ teacher_learning_area : "สังกัดกลุ่มสาระ"

    learning_area {
        INTEGER learning_area_id PK
        VARCHAR area_code UK
        VARCHAR area_name UK
        VARCHAR area_type
        SMALLINT sequence
    }
    teacher_learning_area {
        INTEGER teacher_learning_area_id PK
        INTEGER employee_id FK "registry.employee"
        INTEGER learning_area_id FK
        BOOLEAN is_head
    }
    semester_setting {
        INTEGER semester_id PK,FK
        DATE grade_submission_deadline
        DATE remedial_deadline
        DATE unavailability_deadline
    }
    registry_academic_year {
        INTEGER academic_year PK "พ.ศ."
        BOOLEAN is_active
    }
    registry_semester {
        INTEGER semester_id PK
        INTEGER academic_year FK
        INTEGER semester_no
        DATE start_date
        DATE end_date
        BOOLEAN is_current "B เพิ่ม"
    }
    registry_education_stage {
        INTEGER education_stage_id PK
        VARCHAR stage_code UK
        VARCHAR stage_name_th
    }
    registry_education_level {
        INTEGER education_level_id PK
        VARCHAR level_code UK
        VARCHAR level_name_th
        INTEGER education_stage_id FK
        INTEGER next_education_level_id FK
    }
    registry_student {
        INTEGER student_id PK
        VARCHAR student_code UK
        VARCHAR prefix
        VARCHAR first_name_th
        VARCHAR last_name_th
        VARCHAR status
        DATE status_effective_date
    }
    registry_classroom {
        INTEGER classroom_id PK
        INTEGER academic_year FK
        INTEGER education_level_id FK
        INTEGER room_no
        VARCHAR display_name "B เพิ่ม"
        INTEGER study_program_id FK
        INTEGER school_room_id FK
    }
    registry_student_class_history {
        INTEGER student_class_history_id PK
        INTEGER student_id FK
        INTEGER classroom_id FK
        INTEGER class_no
        DATE start_date
        DATE end_date
    }
    registry_classroom_homeroom_teacher {
        INTEGER classroom_homeroom_teacher_id PK
        INTEGER classroom_id FK
        INTEGER employee_id FK
    }
    registry_employee {
        INTEGER employee_id PK
        VARCHAR title_th
        VARCHAR first_name_th
        VARCHAR last_name_th
        VARCHAR role
    }
    registry_app_user {
        INTEGER user_id PK
        INTEGER employee_id UK
        VARCHAR access_role
        BOOLEAN is_active
    }
```

## 3. Data dictionary

รูปแบบคอลัมน์: **ฟิลด์ · ชนิดข้อมูล · คีย์ · Null · คำอธิบาย / ค่าที่เป็นไปได้** · ทุกตารางที่แก้ไขได้มี `created_at`, `updated_at` (`TIMESTAMPTZ NOT NULL DEFAULT now()`) ซึ่งไม่ได้เขียนซ้ำในแต่ละตาราง

**การเข้าถึงข้อมูลของ B** ตกลงเมื่อ 13 ธ.ค. 2569 FK ที่ชี้ไป `registry.*` เป็น FK จริงในฐานข้อมูล ใช้ `ON DELETE RESTRICT` ทุกตัว ทีม B ให้ role ของเราแค่สิทธิ์ `USAGE` บน schema และ `REFERENCES` บนตารางที่อ้าง **ไม่มีสิทธิ์ `SELECT`** การอ่านข้อมูลของ B ทุกอย่าง เช่น ชื่อ สถานะ ห้องของนักเรียน วันหยุด และภาคปัจจุบัน ทำผ่าน Internal API ของ B ใน backend เท่านั้น view และ function ของเราจึง join ตาราง `registry.*` ไม่ได้ ให้คืนเป็น id แล้ว backend เติมข้อมูลจาก API

### 3.1 ตารางของเรา

#### `learning_area` — กลุ่มสาระการเรียนรู้

| ฟิลด์ | ชนิดข้อมูล | คีย์ | Null | คำอธิบาย |
|---|---|---|---|---|
| learning_area_id | INTEGER | PK | N | รหัส |
| area_code | VARCHAR(10) | UK | N | รหัสย่อ เช่น `TH`, `MA`, `SC` |
| area_name | VARCHAR(100) | UK | N | `ภาษาไทย`, `คณิตศาสตร์`, `วิทยาศาสตร์และเทคโนโลยี`, … |
| area_type | VARCHAR(20) | | N | `learning_area` 8 กลุ่มสาระ · `activity` กิจกรรมพัฒนาผู้เรียน |
| sequence | SMALLINT | | N | ลำดับการแสดงผล |
| | | CHECK (`area_type IN ('learning_area', 'activity')`) | | |

- ใช้จัดหมวด `subject` ตามหลักสูตรแกนกลาง ทีม B ตกลงให้ตารางนี้เป็นกลุ่มสาระของทั้งระบบ ส่วน `registry.department` ใช้แบ่งฝ่ายงานของโรงเรียน เช่น ฝ่ายทะเบียน
- มี `activity` เพราะในระบบจำลองครูบางคนสังกัดกลุ่มกิจกรรมพัฒนาผู้เรียน (อ.สุนิสา ใน [personas.md](../../../docs/personas.md)) และรายงานแยกกิจกรรมเป็นกลุ่มของตัวเอง
- ตัวอักษรนำหน้ารหัสวิชา (ท ค ว …) ไม่ได้เก็บเป็นรหัสกลุ่มสาระ เพราะกลุ่มภาษาต่างประเทศมีหลายตัวอักษร (อ จ ญ ฝ) เรื่องนี้อยู่ในขอบเขต 1
- ครูสังกัดกลุ่มสาระไหนเก็บใน `teacher_learning_area` ด้านล่าง

#### `teacher_learning_area` — ครูสังกัดกลุ่มสาระ

🆕 ฉบับที่ 3 ทีม B ให้ใช้ `learning_area` ของเราเป็นกลุ่มสาระ แทน `registry.department` สังกัดกลุ่มสาระของครูจึงต้องเก็บฝั่งเรา

| ฟิลด์ | ชนิดข้อมูล | คีย์ | Null | คำอธิบาย |
|---|---|---|---|---|
| teacher_learning_area_id | INTEGER | PK | N | รหัส |
| employee_id | INTEGER | FK → registry.employee | N | ครู |
| learning_area_id | INTEGER | FK → learning_area | N | กลุ่มสาระที่สังกัด |
| is_head | BOOLEAN | | N | เป็นหัวหน้ากลุ่มสาระหรือไม่ ค่าเริ่มต้น `false` |
| | | UK (`employee_id`, `learning_area_id`) | | ครูคนเดียวสังกัดได้หลายกลุ่มสาระ แต่ไม่ซ้ำกลุ่มเดิม |
| | | UK (`learning_area_id`) WHERE `is_head` | | กลุ่มสาระหนึ่งมีหัวหน้าได้คนเดียว |

- อ้างครูด้วย `employee_id` ตามกติกาข้อ 8 เพราะครูบางคนอาจยังไม่มีบัญชีผู้ใช้
- ใช้กรองครูตามกลุ่มสาระในหน้ารายงานและหน้าจัดตารางสอน
- ไม่เก็บช่วงเวลา ครูย้ายกลุ่มสาระให้แก้แถวเดิม ประวัติย้อนหลังไม่ได้ใช้ในรายงาน

#### `semester_setting` — ค่าตั้งค่างานวิชาการของภาคเรียน

🆕 ฉบับที่ 2 รวมคอลัมน์ที่เดิมอยู่ใน `semester` ของเรา แต่ `registry.semester` ของ B ไม่มี

| ฟิลด์ | ชนิดข้อมูล | คีย์ | Null | คำอธิบาย |
|---|---|---|---|---|
| semester_id | INTEGER | PK, FK → registry.semester | N | ภาคเรียน (1:1) |
| grade_submission_deadline | DATE | | Y | กำหนดส่งผลการเรียน (ใช้ใน grading) |
| remedial_deadline | DATE | | Y | กำหนดสอบซ่อมของภาค หน้าภาพรวมของรายงานใช้นับ "สอบซ่อมเกินกำหนด" |
| unavailability_deadline | DATE | | Y | วันปิดรับเวลาไม่ว่างของครู (ใช้ในขอบเขต 3) |

ภาคเรียนที่ยังไม่มีแถวในตารางนี้ถือว่ายังไม่ได้ตั้งค่า (ทุกค่าเป็น NULL) ฝ่ายวิชาการตั้งค่าได้หลัง B สร้างภาคเรียนแล้ว

### 3.2 ตารางของ Team B ที่เราอ่าน

ข้อตกลงกับ B ไม่ใช่นิยามตารางเต็ม ชื่อเขียนตามรูปแบบที่ตกลง (snake_case) ในวงเล็บคือชื่อเดิมในรายงานของ B

| ตารางของ B | ฟิลด์ที่เราใช้ | ใช้ทำอะไร | แทนตารางเดิมของเรา |
|---|---|---|---|
| `registry.academic_year` (`AcademicYears`) | `academic_year` (INTEGER, PK = ปี พ.ศ. ตามที่ B ตกลงเปลี่ยน), `is_active` | เป้าหมาย FK `academic_year` ในทุกขอบเขต · B ไม่มี `start_date` / `end_date` ให้คำนวณจาก `MIN(start_date)` / `MAX(end_date)` ของ `registry.semester` ในปีนั้น | `academic_year` |
| `registry.semester` (`Semesters`) | `semester_id`, `academic_year`, `semester_no`, `start_date`, `end_date`, `is_current` (B เพิ่ม) | เป้าหมาย FK `semester_id` · ภาคเรียนปัจจุบันของทุกระบบ แทน `CURRENT_TERM` ในระบบจำลอง · B เป็นผู้เปลี่ยน `is_current` คนเดียว เราอ่านจาก API ไม่เก็บสำเนา | `semester` |
| `registry.education_level` (`EducationLevels`) | `education_level_id`, `level_code`, `level_name_th` (`ม.1`), `education_stage_id`, `next_education_level_id` | ระดับชั้น · เป้าหมาย FK `education_level_id` (เดิม `grade_level_id`) | `grade_level` |
| `registry.education_stage` (`EducationStage`) | `education_stage_id`, `stage_code` (`LOWER_SECONDARY`, `UPPER_SECONDARY`), `stage_name_th` | ม.ต้น / ม.ปลาย · แยกหลักสูตรและเกณฑ์การตัดสินผล (เดิมคอลัมน์ `grade_level.education_level`) | คอลัมน์ `education_level` |
| `registry.student` (`Student`) | `student_id`, `student_code`, `prefix`, `first_name_th`, `last_name_th`, `status`, `status_effective_date` | ชื่อนักเรียนในทุกหน้า · `status` มี 5 ค่า คือ `studying` กำลังศึกษา `suspended` พักการเรียน `transferred` ย้ายออก `resigned` ลาออก `graduated` จบ ดูกฎข้อ 5 | `student` |
| `registry.classroom` (`Classroom`) | `classroom_id`, `academic_year`, `education_level_id`, `room_no`, `display_name`, `study_program_id`, `school_room_id` | ห้องเรียนของปีการศึกษา · ชื่อที่แสดงใช้ `display_name` ถ้ามี ไม่มีจึงใช้ `level_name_th` + `/` + `room_no` เช่น `ม.2/1` · `study_program_id` เป็น NOT NULL ทุกห้องหาแผนการเรียนได้ · `study_program_id` ใช้หาแผนการเรียน (ขอบเขต 1) · `school_room_id` คือห้องประจำ (ขอบเขต 3) | `classroom` |
| `registry.student_class_history` (`StudentClassHistory`) | `student_id`, `classroom_id`, `class_no`, `start_date`, `end_date` | นักเรียนในห้องและเลขที่ · **หาห้องตามวันที่** (ห้องของนักเรียน ณ วันที่ X = แถวที่ `start_date <= X` และ `end_date IS NULL OR end_date >= X`) · B กันไม่ให้ช่วงวันที่ของนักเรียนคนเดียวกันซ้อนกัน จึงได้ห้องเดียวเสมอ | `student_classroom` |
| `registry.classroom_homeroom_teacher` (`ClassroomHomeroomTeacher`) | `classroom_id`, `employee_id` | ครูประจำชั้น · หน้าเช็คชื่อและรายงานการเข้าเรียน | `homeroom_teacher` |
| `registry.app_user` (`User`) | `user_id`, `employee_id`, `access_role`, `is_active` | เป้าหมาย FK ของผู้กระทำในทุกขอบเขต เช่น ผู้บันทึก ผู้อนุมัติ ผู้แก้ไข และผู้รับการแจ้งเตือน | `app_user` |
| `registry.employee` (`Employees`) | `employee_id`, `title_th`, `first_name_th`, `last_name_th`, `role` (บุคลากร / ครู) | `role` ใช้กรองเฉพาะครูในตัวเลือก · เป้าหมาย FK ของครูในฐานะบุคลากร ได้แก่ ครูผู้สอน ครูในตารางสอน ครูที่ปรึกษาชุมนุม และครูในกลุ่มสาระ · ชื่อครูในทุกหน้าและรายงาน | `app_user.prefix`, `first_name`, `last_name` |
| `registry.job_detail` (`JobDetails`) + `registry.position` | `position_id`, `work_status` | ตำแหน่งและสถานะการทำงานของครู ครูที่ออกแล้วมอบหมายสอนไม่ได้ · ครูหนึ่งคนมีแถวเดียว จึงอ่าน `work_status` ได้ตรง ๆ · สังกัดกลุ่มสาระเก็บใน `teacher_learning_area` ของเรา | `app_user.position`, `status` |
| `registry.permission` + `registry.user_permission` | `permission_key` | สิทธิ์ `academic_teach` ครูผู้สอน และ `academic_manage` ครูฝ่ายวิชาการ · backend อ่านจาก claim `permissions` ใน Token ที่ B ออก อ้างด้วย `permission_key` ไม่ใช้ id | `role`, `user_role` |

**ชนิดของ FK:** PK ของทุกทีมเป็น `INTEGER GENERATED BY DEFAULT AS IDENTITY` ตามหัวข้อ "คีย์หลัก" ใน [README.md](../README.md#ข้อตกลง) `registry.academic_year` ใช้ปี พ.ศ. เป็น PK ชนิด INTEGER FK ฝั่งเราจึงเป็น INTEGER ทั้งหมด รวมถึง `academic_year` · เดิม `grade_level_id` เป็น SMALLINT เปลี่ยนเป็น `education_level_id INTEGER`

## 4. กฎทางธุรกิจ (ใช้ constraint ไม่ได้)

1. ตั้ง `semester_setting` ได้เฉพาะภาคเรียนที่มีใน `registry.semester` · `grade_submission_deadline` ต้องอยู่ระหว่าง `start_date` กับ `end_date` ของภาค หรือไม่เกินกี่วันหลังปิดภาคตามที่งานวิชาการกำหนด
2. ข้อมูลของ B แก้จากระบบเราไม่ได้ ถ้าพบข้อมูลผิด (เช่น เลขที่ซ้ำ) ต้องแจ้ง B
3. ครูผู้สอนและครูประจำชั้นต้องมี `registry.job_detail.work_status` เป็นทำงานอยู่ · ผู้บันทึกและผู้อนุมัติต้องมี `registry.app_user.is_active` ด้วย
4. นักเรียนที่ย้ายออกหรือจบแล้ว แถวใน `registry.student_class_history` ของปีเก่าต้องไม่ถูกลบ เพราะผลการเรียนย้อนหลังอ้างถึง ทีม B ยืนยันแล้ว และ FK ที่ชี้ไป `registry` ใช้ `ON DELETE RESTRICT`
5. หน้าเช็คชื่อและหน้ากรอกคะแนนแสดงเฉพาะนักเรียน `status = 'studying'` · รายงานและผลการเรียนย้อนหลังแสดงทุกสถานะ เพราะผลของนักเรียนที่ย้ายออกหรือจบแล้วยังต้องดูได้
6. ภาคเรียนที่ B สร้างแล้วแต่ยังไม่มีแถวใน `semester_setting` หน้าจอของครูฝ่ายวิชาการต้องเตือนให้ตั้งค่า ระหว่างนั้นถือว่ายังไม่มีกำหนดส่งผลการเรียน กำหนดสอบซ่อม และวันปิดรับเวลาไม่ว่าง
7. ข้อมูลของ B ที่ต้องใช้ตรวจกฎ เช่น สถานะครูในข้อ 3 อ่านผ่าน API ใน backend ตรวจด้วย trigger ในฐานข้อมูลไม่ได้ เพราะไม่มีสิทธิ์ `SELECT`
8. **ครูอ้างด้วย `employee_id` ผู้กระทำอ้างด้วย `user_id`** ตกลง 2026-12-13 คอลัมน์ที่หมายถึงครูในฐานะบุคลากร 8 คอลัมน์ อ้าง `registry.employee` ครูที่ยังไม่มีบัญชีจึงถูกมอบหมายสอนได้ ส่วนคอลัมน์ผู้กระทำอ้าง `registry.app_user` เพราะต้องล็อกอินอยู่แล้ว · การตรวจว่าผู้ใช้ที่ล็อกอินเป็นครูของห้องหรือคาบนั้น ให้ backend ใช้ `employee_id` ของผู้ใช้ จาก Token หรือ `registry.app_user.employee_id` ผ่าน API แล้วเทียบกับคอลัมน์ครู

## 5. เทียบกับฉบับก่อน

### ฉบับที่ 3 (2026-12-13) เทียบกับฉบับที่ 2

| ฉบับที่ 2 | ฉบับที่ 3 | เหตุผล |
|---|---|---|
| `th_level_name`, `th_stage_name`, `th_title`, `th_first_name`, `th_last_name` | `level_name_th`, `stage_name_th`, `title_th`, `first_name_th`, `last_name_th` | ตรงกับชื่อใน ER v3 ของ B |
| `academic_year` SMALLINT | `academic_year` INTEGER | ตกลงร่วมกันวันที่ 13 ธ.ค. 2569 ให้ตรงกับ B ทั้งระบบ |
| `learning_area.department_id` รอตกลง | ❌ ตัด · 🆕 `teacher_learning_area` | ทีม B ให้ใช้ `learning_area` เป็นกลุ่มสาระของทั้งระบบ `department` ใช้แบ่งฝ่ายงาน |
| FK ไป `registry` เขียนเป็น FK ปกติ | FK จริง `ON DELETE RESTRICT` · อ่านข้อมูลผ่าน API เท่านั้น | ทีม B ให้แค่สิทธิ์ `REFERENCES` ไม่ให้ `SELECT` |
| คอลัมน์ครูอ้าง `registry.app_user` | ครูอ้าง `registry.employee` ผู้กระทำอ้าง `registry.app_user` ดูกฎข้อ 8 | ทีม B ตอบว่าให้อ้างครูด้วย `employee_id` เพราะครูบางคนอาจไม่มีบัญชี |
| สถานะนักเรียน สิทธิ์ และชื่อห้องพิเศษรอตกลง | ตกลงแล้ว ดูตาราง 3.2 และกฎข้อ 5 | ทีม B รับคำขอ R-13 R-16 R-17 |

### ฉบับที่ 2 (2026-11-11) เทียบกับฉบับที่ 1

| ฉบับที่ 1 | ฉบับที่ 2 | เหตุผล |
|---|---|---|
| `academic_year` | ❌ ใช้ `registry.academic_year` | B มีอยู่แล้ว และตกลงเปลี่ยน PK เป็นปี พ.ศ. FK ของเราจึงไม่ต้องแก้ |
| `semester` | ❌ ใช้ `registry.semester` + 🆕 `semester_setting` | คอลัมน์งานวิชาการ 3 ตัวที่ B ไม่มีย้ายมาตารางเสริม · `is_current` ขอ B เพิ่ม |
| `grade_level` (+ `education_level`) | ❌ ใช้ `registry.education_level` + `registry.education_stage` | FK `grade_level_id` ทุกตัว → `education_level_id` · `education_level` → `education_stage_id` |
| `student` | ❌ ใช้ `registry.student` | |
| `classroom` (+ `study_plan_id`, `home_room_id` จากขอบเขต 1, 3) | ❌ ใช้ `registry.classroom` | แผนการเรียนใช้ `study_program_id` ของ B · ห้องประจำใช้ `school_room_id` ของ B |
| `student_classroom` | ❌ ใช้ `registry.student_class_history` | ของ B มีช่วงวันที่ ตอบคำถามเรื่องย้ายห้องกลางปีที่เคยเปิดไว้ |
| `homeroom_teacher` | ❌ ใช้ `registry.classroom_homeroom_teacher` | |
| `app_user`, `role`, `user_role` | ❌ ใช้ `registry.app_user` + `employee` + `job_detail` + `permission` | |
| `learning_area` | `learning_area` + 🆕 `department_id` (รอตกลง) | ยังเป็นของเรา สังกัดครูอ่านจาก B |

### ฉบับที่ 1 เทียบกับ ER เดิม

| ER เดิม | ฉบับที่ 1 | เหตุผล |
|---|---|---|
| `academic_year INT` ซ้ำใน `Semester`, `Classroom`, `GradingPolicy` | 🆕 `academic_year` | ไม่มีที่ตรวจว่าปีนั้นมีจริง |
| `Semester` | `semester` + 🆕 `is_current` | ระบบจำลองต้องรู้ "ภาคปัจจุบัน" ทุกหน้า |
| `grade_level VARCHAR(10)` | 🆕 `grade_level` | ป้องกันพิมพ์ไม่ตรงกัน และเก็บ ม.ต้น / ม.ปลาย |
| `LearningArea` | `learning_area` + 🆕 `area_code`, `area_type`, `sequence` | แยกกิจกรรมพัฒนาผู้เรียน และเรียงลำดับตามหลักสูตรแกนกลาง |
| `User`, `Role`, `UserRole` | `app_user`, `role`, `user_role` (ฝ่ายทะเบียน) | `user` เป็นคำสงวนของ PostgreSQL |
| `StudentClassroom` | `student_classroom` + 🆕 `academic_year` | บังคับปีละ 1 ห้อง |
| `HomeroomTeacher` | `homeroom_teacher` | ใช้ทั้งเช็คชื่อและรายงาน |

## 6. คำถามที่ยังเปิดอยู่

- **ภาคฤดูร้อน** มีไหม ถ้ามี `registry.semester.semester_no` ต้องรับ `3` และตัดสินว่านับในการคำนวณ GPA หรือไม่

### ตกลงกับทีม B แล้ว

ทีม B ตอบรับเมื่อ 2026-12-13 รายละเอียดอยู่ใน [cross-team.md](../../cross-team/db/cross-team.md)

- **สถานะนักเรียน** 5 ค่า กำลังศึกษาคือ `studying` ดูตาราง 3.2 และกฎข้อ 5
- **บทบาทผู้ใช้** `academic_teach` และ `academic_manage` อ่านจาก claim `permissions` ใน Token
- **ชื่อห้องพิเศษ** `registry.classroom.display_name`
- **สังกัดกลุ่มสาระของครู** เก็บใน `teacher_learning_area`
