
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
            font=("Arial", 20, "bold"),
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
            font=("Arial", 12, "bold"),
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
    def add_patient(self):
        print("환자 추가 버튼 클릭")

    def search_patient(self):
        print("환자 검색 버튼 클릭")

    def update_patient(self):
        print("환자 수정 버튼 클릭")

    def delete_patient(self):
        print("환자 삭제 버튼 클릭")

    def show_patient_list(self):
        print("목록 확인 버튼 클릭")

    def exit_program(self):
        self.root.destroy()

    # 버튼을 눌렀을 때 나오는 화면들
    def clear_display(self): #content_frame distroy 시키기?
        for widget in self.display_frame.winfo_children():
            widget.destroy()

    def show_welcome(self): #content_frame 에 Label로 띄우기
        self.clear_display()

        welcome_Label = tk.Label(self.display_frame, text="WELCOME!", font=("Arial", 28, "bold"), fg="#263445", bg="#E8EDF2")
        welcome_Label.pack(pady=(100, 20))

        guide_label = tk.Label(self.display_frame, text="원하는 기능을 좌우 버튼에서 선택해주세요.", 
            font=("Arial", 13),
            fg="#526273",
            bg="#E8EDF2"
        )

    def show_add_screen(self): #logic 파일의 add_patient와 엮기, Entry 5개 작성란 
        self.clear_display()
        self.add_name = tk.Label(self.display_frame, text="이름 : ", bg="#ffffff")
        self.add_name.place(x=122, y=52, width=90, height=26)

        self.add_age = tk.Label(self.display_frame, text="나이 : ", bg="#ffffff")
        self.add_age.place(x=122, y=90, width=90, height=26)

        self.add_gender = tk.Label(self.display_frame, text="성별 : ", bg="#ffffff")
        self.add_gender.place(x=122, y=129, width=90, height=26)

        self.add_height = tk.Label(self.display_frame, text="키 : ", bg="#ffffff")
        self.add_height.place(x=122, y=212, width=90, height=26)

    def show_update_screen(self): # search 화면처럼 ID와 name 중 하나 택하는 창 -> 해당 환자의 키 or 몸무게 수정하는 창
        self.clear_display()

    def id_or_name(self): # ID or Name 을 택하는 창
        self.clear_display()

    def show_search_screen(self): # id_or_name 에서 받은 결과값을 기반으로 환자 검색
        self.clear_display()

    def show_delete_screen(self): # 얘도 id_or_name 에서 결과값 받아서 기반으로 삭제해도 될듯
        self.clear_display()

    def show_list_screen(self): # 화면에 print해놓기
        self.clear_display()

    # GUI 실행
    def mainloop(self):
        self.root.mainloop()
