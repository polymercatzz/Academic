# ข้อตกลงฐานข้อมูลข้ามทีม (Team A · B · C)

> **อัปเดต:** 15 ธันวาคม 2569 · รวมข้อตกลงเมื่อ 11 พ.ย. และ 13 ธ.ค. 2569
> **เรื่องที่ยังค้าง:** [pending.md](pending.md) · **ตารางทั้งหมดของ Team A:** [data-dict-academic.md](data-dict-academic.md) · **จดหมายโต้ตอบกับ Team B:** [archive/](archive/)
>
> ข้อที่เกี่ยวกับ Team C นอกจากเรื่องคุณลักษณะอันพึงประสงค์ ยังรอ Team C ยืนยัน

ทั้ง 3 ระบบใช้ Web Portal, API Gateway (Nginx) และ PostgreSQL ตัวเดียวกัน แต่ละทีมมี schema ของตัวเอง

| ทีม | schema | เจ้าของข้อมูล | อ้างอิง |
|---|---|---|---|
| A (เรา) | `academic` | หลักสูตร ตารางสอน เช็คชื่อ คะแนน ผลการเรียน อ่าน คิดวิเคราะห์ และเขียน | [db/design/](../../db/design/) |
| B | `registry` | นักเรียน ห้องเรียน ปี / ภาค ระดับชั้น บุคลากร บัญชีและสิทธิ์ ปฏิทิน อาคารสถานที่ · ปพ.1, ปพ.2 | [เล่มโครงงาน 1](../docs/DEVELOPMENT%20OF%20MASTER%20DATA%20AND%20REGISTRATION%20MANAGEMENT%20SYSTEM%20FOR%20SCHOOLS.pdf) หัวข้อ 3.4 |
| C | `care` (รอยืนยัน) | เยี่ยมบ้าน พฤติกรรม คัดกรอง แบบประเมิน คุณลักษณะอันพึงประสงค์ · ปพ.3–7, บัตรนักเรียน | [เล่มโครงงาน 1](../docs/Student%20Care%20Track.pdf) หัวข้อ 3.6 |

```mermaid
flowchart LR
    B["Team B · registry<br/>ข้อมูลหลัก + IAM"]
    A["Team A · academic"]
    C["Team C · care"]
    B -- "นักเรียน ห้อง ปี/ภาค ระดับชั้น<br/>ครู ห้องกายภาพ วันหยุด สิทธิ์" --> A
    B -- "นักเรียน ห้อง ภาค ครู สิทธิ์" --> C
    A -- "ผลการเรียน หน่วยกิต<br/>สถานะอนุมัติผล" --> B
    A -- "ผลการเรียน ผลชุมนุม เวลาเรียน<br/>อ่าน คิดวิเคราะห์ เขียน" --> C
    C -- "คุณลักษณะอันพึงประสงค์" --> A
```

## 0. ข้อตกลง

### การเชื่อมระบบ

| เรื่อง | ข้อตกลง |
|---|---|
| ฐานข้อมูล | PostgreSQL ตัวเดียว แยก schema ต่อทีม · อ้างข้าม schema ด้วย FK จริง ใช้ `ON DELETE RESTRICT` ไม่เก็บสำเนา |
| การอ่านข้อมูลของ B | ผ่าน Internal API ของ B เท่านั้น · role ของทีมอื่นได้แค่ `USAGE` บน schema และ `REFERENCES` บนตารางที่อ้าง ไม่มี `SELECT` |
| ข้อมูลที่เปลี่ยนไม่บ่อย | A เก็บ cache ใน Redis และตั้งเวลาหมดอายุเอง B ไม่มี webhook |
| ลำดับ migration | สร้าง `registry` ก่อน เพราะทีมอื่นมี FK ชี้ไป |
| คีย์หลักและการตั้งชื่อ | ดูหัวข้อ 5 |

### ข้อมูลหลัก

