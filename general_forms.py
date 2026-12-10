import tkinter as tk
import tkinter.messagebox as mb
from tkinter import ttk
import datetime as dt
import os
import requests
import json

PARAMS_FILENAME = 'Parameters.json'
CYCLE_UPDATE_TIME = 60_000 # Время циклического обновления параметров в мс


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
        canvas = tk.Canvas(self, bg="black")
        x0, y0 = 10, 150
        row_count, col_count = 7, 4
        table_width, table_height = 1890, 820

        row0_height = 65
        row_height = (table_height - row0_height) // (row_count - 1)
        col0_width = 500
        col_width = (table_width - col0_width) // (col_count - 1)

        # Рисуем таблицу
        canvas.create_rectangle(x0, y0, x0 + table_width, y0 + table_height, width=1, outline="white")
        # Рисуем строки таблицы
        for row_num in range(0, row_count - 1):
            canvas.create_line(x0, y0 + row0_height + row_height * row_num, x0 + table_width, y0 + row0_height + row_height * row_num, dash=(4, 2),
                               fill="white")
        # Рисуем колонки таблицы
        for col_num in range(col_count - 1):
            x = x0 + col0_width + col_width * col_num
            canvas.create_line(x, y0, x, y0 + table_height, dash=(4, 2), fill='white')

        canvas.pack(fill=tk.BOTH, expand=1)
        bg_lab_value, fg_lab_value = "Black", 'Red'
        bg_lab, fg_lab = "black", "white"
        self.label_current_speed = tk.Label(self, text='Скорость линии, м/мин', bg=bg_lab, fg=fg_lab)
        self.label_current_speed.config(font=("Times", "36"))
        self.label_current_speed.place(x=170, y=40)

        self.label_current_speed_val = tk.Label(self, text='***')
        self.label_current_speed_val.config(font=("Times", "91", "bold"), bg=bg_lab_value, fg=fg_lab_value)
        self.label_current_speed_val.place(x=700, y=6)

        # Заполняем шапку таблицы статистики
        x = [x0 + 10]
        for col_num in range(col_count ):
            x.append(x0 + col0_width + col_width * col_num + col_width // 2)
        # print(f'{x=}')
        y = [y0 + row0_height ]
        for row_num in range(row_count):
            y.append(y0 + row0_height + row_height * row_num  + row_height // 2)
        # print(f'{y=}')

        self.label_1 = tk.Label(self, text='1 Смена')
        self.label_1.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_1.place(x=x[1], y=y[0], anchor='s')

        self.label_2 = tk.Label(self, text='2 Смена')
        self.label_2.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_2.place(x=x[2], y=y[0], anchor='s')

        self.label_3 = tk.Label(self, text='Сутки')
        self.label_3.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_3.place(x=x[3], y=y[0], anchor='s')

        self.label_count_minute_line_run = tk.Label(self, text='Время работы')
        self.label_count_minute_line_run.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_count_minute_line_run.place(x=x[0], y=y[1], anchor='w')

        self.label_max_value = tk.Label(self, text='Макс. скорость, м/мин')
        self.label_max_value.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_max_value.place(x=x[0], y=y[2], anchor='w')

        self.label_average_speed = tk.Label(self, text='Средн. скорость, м/мин')
        self.label_average_speed.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_average_speed.place(x=x[0], y=y[3], anchor='w')

        self.label_made_kabel = tk.Label(self, text='Изготовленно, км')
        self.label_made_kabel.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_made_kabel.place(x=x[0], y=y[4], anchor='w')

        self.label_stop_count = tk.Label(self, text='Количество остановок')
        self.label_stop_count.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_stop_count.place(x=x[0], y=y[5], anchor='w')

        self.label_kmv = tk.Label(self, text='КМВ, %')
        self.label_kmv.config(font=("Times", "36"), bg=bg_lab, fg=fg_lab)
        self.label_kmv.place(x=x[0], y=y[6], anchor='w')

        # Заполняем значения таблицы статистики
        font_lab_value = ("Times", "75", "bold")
        x = [x0 + 10]
        for col_num in range(col_count ):
            x.append(x0 + col0_width + col_width * col_num + col_width // 2)

        y = [y0 + row0_height]
        for row_num in range(row_count):
            y.append(y0 + row0_height + row_height * row_num + row_height // 2)

        self.lab_count_minute_line_run_1 = tk.Label(self, text='***')
        self.lab_count_minute_line_run_1.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_count_minute_line_run_1.place(x=x[1], y=y[1], anchor='center')

        self.lab_count_minute_line_run_2 = tk.Label(self, text='***')
        self.lab_count_minute_line_run_2.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_count_minute_line_run_2.place(x=x[2], y=y[1], anchor='center')

        self.lab_count_minute_line_run = tk.Label(self, text='***')
        self.lab_count_minute_line_run.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_count_minute_line_run.place(x=x[3], y=y[1], anchor='center')

        self.lab_max_value_1 = tk.Label(self, text='***')
        self.lab_max_value_1.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_max_value_1.place(x=x[1], y=y[2], anchor='center')

        self.lab_max_value_2 = tk.Label(self, text='***')
        self.lab_max_value_2.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_max_value_2.place(x=x[2], y=y[2], anchor='center')

        self.lab_max_value = tk.Label(self, text='***')
        self.lab_max_value.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_max_value.place(x=x[3], y=y[2], anchor='center')

        self.lab_average_speed_1 = tk.Label(self, text='***')
        self.lab_average_speed_1.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_average_speed_1.place(x=x[1], y=y[3], anchor='center')

        self.lab_average_speed_2 = tk.Label(self, text='***')
        self.lab_average_speed_2.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_average_speed_2.place(x=x[2], y=y[3], anchor='center')

        self.lab_average_speed = tk.Label(self, text='***')
        self.lab_average_speed.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_average_speed.place(x=x[3], y=y[3], anchor='center')

        self.lab_made_kabel_1 = tk.Label(self, text='***')
        self.lab_made_kabel_1.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_made_kabel_1.place(x=x[1], y=y[4], anchor='center')

        self.lab_made_kabel_2 = tk.Label(self, text='***')
        self.lab_made_kabel_2.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_made_kabel_2.place(x=x[2], y=y[4], anchor='center')

        self.lab_made_kabel = tk.Label(self, text='***')
        self.lab_made_kabel.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_made_kabel.place(x=x[3], y=y[4], anchor='center')

        self.lab_stop_count_1 = tk.Label(self, text='***')
        self.lab_stop_count_1.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_stop_count_1.place(x=x[1], y=y[5], anchor='center')

        self.lab_stop_count_2 = tk.Label(self, text='***')
        self.lab_stop_count_2.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_stop_count_2.place(x=x[2], y=y[5], anchor='center')

        self.lab_stop_count = tk.Label(self, text='***')
        self.lab_stop_count.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_stop_count.place(x=x[3], y=y[5], anchor='center')

        self.lab_kmv_1 = tk.Label(self, text='***')
        self.lab_kmv_1.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_kmv_1.place(x=x[1], y=y[6], anchor='center')

        self.lab_kmv_2 = tk.Label(self, text='***')
        self.lab_kmv_2.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_kmv_2.place(x=x[2], y=y[6], anchor='center')

        self.lab_kmv = tk.Label(self, text='***')
        self.lab_kmv.config(font=font_lab_value, bg=bg_lab_value, fg=fg_lab_value)
        self.lab_kmv.place(x=x[3], y=y[6], anchor='center')

        self.label_status_counter_connection = tk.Label(self, text='Связь со счетчиком')
        self.label_status_counter_connection.config(font=("Times", "20", "bold"), bg=bg_lab, fg=fg_lab)
        self.label_status_counter_connection.place(x=x0+table_width, y=y0+table_height+1, anchor='ne')

        self.label_status_server_connection = tk.Label(self, text='Связь с сервером')
        self.label_status_server_connection.config(font=("Times", "20", "bold"), bg=bg_lab, fg=fg_lab)
        self.label_status_server_connection.place(x=x0, y=y0+table_height+1)

    def update_values(self, all_data:dict):
        bg_lab, fg_lab = "black", "white"
        # print()
        # print(f'{data0=}')
        data = all_data.get('data', dict())
        if data:
            # print(f'{data=}')
            window.title( f'{data.get('pseudonym', '----')}')

            speed_line = data.get('speed_line', 0) / 1000
            self.label_current_speed_val['text'] = f'{speed_line:0.1f}'

            self.lab_count_minute_line_run_1['text'] = f'{data.get('count_minute_line_run_1', '***')}'
            self.lab_count_minute_line_run_2['text'] = f'{data.get('count_minute_line_run_2', '***')}'
            self.lab_count_minute_line_run['text'] = f'{data.get('count_minute_line_run', '***')}'

            self.lab_max_value_1['text'] = f'{data.get('max_value_1', '***').strip()}'
            self.lab_max_value_2['text'] = f'{data.get('max_value_2', '***').strip()}'
            self.lab_max_value['text'] = f'{data.get('max_value', '***').strip()}'

            self.lab_average_speed_1['text'] = f'{data.get('average_speed_1', '***').strip()}'
            self.lab_average_speed_2['text'] = f'{data.get('average_speed_2', '***').strip()}'
            self.lab_average_speed['text'] = f'{data.get('average_speed', '***').strip()}'

            self.lab_made_kabel_1['text'] = f'{data.get('made_kabel_1', '***').strip()}'
            self.lab_made_kabel_2['text'] = f'{data.get('made_kabel_2', '***').strip()}'
            self.lab_made_kabel['text'] = f'{data.get('made_kabel', '***').strip()}'

            self.lab_stop_count_1['text'] = f'{data.get('stop_count_1', '***')}'
            self.lab_stop_count_2['text'] = f'{data.get('stop_count_2', '***')}'
            self.lab_stop_count['text'] = f'{data.get('stop_count', '***')}'

            self.lab_kmv_1['text'] = f'{data.get('kmv_1', '***').strip()}'
            self.lab_kmv_2['text'] = f'{data.get('kmv_2', '***').strip()}'
            self.lab_kmv['text'] = f'{data.get('kmv', '***').strip()}'

            self.label_status_counter_connection['text'] = \
                'Счетчик в сети' if data.get('connection_counter', False) else 'Нет связи со счетчиком'
            bg_status_color = bg_lab if data.get('connection_counter', False) else 'Red'
            self.label_status_counter_connection.config(bg=bg_status_color)

            self.label_status_server_connection['text'] = f'Ответ сервера - {all_data.get('execution_time', '***')}'
            self.label_status_server_connection.config(bg=bg_lab)
        else:
            self.label_status_server_connection['text'] = 'Нет связи с сервером'
            self.label_status_server_connection.config(bg="Red")


# Создается новое окно с заголовком.
window = tk.Tk()
window.overrideredirect(False)
window.geometry("{0}x{1}+0+0".format(window.winfo_screenwidth(), window.winfo_screenheight()))
# window.attributes('-zoomed', True)      # Развернуть (Maximize)
# window.attributes('-fullscreen', True)
# window.attributes('-topmost', True)

window.title('')

# main_menu = MainMenu(window)

frm_technolgical_scheme = FrameTechnologicalScheme(window)
frm_technolgical_scheme.pack(side=tk.BOTTOM, anchor=tk.SW, fill=tk.BOTH)

# =================================================================================================

def update():
    data = get_today_statistic(SERVER_IP, LINE_NUMBER)
    frm_technolgical_scheme.update_values(data)

    window.after(CYCLE_UPDATE_TIME, update)


def load_params():
    if os.path.isfile(PARAMS_FILENAME):
        with open(PARAMS_FILENAME, 'r') as json_file:
            data = json.load(json_file)
            print(f'{data=}')
            return data
    else:
        return dict()

def save_params():
    with open(PARAMS_FILENAME, 'w', encoding="utf-8") as outfile:
        json.dump(params, outfile)


def on_closing():
    save_params()
    window.destroy()


def get_today_statistic(server_ip:str, line_number=1):
    try:
        # Делаем GET-запрос к внешнему API
        response = requests.get(f'http://{server_ip}/get_today_statistic/{line_number}/')
        # Проверяем статус-код и если всё хорошо — парсим JSON
        if response.status_code == 200:
            data = response.json()
            print(f'{data=}')
            return data
        else:
            return False
    except:
        return False

# update()
# print(dt.datetime.now())
window.after(300, update)
if 'normal' == window.state():
    params = load_params()
    LINE_NUMBER = params.get('LINE_NUMBER', 1)
    SERVER_IP = params.get('SERVER_IP', '127.0.0.1')
window.protocol("WM_DELETE_WINDOW", on_closing)
# Запуск приложения.
window.mainloop()
