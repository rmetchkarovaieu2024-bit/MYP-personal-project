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