| เรื่อง | ข้อตกลง |
|---|---|
| เจ้าของ | A ใช้ตารางของ B แทนตารางข้อมูลหลักของตัวเอง 10 ตาราง (หัวข้อ 1) |
| ปีการศึกษา | `registry.academic_year` ใช้ปี พ.ศ. เป็น PK ชนิด `INTEGER` เช่น `2569` |
| ภาคเรียนปัจจุบัน | `registry.semester.is_current` มีได้ภาคเดียว B เปลี่ยนคนเดียว ทีมอื่นอ่านจาก API ไม่เก็บสำเนา |
| กำหนดเวลางานวิชาการ | เก็บใน `academic.semester_setting` · B สร้างภาคเรียนก่อน แล้ว A เพิ่มแถว ภาคที่ยังไม่มีแถวถือว่ายังไม่ได้ตั้งค่า |
| ห้องกายภาพ | `registry.school_room` เพิ่ม `room_code`, `short_name`, `room_type`, `max_classes`, `is_active` · `room_type` มี `regular`, `lab`, `computer`, `sport`, `art`, `music` |
| ชื่อห้องเรียน | แสดง `registry.classroom.display_name` ถ้ามี ไม่มีจึงใช้ชื่อปกติ เช่น `ม.2/1` |
| สถานะนักเรียน | `studying`, `suspended`, `transferred`, `resigned`, `graduated` · กำลังศึกษาคือ `studying` · นักเรียนที่พักการเรียนแล้วกลับมา B เปลี่ยนกลับเป็น `studying` |
| ห้องของนักเรียน | นักเรียนหนึ่งคนอยู่ได้ห้องเดียวในแต่ละวัน B กันไม่ให้ช่วงวันที่ใน `student_class_history` ซ้อนกัน |
| การลบ | B ไม่ลบนักเรียน บุคลากร และแถวเก่าใน `student_class_history` ใช้สถานะแทน |
| วันหยุด | `registry.school_calendar` แถวที่ `event_type = 'holiday'` · `education_level_id` ว่างหมายถึงหยุดทั้งโรงเรียน · วันที่งดเรียนทั้งวันลงเป็น `holiday` เสมอ รวมถึงวันสอบ O-NET และกีฬาสี |

### ครู สิทธิ์ และงานที่แบ่งกัน

| เรื่อง | ข้อตกลง |
|---|---|
| อ้างครู | ครูในฐานะบุคลากรอ้าง `registry.employee.employee_id` เพราะครูบางคนอาจยังไม่มีบัญชี · ผู้กระทำ เช่น ผู้บันทึกและผู้อนุมัติ อ้าง `registry.app_user.user_id` |
| สถานะการทำงานของครู | อ่านจาก `registry.job_detail.work_status` · ครูหนึ่งคนมี `job_detail` แถวเดียว เลื่อนตำแหน่งให้แก้แถวเดิม ไม่เก็บประวัติ |
| สิทธิ์ | `academic_teach` ครูผู้สอน · `academic_manage` ครูฝ่ายวิชาการ อ้างด้วย `permission_key` จาก claim `permissions` ใน Token ครูคนเดียวมีทั้งสองสิทธิ์ได้ |
| กลุ่มสาระ | `academic.learning_area` เป็นกลุ่มสาระของทั้งระบบ · สังกัดครูเก็บใน `academic.teacher_learning_area` · `registry.department` ใช้แบ่งฝ่ายงาน |
| คุณลักษณะอันพึงประสงค์ | Team C เป็นเจ้าของ (หัวข้อ 3) |
| ใบลาและบัตรสาย | อยู่นอกขอบเขตทุกทีม ครูกดสถานะ "ลา" และ "สาย" เองในหน้าเช็คชื่อ |

## 1. ตารางที่ตัดออก ใช้ของ B แทน

| ตารางเดิมของเรา | ใช้ของ B (ชื่อเดิมในรายงาน B) | การเปลี่ยนแปลงฝั่งเรา |
|---|---|---|
| `academic_year` | `registry.academic_year` (`AcademicYears`) | วันเริ่มและวันจบปี คำนวณจาก `MIN(start_date)` / `MAX(end_date)` ของภาคเรียนในปีนั้น |
| `semester` | `registry.semester` (`Semesters`) | กำหนดเวลา 3 ตัวย้ายไป `semester_setting` |
| `grade_level` | `registry.education_level` (`EducationLevels`) + `registry.education_stage` (`EducationStage`) | `grade_level_id` → `education_level_id` · ม.ต้น / ม.ปลาย ใน `curriculum`, `grading_policy` → `education_stage_id` |
| `student` | `registry.student` (`Student`) | อ่านอย่างเดียว |
| `classroom` | `registry.classroom` (`Classroom`) | ห้องประจำใช้ `school_room_id` · แผนการเรียนหาจาก `study_program_id` (หัวข้อ 2) |
| `student_classroom` | `registry.student_class_history` (`StudentClassHistory`) | หาห้องของนักเรียนตามวันที่ จาก `start_date` / `end_date` · `class_no` มีใน B |
| `homeroom_teacher` | `registry.classroom_homeroom_teacher` (`ClassroomHomeroomTeacher`) | `user_id` → `employee_id` |
| `app_user` (+ `role`, `user_role`) | `registry.app_user` (`User`) + `employee` + `job_detail` + `position` + `permission` + `user_permission` | ชื่อจาก `employee` · ตำแหน่งจาก `job_detail.position_id` · สถานะจาก `job_detail.work_status` |
| `room` | `registry.school_room` (`SchoolRoom`) + `registry.building` | `room_id` → `school_room_id` |
| `school_holiday` | `registry.school_calendar` (`SchoolCalendar`) | ของ B เป็นช่วงวันที่ ต้องกระจายเป็นรายวันตอนเช็คชื่อ |

