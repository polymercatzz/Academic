"""สร้าง data dictionary รวมของทีม A จากไฟล์ขอบเขตใน db/design

ใช้: python db/tools/build_data_dict.py
ผลลัพธ์: cross-team/db/data-dict-academic.md (ห้ามแก้ไฟล์ผลลัพธ์ด้วยมือ ให้แก้ไฟล์ขอบเขตแล้วรันใหม่)

อ่านทุกหัวข้อ "#### `ชื่อตาราง` — คำอธิบาย" ในขอบเขต 0–4 และตาราง md แรกใต้หัวข้อ
ซึ่งต้องมีหัวคอลัมน์ "| ฟิลด์ | ชนิดข้อมูล | คีย์ | Null | คำอธิบาย |"
หัวข้อ "#### เพิ่มใน `ตาราง` และ `ตาราง`" คือคอลัมน์ที่ขอบเขตหลังเพิ่มให้ตารางของขอบเขตก่อน จะรวมเข้าตารางนั้น
view และ function ในขอบเขต 5 ใส่เฉพาะชื่อกับคำอธิบาย
"""
import collections
import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DESIGN = ROOT / 'db' / 'design'
OUT = ROOT / 'cross-team' / 'db' / 'data-dict-academic.md'

GROUPS = [
    ('00-core.md', 0, 'ข้อมูลหลัก'),
    ('01-curriculum.md', 1, 'หลักสูตร'),
    ('02-grading.md', 2, 'บันทึกคะแนน'),
    ('03-timetable.md', 3, 'ตารางสอน'),
    ('04-attendance.md', 4, 'เช็คชื่อ'),
]
HEADER = '| ฟิลด์ | ชนิดข้อมูล | คีย์ | Null | คำอธิบาย |'
HEADING = re.compile(r'^#### `([a-z_]+)(?:\([^`]*\))?`\s*(?:—\s*(.*))?$')

ADDITION = re.compile(r'^#### เพิ่มใน (.+)$')


def clean(text):
    """ตัดเครื่องหมายที่ใช้ภายในทีม เช่น 🆕 และป้ายฉบับ ออกจากข้อความที่ส่งทีมอื่น"""
    text = text.replace('🆕', '')
    # ลิงก์ที่ชี้ไฟล์ข้างกันใน db/design ต้องปรับตามที่อยู่ของไฟล์ผลลัพธ์
    text = re.sub(r'\]\((0[0-5][a-z-]*\.md)', r'](../../db/design/\1', text)
    text = re.sub(r'\s*ฉบับที่ \d+\s*$', '', text)
    return re.sub(r'\s{2,}', ' ', text).strip()


def split_row(line):
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    return cells + [''] * (5 - len(cells)) if len(cells) < 5 else cells[:4] + [' | '.join(cells[4:])]


def read_tables(path):
    """คืน (ตารางในไฟล์, คอลัมน์ที่เพิ่มให้ตารางอื่น)"""
    lines = path.read_text(encoding='utf-8').split('\n')
    tables = []
    additions = []
    i = 0
    while i < len(lines):
        m = HEADING.match(lines[i])
        extra = ADDITION.match(lines[i])
        if not m and not extra:
            i += 1
            continue
        name, desc = (m.group(1), clean(m.group(2) or '')) if m else (extra.group(1), '')
        j = i + 1
        while j < len(lines) and not lines[j].startswith('| ') and not lines[j].startswith('#'):
            j += 1
        if j >= len(lines) or lines[j].strip() != HEADER:
            sys.exit(f'{path.name}: ตาราง {name} ไม่มีหัวคอลัมน์ตามรูปแบบ')
        rows = []
        j += 2  # ข้ามหัวและเส้นคั่น
        while j < len(lines) and lines[j].startswith('|'):
            rows.append(split_row(lines[j]))
            j += 1
        if m:
            tables.append({'name': name, 'desc': desc, 'rows': rows})
        else:
            additions += [(target, rows) for target in re.findall(r'`([a-z_]+)`', name)]
        i = j
    return tables, additions


