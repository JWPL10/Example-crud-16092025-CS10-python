from crud import (
    search_students,
    sort_students,
    read_student_by_id,
    create_student,
    delete_student,
    update_student,
    read_all_students
)
def menu_loop():
    while True:
        print("""\n=== Student MAnagement (Modular) ===
1. Create
2. Read All
3. Read by ID
4. Update by ID
5. Delete by ID
6. Exit
7. Search
8. Sort
""")
        choice = input("เลือกเมนู").strip()

        try:
            if choice == "1":
                name = input("ชื่อ:")
                department =  input("สาขา:")
                year  = input("ชั้นปี:")
                gpa = float(input("เกรดเฉลี่ย:"))
                print("เพิ่มแล้ว", create_student(name, department, year, gpa))

            elif choice == "2":
                for s in read_all_students():
                    print(s)

            elif choice == "3":
                sid = int(input("ID:").strip())
                s = read_student_by_id(sid)
                print(s or "ไม่พบข้อมูล")

            elif choice == "4":
                sid = int(input("ID:").strip())
                print("ใส่ค่าว่างถ้าไม่อัปเดตฟิบด์นั้น")
                name = input("ชื่อ:").strip()
                department = input("สาขา:").strip()
                year_txt = input("ชั้นปี:").strip()
                gpa_txt = input("เกรดเฉลี่ย:").strip()

                fields = {}
                if name: fields["name"] = name
                if department: fields["department"] = department
                if year_txt:
                    try: fields["year"] = int(year_txt)
                    except ValueError: print("ชั้นปี ต้องเป็นตัวเลข ข้ามฟิลด์นี้")
                if gpa_txt:
                    try: fields["gpa"] = float(gpa_txt)
                    except ValueError: print("GPA ต้องเป็นตัวเลข ข้ามฟิลด์นี้")
                updated = update_student(sid, **fields)
                print(updated or "ไม่พบข้อมูล")

            elif choice == "5":
                sid = int(input("ID:").strip())
                print("ลบสำเร็จ" if delete_student(sid) else "ไม่พบข้อมูล")

            elif choice == "6":
                print("ออกจากโปรแกรม")
                break

        except ValueError:
            print("รูปแบบข้อมูลไม่ถูกต้อง (คาดว่าแปลงเป็นตัวเลขไม่สำเร็จ)")
        except Exception as e:
            print("เกิดข้อผิดพลาดไม่คาดคิด", e)
        
if __name__ == "__main__":
    menu_loop()
