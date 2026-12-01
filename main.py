import sqlite3  # <--- ДОБАВЛЕНО для чтения текста из БД
import kivy
from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.list import ILeftBodyTouch, OneLineAvatarIconListItem
from kivymd.uix.selectioncontrol import MDCheckbox
from kivy.core.window import Window
from kivy.clock import Clock

# Импорты для диалогового окна
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from kivymd.uix.textfield import MDTextField

from func import (add_notes, listNotesFunc, get_date, del_note,
                  changeType_note, dateToday, update_note)

Window.size = (400, 750)

cnt = 0
cnt1 = 0


class LeftCheckbox(ILeftBodyTouch, MDCheckbox):
    pass


class ListItemWithCheckbox(OneLineAvatarIconListItem):
    def __init__(self, noteId, done, **kwargs):
        self.noteId = noteId
        self.done = done
        super().__init__(**kwargs)

    def show_edit_dialog(self):
        # Берём чистый текст напрямую из базы данных по noteId
        with sqlite3.connect('usNotes.db') as db:
            sql = db.cursor()
            sql.execute("SELECT note FROM notes WHERE id_note=?", (self.noteId,))
            row = sql.fetchone()
            clean_text = row[0] if row else ''

        self.dialog = MDDialog(
            title="Претвори́ти по́мету",
            type="custom",
            content_cls=MDTextField(
                text=clean_text,
                hint_text="Но́вая запи́сь по́меты",
                mode="fill",
            ),
            buttons=[
                MDFlatButton(
                    text="Отложи́ти",
                    theme_text_color="Custom",
                    text_color=(0.5, 0.5, 0.5, 1),
                    on_release=lambda x: self.dialog.dismiss()
                ),
                MDFlatButton(
                    text="Сохрани́ти",
                    theme_text_color="Custom",
                    text_color=MDApp.get_running_app().theme_cls.primary_color,
                    on_release=self.save_edited_note
                ),
            ],
        )
        self.dialog.open()

    def save_edited_note(self, instance):
        new_text = self.dialog.content_cls.text.strip()
        if update_note(self.noteId, new_text):
            self.dialog.dismiss()
            create()
            create1()

    def delNote(self, noteId):
        global cnt
        if del_note(noteId):
            self.parent.remove_widget(self)
            cnt -= 1
            check_vis()

    def changeType(self, noteId, done):
        global cnt, cnt1
        if changeType_note(noteId, done):
            self.parent.remove_widget(self)
            app = MDApp.get_running_app()
            app.root.ids.search_res1.add_widget(
                ListItemWithCheckbox1(
                    text=self.text, noteId=noteId, done=done)
            )
            cnt -= 1
            cnt1 += 1
            check_vis()


class ListItemWithCheckbox1(OneLineAvatarIconListItem):
    def __init__(self, noteId, done, **kwargs):
        self.noteId = noteId
        self.done = done
        super().__init__(**kwargs)

    def show_edit_dialog(self):
        # Берём чистый текст напрямую из базы данных по noteId
        with sqlite3.connect('usNotes.db') as db:
            sql = db.cursor()
            sql.execute("SELECT note FROM notes WHERE id_note=?", (self.noteId,))
            row = sql.fetchone()
            clean_text = row[0] if row else ''

        self.dialog = MDDialog(
            title="Претвори́ти по́мету",
            type="custom",
            content_cls=MDTextField(
                text=clean_text,
                hint_text="Но́вая запи́сь по́меты",
                mode="fill",
            ),
            buttons=[
                MDFlatButton(
                    text="Отложи́ти",
                    theme_text_color="Custom",
                    text_color=(0.5, 0.5, 0.5, 1),
                    on_release=lambda x: self.dialog.dismiss()
                ),
                MDFlatButton(
                    text="Сохрани́ти",
                    theme_text_color="Custom",
                    text_color=MDApp.get_running_app().theme_cls.primary_color,
                    on_release=self.save_edited_note
                ),
            ],
        )
        self.dialog.open()

    def save_edited_note(self, instance):
        new_text = self.dialog.content_cls.text.strip()
        if update_note(self.noteId, new_text):
            self.dialog.dismiss()
            create()
            create1()

    def delNote(self, noteId):
        global cnt1
        if del_note(noteId):
            self.parent.remove_widget(self)
            cnt1 -= 1
            check_vis()

    def changeType(self, noteId, done):
        global cnt, cnt1
        if changeType_note(noteId, done):
            self.parent.remove_widget(self)
            app = MDApp.get_running_app()
            app.root.ids.search_res.add_widget(
                ListItemWithCheckbox(
                    text=self.text, noteId=noteId, done=done)
            )
            cnt1 -= 1
            cnt += 1
            check_vis()


def create():
    global cnt
    cnt = 0
    app = MDApp.get_running_app()
    res_list_widget = app.root.ids.search_res
    res_list_widget.clear_widgets()
    for res in listNotesFunc():
        if res[3] == 0:
            res_list_widget.add_widget(
                ListItemWithCheckbox(
                    text=f"{res[1]}\n[color=808080][size=12](Сотворе́на : {get_date(res[2])})[/size][/color]",
                    noteId=res[0], done=res[3])
            )
            cnt += 1
    check_vis()


def create1():
    global cnt1
    cnt1 = 0
    app = MDApp.get_running_app()
    res_list_widget = app.root.ids.search_res1
    res_list_widget.clear_widgets()
    for res in listNotesFunc():
        if res[3] == 1:
            res_list_widget.add_widget(
                ListItemWithCheckbox1(
                    text=f"{res[1]}\n[color=808080][size=12](Сотворе́на : {get_date(res[2])})[/size][/color]",
                    noteId=res[0], done=res[3])
            )
            cnt1 += 1
    check_vis()


def check_vis():
    app = MDApp.get_running_app()
    
    if cnt == 0:
        app.root.ids.lb_todo.height = '0dp'
        app.root.ids.lb_todo.opacity = 0
    else:
        app.root.ids.lb_todo.height = '20dp'
        app.root.ids.lb_todo.opacity = 1

    if cnt1 == 0:
        app.root.ids.lb_done.height = '0dp'
        app.root.ids.lb_done.opacity = 0
    else:
        app.root.ids.lb_done.height = '20dp'
        app.root.ids.lb_done.opacity = 1


class MainWindow(MDBoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(self.create_list)

    def create_list(self, *args):
        create()
        create1()


class NotesApp(MDApp):
    def build(self):
        self.title = 'Речникъ'
        
        # Настройка цветовой схемы
        self.theme_cls.primary_palette = "DeepPurple"
        self.theme_cls.primary_hue = "500"
        self.theme_cls.accent_palette = "Teal"
        self.theme_cls.theme_style = "Light"
        
        return MainWindow()

    def addNote(self):
        app = MDApp.get_running_app()
        text = app.root.ids.note_input.text.strip()
        if add_notes(text):
            app.root.ids.note_input.text = ''
            create()
            create1()


if __name__ == '__main__':
    NotesApp().run()