**ผล:** จาก 58 ตาราง ตัดออก 10 เพิ่ม `semester_setting` และ `teacher_learning_area` เหลือ **50 ตาราง** · FK ที่ชี้ไป `registry` มี 60 คอลัมน์ใน 10 ตาราง ดูรายการใน [data-dict-academic.md หัวข้อ 3](data-dict-academic.md)

## 2. ตารางที่ทับกับ B บางส่วน แต่ยังเป็นของเรา

| ตารางของเรา | ตารางของ B | ข้อตกลง |
|---|---|---|
| `learning_area` | `registry.department` | คนละเรื่องกัน ไม่มี FK ระหว่างกัน |
| `study_plan` | `registry.study_program` (`StudyProgram`) | เพิ่ม `study_plan.study_program_id` · หาแผนของห้องจากหลักสูตรที่ใช้งานอยู่ ระดับชั้น และ `classroom.study_program_id` ซึ่งเป็น NOT NULL |
| `time_structure`, `period` | `registry.school_schedule` (`SchoolSchedule`) | เก็บทั้งคู่ · `school_days` ต้องไม่ขัดกับ `school_schedule.study_days` |
| `teacher_subject` | — | ของเรา B ไม่มีข้อมูลนี้ · FK `employee_id` → `registry.employee` |
| `notification` | — (C มี `care.notification`) | ของเรา แยก schema กัน |

## 3. คุณลักษณะอันพึงประสงค์ใช้ของ Team C

C เป็นเจ้าของ `care.desirable_characteristic`, `care.characteristic_round`, `care.characteristic_evaluation`, `care.characteristic_eval_item`

| ที่ | ฝั่งเราหลังแก้ |
|---|---|
| `trait_item`, `student_trait_score` | เหลือแค่อ่าน คิดวิเคราะห์ และเขียน 5 ด้าน · เก็บคอลัมน์ `trait_type` ไว้รองรับสมรรถนะสำคัญ |
| `student_subject_result` | ตัด `characteristic_level` |
| หน้าบันทึกคะแนน (UC-12, UC-25) | ตัดส่วนคุณลักษณะฯ ออกจากแท็บ |
| [`v_student_development`](../../db/design/05-reports.md) | ส่วนคุณลักษณะฯ ดึงจาก C ผ่าน API |

## 4. ข้อมูลของเราที่ทีมอื่นดึงไปใช้

ทีมอื่นเรียกผ่าน Internal API ไม่ query schema `academic` ตรง ส่งเฉพาะ**ผลที่อนุมัติแล้ว** (`is_final` ใน [v_student_result](../../db/design/05-reports.md)) ยกเว้นระบุไว้ · ร่าง API อยู่ใน [academic-api-for-others.md](../api/academic-api-for-others.md)

| ผู้ใช้ | ใช้ทำอะไร | ตาราง / view ต้นทางของเรา | หมายเหตุ |
|---|---|---|---|
| B | ออก ปพ.1 | `v_student_result`, `fn_student_gpax()`, `subject` (รหัส ชื่อ หน่วยกิต กลุ่มสาระ) | B เขียนในบทที่ 5 ว่าหน้าจอ ปพ.1 ยังแสดงผลการเรียนไม่ได้เพราะรอข้อมูลจากเรา |
| B | ตัดสินสำเร็จการศึกษา | `v_credit_progress`, `curriculum_credit_requirement` | |
| B | เลื่อนชั้นปลายปี | `v_grading_progress` (`class_subject.grading_status`, `grade_submission`) | ต้องการแค่ว่าห้องหรือระดับชั้นนี้อนุมัติครบหรือยัง |
| B, C | กลุ่มสาระของครู | `teacher_learning_area` | เรียก API ของ A ถ้าต้องใช้ |
| C | ปพ.3–7 | `v_student_result`, `v_student_term_gpa`, `activity_result`, `v_attendance_summary`, `student_trait_score` | C บันทึกเวลาที่ดึงไว้ใน `care.generation_job.source_fetched_at` |
| C | ปพ.5 | `student_score`, `assessment_item`, `assessment_category` | ใช้คะแนนรายช่อง ไม่ใช่แค่ผลรวม |
| C | ค่าตั้งต้นในแบบคัดกรอง | `v_student_result` | อ้างผ่าน `care.screening_item.source_field` |

