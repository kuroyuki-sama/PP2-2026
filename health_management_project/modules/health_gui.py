import re
import tkinter as tk

class PatientGUI:
    def __init__(self, logic):
        self.logic = logic

        # 메인 윈도우 설정
        self.root = tk.Tk()
        self.root.title("BMI 계산기")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#263445")

        # 전체 레이아웃
        self.main_frame = tk.Frame(
            self.root,
            bg="#263445"
        )
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )

        # 제목
        self.title_label = tk.Label(
            self.main_frame,
            text="BMI MANAGEMENT SYSTEM",
            font=("NanumGothic", 20, "bold"),
            fg="white",
            bg="#263445"
        )
        self.title_label.pack(pady=(0, 20))

        # 버튼 및 디스플레이 영역
        self.content_frame = tk.Frame(
            self.main_frame,
            bg="#263445"
        )
        self.content_frame.pack(
            fill="both",
            expand=True
        )

        # 왼쪽 버튼 영역
        self.left_frame = tk.Frame(
            self.content_frame,
            bg="#263445",
            width=130
        )
        self.left_frame.pack(
            side="left",
            fill="y",
            padx=(0, 20)
        )
        self.left_frame.pack_propagate(False)

        # 가운데 디스플레이 영역
        self.display_frame = tk.Frame(
            self.content_frame,
            bg="#E8EDF2",
            relief="solid",
            bd=2
        )
        self.display_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        # 오른쪽 버튼 영역
        self.right_frame = tk.Frame(
            self.content_frame,
            bg="#263445",
            width=130
        )
        self.right_frame.pack(
            side="right",
            fill="y",
            padx=(20, 0)
        )
        self.right_frame.pack_propagate(False)

        # 왼쪽 버튼 생성
        left_buttons = [
            ("추가", self.show_add_screen),
            ("검색", self.show_search_screen),
            ("수정", self.show_update_screen)
        ]

        for text, command in left_buttons:
            self.create_button(
                self.left_frame,
                text,
                command
            )

        # 오른쪽 버튼 생성
        right_buttons = [
            ("삭제", self.show_delete_screen),
            ("목록", self.show_list_screen),
            ("종료", self.exit_program)
        ]

        for text, command in right_buttons:
            self.create_button(
                self.right_frame,
                text,
                command
            )

        self.show_welcome()

    # 공통 버튼 생성 메서드
    def create_button(self, parent, text, command):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("NanumGothic", 12, "bold"),
            bg="#416B91",
            fg="white",
            activebackground="#315575",
            activeforeground="white",
            relief="flat",
            cursor="hand2"
        )

        button.pack(
            fill="x",
            expand=True,
            pady=10
        )

    # 버튼 이벤트 메서드

    def exit_program(self):
        self.root.destroy()

    # 버튼을 눌렀을 때 나오는 화면들
    def clear_display(self): #content_frame distroy 시키기?
        for widget in self.display_frame.winfo_children():
            widget.destroy()

    def show_welcome(self): #content_frame 에 Label로 띄우기
        self.clear_display()

        welcome_Label = tk.Label(self.display_frame, text="WELCOME!", font=("NanumGothic", 28, "bold"), fg="#263445", bg="#E8EDF2")
        welcome_Label.pack(pady=(100, 20))

        guide_label = tk.Label(self.display_frame, text="원하는 기능을 좌우 버튼에서 선택해주세요.", 
            font=("NanumGothic", 13),
            fg="#526273",
            bg="#E8EDF2"
        )
        guide_label.pack(pady=(150, 20))

    def show_add_screen(self): #logic 파일의 add_patient와 엮기, Entry 5개 작성란 
        self.clear_display()
        self.add_name = tk.Label(self.display_frame, text="이름 : ", bg="#ffffff")
        self.add_name.place(x=122, y=52, width=90, height=26)

        self.add_birthyear = tk.Label(self.display_frame, text="나이 : ", bg="#ffffff")
        self.add_birthyear.place(x=122, y=90, width=90, height=26)

        self.add_gender = tk.Label(self.display_frame, text="성별 : ", bg="#ffffff")
        self.add_gender.place(x=122, y=129, width=90, height=26)

        self.add_height = tk.Label(self.display_frame, text="키 : ", bg="#ffffff")
        self.add_height.place(x=122, y=174, width=90, height=26)

        self.add_weight = tk.Label(self.display_frame, text="몸무게 : ", bg="#ffffff")
        self.add_weight.place(x=122, y=212, width=90, height=26)

        self.name_entry = tk.Entry(self.display_frame)
        self.name_entry.place(x=260, y=50, width=170, height=30)

        self.age_entry = tk.Entry(self.display_frame)
        self.age_entry.place(x=260, y=88, width=170, height=30)

        self.gender_entry = tk.Entry(self.display_frame)
        self.gender_entry.place(x=260, y=127, width=170, height=30)

        self.height_entry = tk.Entry(self.display_frame)
        self.height_entry.place(x=260, y=176, width=170, height=30)

        self.weight_entry = tk.Entry(self.display_frame)
        self.weight_entry.place(x=260, y=210, width=170, height=30)

        self.confirm_btn = tk.Button(self.display_frame, text="기입", command=self.add_on_button)
        self.confirm_btn.place(x=212, y=290, width=96, height=32)

        self.confirm_text = tk.Label(
            self.display_frame,
            text="",
            bg="#E8EDF2"
        )
        self.confirm_text.place(x=150, y=340)

    def add_on_button(self):
        name = self.name_entry.get().strip()
        birth_year = self.age_entry.get().strip()
        gender = self.gender_entry.get().strip()
        height = self.height_entry.get().strip()
        weight = self.weight_entry.get().strip()

        # 빈칸 확인
        if not all([name, birth_year, gender, height, weight]):
            self.confirm_text.config(text="모든 항목을 입력해주세요.")
            return

        # 숫자 변환 및 입력값 검증
        try:
            birth_year = int(birth_year)
            height = int(height)
            weight = int(weight)
        except ValueError:
            self.confirm_text.config(text="숫자 항목을 올바르게 입력해주세요.")
            return

        # Logic 파일의 함수 호출
        result = self.logic.add_patient(
            name, birth_year, gender, height, weight
        )

        if result:
            self.confirm_text.config(text="환자 등록이 완료되었습니다.")
        else:
            self.confirm_text.config(text="이미 등록된 환자입니다.")

    def show_update_screen(self):
        self.clear_display()

        title = tk.Label(
            self.display_frame,
            text="환자 정보 수정",
            font=("NanumGothic", 20, "bold"),
            bg="#E8EDF2",
            fg="#263445"
        )
        title.pack(pady=(35, 20))

        guide = tk.Label(
            self.display_frame,
            text="수정할 환자의 ID 또는 이름을 입력해주세요.",
            font=("NanumGothic", 11),
            bg="#E8EDF2"
        )
        guide.pack(pady=5)

        self.update_search_entry = tk.Entry(
            self.display_frame,
            font=("NanumGothic", 12),
            width=25
        )
        self.update_search_entry.pack(pady=10)

        search_button = tk.Button(
            self.display_frame,
            text="환자 찾기",
            command=self.handle_find_update_patient,
            font=("NanumGothic", 11, "bold"),
            bg="#416B91",
            fg="white",
            cursor="hand2"
        )
        search_button.pack(pady=10)

        self.update_result = tk.Label(
            self.display_frame,
            text="",
            font=("NanumGothic", 11),
            bg="#E8EDF2",
            fg="#263445",
            justify="left"
        )
        self.update_result.pack(pady=10)

    def handle_find_update_patient(self): #수정 메인기능 띄우기
        value = self.update_search_entry.get()

        search_value, search_type = self.id_or_name(value)

        if search_value is None:
            self.update_result.config(
                text="검색할 ID 또는 이름을 입력해주세요."
            )
            return

        if search_type == "ID":
            result = self.logic.search_patient(ID=search_value)

        else:
            # 동명이인 확인
            matches = [
                patient for patient in self.logic.patient_list
                if patient.name == search_value
            ]

            if len(matches) > 1:
                self.update_result.config(
                    text="동명이인이 존재합니다.\n정확한 환자 ID로 검색해주세요."
                )
                return

            result = self.logic.search_patient(name=search_value)

        if result is None:
            self.update_result.config(text="검색 결과가 없습니다.")
            return

        self.selected_patient_id = result["id"]

        self.update_result.config(
            text=(
                f"환자 ID : {result['id']}\n"
                f"이름 : {result['name']}\n"
                f"현재 키 : {result['height']} cm\n"
                f"현재 몸무게 : {result['weight']} kg"
            )
        )

        self.show_update_form(result)

    def show_update_form(self, result): #수정 화면 띄우기
        # 이전 수정 입력창이 있다면 제거
        if hasattr(self, "update_form"):
            self.update_form.destroy()

        self.update_form = tk.Frame(
            self.display_frame,
            bg="#E8EDF2"
        )
        self.update_form.pack(pady=10)

        tk.Label(
            self.update_form,
            text="새로운 키 (cm)",
            font=("Malgun Gothic", 10),
            bg="#E8EDF2"
        ).grid(row=0, column=0, padx=10, pady=5)

        self.new_height_entry = tk.Entry(
            self.update_form,
            font=("Malgun Gothic", 11),
            width=15
        )
        self.new_height_entry.grid(row=0, column=1, pady=5)

        tk.Label(
            self.update_form,
            text="새로운 몸무게 (kg)",
            font=("Malgun Gothic", 10),
            bg="#E8EDF2"
        ).grid(row=1, column=0, padx=10, pady=5)

        self.new_weight_entry = tk.Entry(
            self.update_form,
            font=("Malgun Gothic", 11),
            width=15
        )
        self.new_weight_entry.grid(row=1, column=1, pady=5)

        update_button = tk.Button(
            self.update_form,
            text="수정 완료",
            command=self.handle_update_patient,
            font=("Malgun Gothic", 11, "bold"),
            bg="#416B91",
            fg="white",
            cursor="hand2"
        )
        update_button.grid(
            row=2, column=0, columnspan=2, pady=15
        )
    def id_or_name(self, value):
        value = value.strip()

        if not value:
            return None, None

        if re.fullmatch(r"P2026-\d{4}", value):
            return value, "ID"

        return value, "name"

    def handle_update_patient(self): #수정 성공했을 때 결과창
        new_height = self.new_height_entry.get().strip()
        new_weight = self.new_weight_entry.get().strip()

        # 두 항목 모두 비어 있는 경우
        if not new_height and not new_weight:
            self.update_result.config(
                text="변경할 키 또는 몸무게를 입력해주세요."
            )
            return

        # 입력값 검증
        try:
            if new_height:
                new_height = int(new_height)
                if new_height <= 0:
                    raise ValueError

            else:
                new_height = None

            if new_weight:
                new_weight = int(new_weight)
                if new_weight <= 0:
                    raise ValueError

            else:
                new_weight = None

        except ValueError:
            self.update_result.config(
                text="키와 몸무게는 0보다 큰 정수로 입력해주세요."
            )
            return

        # Logic 파일의 수정 함수 호출
        result = self.logic.update_patient(
            self.selected_patient_id,
            new_height=new_height,
            new_weight=new_weight
        )

        if result:
            updated_patient = self.logic.search_patient(
                ID=self.selected_patient_id
            )

            self.update_result.config(
                text=(
                    "환자 정보 수정이 완료되었습니다!\n\n"
                    f"환자 ID : {updated_patient['id']}\n"
                    f"이름 : {updated_patient['name']}\n"
                    f"키 : {updated_patient['height']} cm\n"
                    f"몸무게 : {updated_patient['weight']} kg\n"
                    f"BMI : {updated_patient['BMI']}\n"
                    f"판정 : {updated_patient['status']}"
                )
            )

            self.update_form.destroy()

        else:
            self.update_result.config(
                text="환자 정보 수정에 실패했습니다."
            )

    def show_search_screen(self):
        self.clear_display()

        title = tk.Label(
            self.display_frame,
            text="환자 검색",
            font=("NanumGothic", 20, "bold"),
            bg="#E8EDF2",
            fg="#263445"
        )
        title.pack(pady=(50, 25))

        guide = tk.Label(
            self.display_frame,
            text="환자 ID 또는 이름을 입력해주세요.",
            font=("NanumGothic", 12),
            bg="#E8EDF2"
        )
        guide.pack(pady=5)

        self.search_entry = tk.Entry(
            self.display_frame,
            font=("NanumGothic", 12),
            width=25
        )
        self.search_entry.pack(pady=10)

        search_button = tk.Button(
            self.display_frame,
            text="검색",
            command=self.handle_search_patient,
            font=("NanumGothic", 11, "bold"),
            bg="#416B91",
            fg="white",
            activebackground="#315575",
            activeforeground="white",
            cursor="hand2"
        )
        search_button.pack(pady=10)

        self.search_result = tk.Label(
            self.display_frame,
            text="",
            font=("NanumGothic", 11),
            bg="#E8EDF2",
            fg="#263445",
            justify="left"
        )
        self.search_result.pack(pady=20)

    def handle_search_patient(self):
        value = self.search_entry.get()

        search_value, search_type = self.id_or_name(value)

        if search_value is None:
            self.search_result.config(
                text="검색할 ID 또는 이름을 입력해주세요."
            )
            return

        if search_type == "ID":
            result = self.logic.search_patient(ID=search_value)
        else:
            # 동명이인 확인
            matches = [
                patient for patient in self.logic.patient_list
                if patient.name == search_value
            ]

            if len(matches) > 1:
                self.search_result.config(
                    text="동명이인이 존재합니다.\n정확한 환자 ID로 검색해주세요."
                )
                return

            result = self.logic.search_patient(name=search_value)

        if result is None:
            self.search_result.config(
                text="검색 결과가 없습니다."
            )
            return

        result_text = (
            f"환자 ID : {result['id']}\n"
            f"이름 : {result['name']}\n"
            f"출생 연도 : {result['birth_year']}\n"
            f"성별 : {result['gender']}\n"
            f"키 : {result['height']} cm\n"
            f"몸무게 : {result['weight']} kg\n"
            f"BMI : {result['BMI']}\n"
            f"판정 : {result['status']}"
        )

        self.search_result.config(text=result_text)

        
    def show_delete_screen(self):
        self.clear_display()

        title = tk.Label(
            self.display_frame,
            text="환자 정보 삭제",
            font=("Malgun Gothic", 20, "bold"),
            bg="#E8EDF2",
            fg="#263445"
        )
        title.pack(pady=(45, 20))

        guide = tk.Label(
            self.display_frame,
            text="삭제할 환자의 ID 또는 이름을 입력해주세요.",
            font=("Malgun Gothic", 11),
            bg="#E8EDF2"
        )
        guide.pack(pady=5)

        self.delete_entry = tk.Entry(
            self.display_frame,
            font=("Malgun Gothic", 12),
            width=25
        )
        self.delete_entry.pack(pady=10)

        search_button = tk.Button(
            self.display_frame,
            text="환자 찾기",
            command=self.handle_find_delete_patient,
            font=("Malgun Gothic", 11, "bold"),
            bg="#416B91",
            fg="white",
            cursor="hand2"
        )
        search_button.pack(pady=10)

        # 환자 정보와 삭제 버튼을 배치할 영역
        self.delete_detail_frame = tk.Frame(
            self.display_frame,
            bg="#E8EDF2"
        )
        self.delete_detail_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        # 환자 정보 출력 영역
        self.delete_result = tk.Label(
            self.delete_detail_frame,
            text="",
            font=("Malgun Gothic", 11),
            bg="#E8EDF2",
            fg="#263445",
            justify="left",
            anchor="nw"
        )
        self.delete_result.pack(
            side="left",
            padx=20,
            pady=10,
            anchor="n"
        )


    def handle_find_delete_patient(self): #삭제 메인기능
        value = self.delete_entry.get()

        search_value, search_type = self.id_or_name(value)

        if search_value is None:
            self.delete_result.config(
                text="검색할 ID 또는 이름을 입력해주세요."
            )
            return

        if search_type == "ID":
            result = self.logic.search_patient(ID=search_value)

        else:
            # 동명이인 확인
            matches = [
                patient for patient in self.logic.patient_list
                if patient.name == search_value
            ]

            if len(matches) > 1:
                self.delete_result.config(
                    text="동명이인이 존재합니다.\n정확한 환자 ID로 검색해주세요."
                )
                return

            result = self.logic.search_patient(name=search_value)

        if result is None:
            self.delete_result.config(
                text="검색 결과가 없습니다."
            )
            return

        self.selected_patient_id = result["id"]

        self.delete_result.config(
            text=(
                f"삭제 대상 환자 정보\n\n"
                f"환자 ID : {result['id']}\n"
                f"이름 : {result['name']}\n"
                f"출생 연도 : {result['birth_year']}\n"
                f"성별 : {result['gender']}\n"
                f"키 : {result['height']} cm\n"
                f"몸무게 : {result['weight']} kg\n"
                f"BMI : {result['BMI']}\n"
                f"판정 : {result['status']}"
            )
        )

        self.show_delete_confirm()

        
    def show_delete_confirm(self):
        if hasattr(self, "delete_form") and self.delete_form.winfo_exists():
            self.delete_form.destroy()

        self.delete_form = tk.Frame(
            self.delete_detail_frame,
            bg="#E8EDF2"
        )

        # 오른쪽에 배치
        self.delete_form.pack(
            side="right",
            padx=30,
            pady=50,
            anchor="n"
        )

        guide = tk.Label(
            self.delete_form,
            text="정말 이 환자 정보를\n삭제하시겠습니까?",
            font=("Malgun Gothic", 11, "bold"),
            fg="red",
            bg="#E8EDF2",
            justify="center"
        )
        guide.pack(pady=10)

        confirm_button = tk.Button(
            self.delete_form,
            text="삭제 확인",
            command=self.handle_delete_patient,
            font=("Malgun Gothic", 11, "bold"),
            bg="#B84242",
            fg="white",
            cursor="hand2",
            height=40
        )
        confirm_button.pack(pady=5, ipadx=10, ipady=8)


    def handle_delete_patient(self):
        result = self.logic.delete_patient(
            self.selected_patient_id
        )

        if result:
            self.delete_result.config(
                text="환자 정보가 성공적으로 삭제되었습니다."
            )

            self.delete_form.destroy()

        else:
            self.delete_result.config(
                text="환자 정보 삭제에 실패했습니다."
            )

    def show_list_screen(self): # 화면에 print해놓기
        self.clear_display()

    # GUI 실행
    def mainloop(self):
        self.root.mainloop()
