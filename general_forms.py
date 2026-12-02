import tkinter as tk
import tkinter.messagebox as mb
from tkinter import ttk
import datetime as dt
import os
import json

LINE_NAME = 'Line name'
PARAMS_FILENAME = 'Parameters'


class MainMenu(tk.Frame):
    def __init__(self, parent=None):
        tk.Frame.__init__(self, parent)

        menubar = tk.Menu(self.master)
        self.master.config(menu=menubar)
        file_menu = tk.Menu(menubar, tearoff=0)

        file_menu.add_command(label="Настройки", command=self.open_window_tuning)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.exit_program)
        menubar.add_cascade(label="Файл", menu=file_menu)

    @staticmethod
    def open_window_tuning():
        pass

    @staticmethod
    def exit_program():
        exit()


class FrameTechnologicalScheme(tk.LabelFrame):
    def __init__(self, parent=None):
        tk.LabelFrame.__init__(self, parent)
        self.pack(expand=1)
        canvas = tk.Canvas(self, bg="gray")
        x0, y0 = 30, 150
        row_count, col_count = 6, 4
        table_width, table_height = 1800, 760

        row_height = table_height // row_count
        col0_width = 500
        col_width = (table_width - col0_width) // (col_count - 1)

        # Рисуем таблицу
        canvas.create_rectangle(x0, y0, x0 + table_width, y0 + table_height, width=1, outline="white")
        # Рисуем строки таблицы
        for row_num in range(1, row_count):
            canvas.create_line(x0, y0 + row_height * row_num, x0 + table_width, y0 + row_height * row_num, dash=(4, 2),
                               fill="white")
        # Рисуем колонки таблицы
        for col_num in range(col_count - 1):
            x = x0 + col0_width + col_width * col_num
            canvas.create_line(x, y0, x, y0 + table_height, dash=(4, 2), fill='white')

        canvas.pack(fill=tk.BOTH, expand=1)
        self.label_current_speed = tk.Label(self, text='Скорость линии', bg="gray", fg="black")
        self.label_current_speed.config(font=("Times", "64"))
        self.label_current_speed.place(x=20, y=30)

        self.label_current_speed_val = tk.Label(self, text='1234, м')
        self.label_current_speed_val.config(font=("Times", "100", "bold"), bg="Black", fg='Red')
        self.label_current_speed_val.place(x=700, y=3)


        self.label_status_test_2 = tk.Label(self, text='Статус 2')
        self.label_status_test_2.config(font=("Times", "40", "bold"), bg="White")
        self.label_status_test_2.place(x=x0, y=y0+table_height+5)

    def update_values(self):
        pass
        self.label_current_speed_val['text'] = str('%.1f' % 999) + ' V'

        self.label_status_test_2['text'] = 'Нет связи'
        self.label_status_test_2.config(bg="Red")


# Создается новое окно с заголовком.
window = tk.Tk()
# window.attributes('-fullscreen', True)
# window.attributes('-topmost', True)

window.title(LINE_NAME)

main_menu = MainMenu(window)

frm_technolgical_scheme = FrameTechnologicalScheme(window)
frm_technolgical_scheme.pack(side=tk.BOTTOM, anchor=tk.SW, fill=tk.BOTH)

# =================================================================================================

skipp_update = 0


def set_skipp_update():
    global skipp_update
    skipp_update = 5


def update():

    global skipp_update
    if skipp_update > 0:
        skipp_update -= 1
    else:
        # Обновляем значение полей ввода вывода
        frm_technolgical_scheme.update_values()
        pass

    window.after(5000, update)


def load_params():
    if os.path.isfile(PARAMS_FILENAME):
        with open(PARAMS_FILENAME, 'r') as json_file:
            data = json.load(json_file)
            print(data)

def save_params():
    data = {'LINE_NUMBER' : 23

    }
    with open(PARAMS_FILENAME, 'w', encoding="utf-8") as outfile:
        json.dump(data, outfile)


def on_closing():
    save_params()
    window.destroy()


def write_parametr(key, value):
    pass


# update()
window.after(3000, update)
if 'normal' == window.state():
    load_params()
window.protocol("WM_DELETE_WINDOW", on_closing)
# Запуск приложения.
window.mainloop()
