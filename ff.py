#:import toast kivymd.toast.toast

ScreenManager:
    MenuScreen:
    IncomeAndExpenseScreen:
    ViewScreen:

<MenuScreen>:
    name: 'menu'
    MDBoxLayout:
        orientation: "vertical"
        MDRectangleFlatButton:
            text: 'expense'
            pos_hint: {'center_x': 0.5, 'center_y': 0.6}
            on_press: root.manager.current = 'in_ex'
        MDRectangleFlatButton:
            text: 'income'
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            on_press: root.manager.current = 'in_ex'
        MDRectangleFlatButton:
            text: 'show'
            pos_hint: {'center_x': 0.5, 'center_y': 0.7}
            on_press: app.showdata()
        MDRectangleFlatButton:
            text: 'resetdb'
            pos_hint: {'center_x': 0.5, 'center_y': 0.4}
            on_press: app.resetdb()
        MDRectangleFlatButton:
            text: 'view'
            pos_hint: {'center_x': 0.5, 'center_y': 0.9}
            on_press: root.manager.current = 'view'
        MDLabel:
            id: label_balance
            text: app.balance_value
            halign: "center"
            pos_hint: {'center_x': 0.5, 'center_y': 0.8}

<IncomeAndExpenseScreen>:
    name: 'in_ex'
    MDTextField:
        id: tbValue
        hint_text: "Enter income/expnse"
        helper_text_mode: "on_focus"
        pos_hint: {'center_x': 0.5, 'center_y': 0.5}
        size_hint_x: None
        width: 200
    MDLabel:
        id: lbDate
        text: "picked date"
        halign: "center"
        pos_hint: {'center_x': 0.5, 'center_y': 0.8}
    MDRectangleFlatButton:
        id: btDate
        text: 'Date'
        pos_hint: {'center_x': 0.5, 'center_y': 0.9}
        on_release: app.show_date_picker()
    MDTextField:
        id: tbNote
        hint_text: "Enter note"
        helper_text_mode: "on_focus"
        pos_hint: {'center_x': 0.5, 'center_y': 0.7}
        size_hint_x: None
        width: 200
    MDDropDownItem:
        id: drop_item
        pos_hint: {'center_x': 0.5, 'center_y': 0.3}
        text: 'Item 0'
        on_release: app.menu.open()
    MDRectangleFlatButton:
        text: 'Back'
        pos_hint: {'center_x': 0.7, 'center_y': 0.1}
        on_press: root.manager.current = 'menu'
    MDRectangleFlatButton:
        text: 'Save'
        pos_hint: {'center_x': 0.3, 'center_y': 0.1}
        on_press: app.submit(
            {'date': lbDate.text, 'type': 'I', 'val': tbValue.text, 'category': drop_item.current_item, 'note': tbNote.text})

<ViewScreen>:
    name: 'view'
-------------------

from kivymd.app import MDApp
from kivymd.uix.datatables import MDDataTable, TableHeader, TableData, TablePagination
from kivymd.uix.label import MDLabel
from kivy.lang.builder import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.core.window import Window
from kivy.uix.textinput import TextInput
from kivy.uix.anchorlayout import AnchorLayout
from kivy.animation import Animation
from kivymd.uix.chip import MDChip
from kivymd.uix.screen import MDScreen
from kivymd.uix.menu import MDDropdownMenu
from kivy.properties import StringProperty
from kivy.uix.label import Label
from kivymd.uix.picker import MDDatePicker

from kivy.metrics import dp
# from helper import screen_helper
import sqlite3

Window.size = (540, 1000)


class MenuScreen(Screen):
    pass


class IncomeAndExpenseScreen(Screen):
    pass


class ViewScreen(Screen):
    def load_table(self):
        db = sqlite3.connect('mym.db')
        c = db.cursor()
        # c.execute("select sum(case type when 'I' then value when 'E' then -1*value END ) from trans")
        c.execute("select sum (value) from trans")
        records = c.fetchall()
        balance_value = records[0][0]
        print(balance_value)

        c.execute("select * from trans")
        records = c.fetchall()

        layout = AnchorLayout()
        self.data_tables = MDDataTable(
            pos_hint={'center_x': 0.5, 'top': 0.99},
            size_hint=(0.9, 0.6),
            use_pagination=True,
            check=True,
            column_data=[
                ("Date", dp(30)),
                ("Type", dp(5)),
                ("Value", dp(15)),
                ("Category", dp(15)),
                ("Note", dp(50))
            ],
            row_data=[
                (f"{r[1]}", f"{r[2]}", f"{r[3]}", f"{r[4]}", f"{r[5]}") for r in records
            ]
        )
        balance = MDLabel(
            text=f"{balance_value}",
            halign="center"
        )
        self.add_widget(balance)
        self.add_widget(self.data_tables)
        return layout

    def on_enter(self):
        self.load_table()

    def removes_marks_all_chips(self, selected_instance_chip):
        for instance_chip in self.ids.chip_box.children:
            if instance_chip != selected_instance_chip:
                instance_chip.active = False


