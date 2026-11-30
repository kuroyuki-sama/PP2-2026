# # Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
# # 이거 보고 GUI 파일 만들기
# import tkinter as tk
# from tkinter import ttk


# class Application:
#     def __init__(self, root):
#         self.root = root
#         root.title("Main")
#         root.geometry("520x380")

#         self.name = tk.Label(root, text="이름 : ", bg="#ffffff")
#         self.name.place(x=122, y=52, width=90, height=26)

#         self.age = tk.Label(root, text="나이 : ", bg="#ffffff")
#         self.age.place(x=122, y=90, width=90, height=26)

#         self.gender = tk.Label(root, text="성별 : ", bg="#ffffff")
#         self.gender.place(x=122, y=129, width=90, height=26)

#         self.w_height = tk.Label(root, text="키 : ", bg="#ffffff")
#         self.w_height.place(x=122, y=176, width=90, height=26)

#         self.label7 = tk.Label(root, text="몸무게 : ", bg="#ffffff")
#         self.label7.place(x=122, y=212, width=90, height=26)

#         self.entry1 = tk.Entry(root)
#         self.entry1.place(x=260, y=50, width=170, height=30)

#         self.entry2 = tk.Entry(root)
#         self.entry2.place(x=260, y=88, width=170, height=30)

#         self.entry3 = tk.Entry(root)
#         self.entry3.place(x=260, y=127, width=170, height=30)

#         self.entry4 = tk.Entry(root)
#         self.entry4.place(x=260, y=176, width=170, height=30)

#         self.entry5 = tk.Entry(root)
#         self.entry5.place(x=260, y=210, width=170, height=30)

#         self.button1 = tk.Button(root, text="기입", command=self.on_button1)
#         self.button1.place(x=212, y=290, width=96, height=32)

#     def on_button1(self):
#         pass


# if __name__ == "__main__":
#     root = tk.Tk()
#     app = Application(root)
#     root.mainloop()


