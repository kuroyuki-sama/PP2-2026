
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
            ("추가", self.add_patient),
            ("검색", self.search_patient),
            ("수정", self.update_patient)
        ]

        for text, command in left_buttons:
            self.create_button(
                self.left_frame,
                text,
                command
            )

        # 오른쪽 버튼 생성
        right_buttons = [
            ("삭제", self.delete_patient),
            ("확인", self.show_patient_list),
            ("종료", self.exit_program)
        ]

        for text, command in right_buttons:
            self.create_button(
                self.right_frame,
                text,
                command
            )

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

    # GUI 실행
    def mainloop(self):
        self.root.mainloop()