# Create the screen manager
sm = ScreenManager()
sm.add_widget(MenuScreen(name='menu'))
sm.add_widget(IncomeAndExpenseScreen(name='in_ex'))
sm.add_widget(ViewScreen(name='view'))


class MYM(MDApp):
    balance_value = StringProperty()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.theme_cls.primary_palette = "Purple"
        self.theme_cls.primary_hue = "700"
        self.theme_cls.theme_style = "Dark"

        self.screen = Builder.load_file('screen_helper.kv')
        menu_items = [
            {
                "viewclass": "OneLineListItem",
                "text": f"Food",
                "height": dp(56),
                "on_release": lambda x=f"Food": self.set_item(x),
            },
            {
                "viewclass": "OneLineListItem",
                "text": f"Clothes",
                "height": dp(56),
                "on_release": lambda x=f"Clothes": self.set_item(x),
            },
            {
                "viewclass": "OneLineListItem",
                "text": f"Entertainment",
                "height": dp(56),
                "on_release": lambda x=f"Entertainment": self.set_item(x),
            },
            {
                "viewclass": "OneLineListItem",
                "text": f"Gifts",
                "height": dp(56),
                "on_release": lambda x=f"Gifts": self.set_item(x),
            },
            {
                "viewclass": "OneLineListItem",
                "text": f"Transport",
                "height": dp(56),
                "on_release": lambda x=f"Transport": self.set_item(x),
            },
            {
                "viewclass": "OneLineListItem",
                "text": f"Other",
                "height": dp(56),
                "on_release": lambda x=f"Other": self.set_item(x),
            }

        ]
        # print(self.screen.get_screen("in_ex").ids.drop_item)
        self.menu = MDDropdownMenu(
            caller=self.screen.get_screen("in_ex").ids.drop_item,
            items=menu_items,
            position="center",
            width_mult=2,
        )
        self.menu.bind()

        db = sqlite3.connect('mym.db')
        c = db.cursor()
        # c.execute("select sum(case type when 'I' then value when 'E' then -1*value END ) from trans")
        c.execute("select sum (value) from trans")
        records = c.fetchall()
        self.balance_value = f"{records[0][0]}"
        print(self.balance_value)

    def set_item(self, text_item):
        self.screen.get_screen("in_ex").ids.drop_item.set_item(text_item)
        self.menu.dismiss()

    def build(self):
        db = sqlite3.connect('mym.db')
        c = db.cursor()

        c.execute(""" create table if not exists trans
                      (
                          id
                          INTEGER,
                          date
                          TEXT,
                          type
                          TEXT,
                          value
                          REAL,
                          category
                          TEXT,
                          note
                          TEXT
                      ) """)

        db.commit()
        db.close()

        # self.screen = Builder.load_file('screen_helper.kv')

        return self.screen

    def submit(self, values):
        db = sqlite3.connect('mym.db')
        c = db.cursor()
        c.execute("insert into trans(date,type,value,category,note) values (:date,:type,:val,:category,:note)", values)
        db.commit()
        c.execute("select sum (value) from trans")
        records = c.fetchall()
        self.balance_value = f"{records[0][0]}"
        db.close()

    def resetdb(self):
        db = sqlite3.connect('mym.db')
        c = db.cursor()
        c.execute("delete from trans")
        db.commit()
        db.close()

    def showdata(self):
        db = sqlite3.connect('mym.db')
        c = db.cursor()
        c.execute("select * from trans")
        records = c.fetchall()
        for r in records:
            print(r)
        db.close()

    def on_save(self, instance, value, date_range):
        print(instance, value, date_range)
        self.screen.get_screen("in_ex").ids.lbDate.text = f"{value}"

    def show_date_picker(self):
        date_dialog = MDDatePicker()
        date_dialog.bind(on_save=self.on_save)
        date_dialog.open()


MYM().run()