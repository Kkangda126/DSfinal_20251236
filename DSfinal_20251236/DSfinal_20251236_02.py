import tkinter as tk

class Person:
    def __init__(self, name: str):
        self.name = name

class HobbyPerson(Person):
    def __init__(self, name: str):
        super().__init__(name)
        self.hobbies = []

    def add_hobby(self, hobby: str):
        if hobby not in self.classes:
            self.hobbies.append(hobby)

    def clear_hobbies(self):
        self.hobbies.clear()

root = tk.Tk()
root.title("문제 2")
root.geometry("380x260")

stu = Person("홍길동")
title = tk.Label(root, text=f"학생: {stu.name}", font=("맑은 고딕", 11, "bold"))
title.pack(pady=6)

frame = tk.Frame(root)
frame.pack(pady=8, anchor="center")


var_game  = tk.IntVar(value=0)
var_book  = tk.IntVar(value=0)
var_ex  = tk.IntVar(value=0)


cb1 = tk.Radiobutton(frame, text="게임", value = 1, variable=var_game)
cb2 = tk.Radiobutton(frame, text="독서", value = 1, variable=var_book)
cb3 = tk.Radiobutton(frame, text="운동", value = 1, variable=var_ex)

cb1.grid(row=0, column=0, padx=8, pady=4)
cb2.grid(row=0, column=1, padx=8, pady=4)
cb3.grid(row=0, column=2, padx=8, pady=4)


result = tk.StringVar(value="취미를 선택하고 [등록하기]를 누르세요.")
lb = tk.Label(root, textvariable=result, wraplength=340, justify="left")
lb.pack(pady=8)


def register_courses():
    stu.clear_hobbies()
    if var_game.get(): stu.enrollHobbies("게임")
    if var_book.get(): stu.enrollHobbies("독서")
    if var_ex.get(): stu.enrollHobbies("운동")

    if stu.hobbies:
        result.set(f"현재 선택된 취미: {', '.join(stu.hobbies)}")
    else:
        result.set("선택된 취미가 없습니다.")

def reset_all():
    var_game.set(0); var_book.set(0); var_ex.set(0)
    stu.clear_hobbies()
    result.set("모든 선택을 해제했습니다.")


botton_frame = tk.Frame(root)
botton_frame.pack(pady=6)

tk.Button(botton_frame, text="등록하기", command=register_courses).pack(side="left", padx=8)
tk.Button(botton_frame, text="초기화",   command=reset_all).pack(side="left", padx=8)


root.mainloop()