def merge_additions(tables, additions):
    """แทรกคอลัมน์ต่อจากคอลัมน์สุดท้ายของตาราง และต่อ constraint ไว้ท้ายสุด"""
    by_name = {t['name']: t for t in tables}
    for target, rows in additions:
        if target not in by_name:
            sys.exit(f'เพิ่มคอลัมน์ให้ตาราง {target} ไม่ได้ เพราะไม่มีตารางนี้')
        table = by_name[target]
        both = table['rows'] + rows
        table['rows'] = [r for r in both if r[0]] + [r for r in both if not r[0]]


def read_views():
    out = []
    for line in (DESIGN / '05-reports.md').read_text(encoding='utf-8').split('\n'):
        m = re.match(r'^#### `([^`]+)`\s*—\s*(.*)$', line)
        if m:
            out.append((m.group(1), clean(m.group(2))))
    return out


def main():
    groups = []
    additions = []
    for fname, no, title in GROUPS:
        tables, extra = read_tables(DESIGN / fname)
        groups.append((no, title, fname, tables))
        additions += extra
    merge_additions([t for *_, tables in groups for t in tables], additions)
    total = sum(len(t) for *_, t in groups)
    views = read_views()

    fk_by_target = collections.defaultdict(list)
    summary = []
    n = 0
    for no, title, fname, tables in groups:
        for t in tables:
            n += 1
            t['no'] = f'{no}.{tables.index(t) + 1}'
            cols = [r for r in t['rows'] if r[0]]
            fks = 0
            for r in cols:
                m = re.search(r'FK → `?registry\.([a-z_]+)', r[2])
                if m:
                    fks += 1
                    fk_by_target[m.group(1)].append(f"{t['name']}.{r[0]}")
            summary.append((n, t['no'], t['name'], f'{no} {title}', t['desc'], len(cols), fks))

    today = datetime.date.today().isoformat()
    o = []
    w = o.append
    w('# Data Dictionary ระบบงานวิชาการ · ทีม A (schema `academic`)')
    w('')
    w('> **จาก:** Team A ระบบงานวิชาการ · **ถึง:** Team B (Registry) และ Team C')
    w(f'> **สร้างเมื่อ:** {today} ด้วย `db/tools/build_data_dict.py` · **ห้ามแก้มือ** แก้ที่ `db/design/00`–`04` แล้วรันสคริปต์ใหม่')
    w('> **ต้นทาง:** `db/design/00-core.md` ถึง `04-attendance.md` · รูป ER อยู่ที่ `db/er/`')
    w('')
    w(f'**ทีม A มี {total} ตาราง ใน 5 กลุ่ม** · ' + ' · '.join(f'กลุ่ม {no} {title} {len(t)} ตาราง' for no, title, _, t in groups))
    w(f'นอกจากนี้มี view และ function {len(views)} ตัวสำหรับรายงาน ซึ่งไม่ใช่ตาราง ดูหัวข้อ 5')
    w('')
    w('## 1. ข้อตกลงที่ใช้กับทุกตาราง')
    w('')
    w('| เรื่อง | ข้อตกลง |')
    w('|---|---|')
    w('| ฐานข้อมูล | PostgreSQL ตัวเดียว ตารางทั้งหมดในเอกสารนี้อยู่ใน schema `academic` |')
    w('| PK | `INTEGER GENERATED BY DEFAULT AS IDENTITY` · ตารางภายในที่โตเร็วมากใช้ `BIGINT` ได้ ถ้าไม่มีทีมอื่นอ้าง FK มา |')
    w('| `created_at` / `updated_at` | มีในตารางที่ผู้ใช้แก้ได้ เป็น `TIMESTAMPTZ NOT NULL DEFAULT now()` ไม่ได้เขียนซ้ำในแต่ละตาราง |')
    w('| FK ไป `registry` | FK จริงข้าม schema ใช้ `ON DELETE RESTRICT` ทุกตัว ทีม A อ่านข้อมูลของ Registry ผ่าน Internal API เท่านั้น |')
    w('| อ้างครู | คอลัมน์ที่หมายถึงครูในฐานะบุคลากรอ้าง `registry.employee.employee_id` |')
    w('| อ้างผู้กระทำ | คอลัมน์ผู้บันทึก ผู้อนุมัติ ผู้แก้ไข และผู้รับการแจ้งเตือนอ้าง `registry.app_user.user_id` |')
    w('| ค่าจากรายการตายตัว | `VARCHAR(n)` คู่กับ `CHECK (... IN (...))` ไม่ใช้ ENUM |')
    w('| คอลัมน์ Null | `N` ห้ามว่าง · `Y` ว่างได้ |')
    w('| คำว่า "ขอบเขต N" ในคำอธิบาย | หมายถึงกลุ่มตาราง N ในเอกสารนี้ |')
    w('')
    w(f'## 2. สรุปตารางทั้ง {total} ตาราง')
    w('')
    w('| # | รหัส | ตาราง | กลุ่ม | คำอธิบาย | คอลัมน์ | FK ไป registry |')
    w('|---|---|---|---|---|---|---|')
    for n, code, name, grp, desc, ncol, nfk in summary:
        w(f'| {n} | {code} | [`{name}`](#{code.replace(".", "")}-{name}) | {grp} | {desc} | {ncol} | {nfk or ""} |')
    w('')
    nfk_total = sum(len(v) for v in fk_by_target.values())
    w(f'## 3. FK ที่ชี้ไป Registry · {len(fk_by_target)} ตาราง {nfk_total} คอลัมน์')
    w('')
    w('ทีม A ขอสิทธิ์ `REFERENCES` บนตารางเหล่านี้ คอลัมน์ทุกตัวเป็น `INTEGER`')
    w('')
    w('| ตารางของ Registry | จำนวน | คอลัมน์ของทีม A |')
    w('|---|---|---|')
    for target in sorted(fk_by_target, key=lambda k: (-len(fk_by_target[k]), k)):
        cols = ', '.join(f'`{c}`' for c in fk_by_target[target])
        w(f'| `registry.{target}` | {len(fk_by_target[target])} | {cols} |')
    w('')
    w('## 4. Data dictionary รายตาราง')
    for no, title, fname, tables in groups:
        w('')
        w(f'### กลุ่ม {no} {title} ({len(tables)} ตาราง)')
        for t in tables:
            w('')
            w(f'<a id="{t["no"].replace(".", "")}-{t["name"]}"></a>')
            w(f'#### {t["no"]} `{t["name"]}` — {t["desc"]}')
            w('')
            w('| Column Name | Key | Type | Null | Description |')
            w('|---|---|---|---|---|')
            for field, typ, key, null, desc in t['rows']:
                w(f'| {field} | {key} | {typ} | {null} | {clean(desc)} |')
    w('')
    w(f'## 5. view และ function สำหรับรายงาน ({len(views)} ตัว)')
    w('')
    w('ไม่ใช่ตาราง ไม่ join ตาราง `registry.*` คืนเป็น id แล้ว backend เติมข้อมูลจาก API · รายละเอียดอยู่ใน `db/design/05-reports.md`')
    w('')
    w('| ชื่อ | คำอธิบาย |')
    w('|---|---|')
    for name, desc in views:
        w(f'| `{name}` | {desc} |')
    w('')
    OUT.write_text('\n'.join(o), encoding='utf-8', newline='\n')
    print(f'wrote {OUT.relative_to(ROOT)}: {total} tables, {nfk_total} FK to registry, {len(views)} views')


if __name__ == '__main__':
    main()