## 5. คีย์หลักและการตั้งชื่อ

### คีย์หลัก

| กรณี | ใช้ |
|---|---|
| ตารางทั่วไป | `INTEGER GENERATED BY DEFAULT AS IDENTITY` ไม่ใช้ `SERIAL` |
| ตารางที่ทีมอื่นอ้าง FK มา | `INTEGER` เสมอ |
| รหัสที่คนใช้อ้างถึง เช่น `student_code` | คอลัมน์ `VARCHAR UNIQUE` ไม่ใช่ PK เพราะอาจต้องแก้ |
| ค่าที่มีความหมายในตัวและไม่เปลี่ยน | ใช้เป็น PK ได้ เช่น `academic_year` |
| ตารางตั้งค่าเล็ก ๆ ที่ไม่มีทีมอื่นอ้าง FK มา | `VARCHAR` เป็น PK ได้ เช่น `system_setting` |
| ตารางภายในของทีม | ทีมเลือกเองได้ รวมถึง UUID แต่ไม่แนะนำ · ตารางที่โตเร็วมากใช้ `BIGINT` ได้ |
| ลิงก์ที่ส่งออกไปนอกระบบ | เพิ่ม `public_id UUID UNIQUE` เฉพาะตารางนั้น ไม่เปลี่ยน PK |

เทียบ 3 แบบที่พิจารณา

| | INTEGER | UUID | VARCHAR รหัสธุรกิจ |
|---|---|---|---|
| ขนาด | 4 ไบต์ | 16 ไบต์ | ไม่แน่นอน มักยาวกว่า |
| ความเร็ว join และ index | เร็วที่สุด | ช้ากว่า index ใหญ่กว่าราว 4 เท่า | ช้าที่สุด |
| อ่านง่ายตอน debug | ง่าย | ยาก | ง่ายที่สุด |
| ค่าเปลี่ยนได้ไหม | ไม่เปลี่ยน | ไม่เปลี่ยน | เปลี่ยนได้ ต้องไล่แก้ FK ทุกทีม |
| สร้าง id นอกฐานข้อมูล | ไม่ได้ | ได้ | ได้ถ้ามีกติกา |
| เดา id จาก URL | เดาได้ | เดาไม่ได้ | เดาได้ |

เหตุผลที่เลือก `INTEGER`
- ใช้ฐานข้อมูลเดียวและแต่ละตารางมีเจ้าของทีมเดียว id จึงไม่ชนกัน ซึ่งเป็นปัญหาที่ UUID ใช้แก้
- ตารางเช็คชื่อมีราว 2.8 ล้านแถวต่อปี `INTEGER` รับได้ถึง 2,100 ล้าน
- การกันคนเดา id ต้องตรวจสิทธิ์ใน backend ทุกครั้งอยู่แล้ว ใช้ UUID แทนไม่ได้
- seed และ debug ด้วย SQL ง่ายกว่า

เหตุผลที่ใช้ `IDENTITY` คือเป็นมาตรฐาน SQL และผูกกับคอลัมน์ ส่วน `SERIAL` สร้าง sequence แยกที่ต้องจัดการสิทธิ์เอง · ใช้ `BY DEFAULT` เพราะข้อมูลตั้งต้นต้องระบุ id เองได้ หลังใส่ข้อมูลตั้งต้นต้องเลื่อนตัวนับด้วย `setval`

### การตั้งชื่อ

| เรื่อง | ข้อตกลง | ตัวอย่าง |
|---|---|---|
| ตารางและคอลัมน์ | snake_case เอกพจน์ | `student_class_history` ไม่ใช่ `StudentClassHistory` |
| PK | `<ชื่อตาราง>_id` | `student_id` |
| FK | ชื่อเดียวกับ PK ที่อ้าง ถ้าอ้างตารางเดียวกันหลายครั้งใช้ชื่อตามหน้าที่ | `semester_id`, `created_by` |
| คำสงวน | เลี่ยงคำสงวนของ PostgreSQL | `app_user` ไม่ใช่ `user` |
| ชื่อใน API (JSON) | แปลงเป็น camelCase ได้ที่ชั้น API | `studentId` ↔ `student_id` |
| ในเอกสาร | เขียนตารางของทีมอื่นพร้อม schema | `registry.student` |

PostgreSQL แปลงชื่อที่ไม่ใส่เครื่องหมายคำพูดเป็นตัวพิมพ์เล็กเสมอ ถ้าใช้ PascalCase หรือ camelCase ต้องใส่ `"..."` ทุกครั้งที่ query
