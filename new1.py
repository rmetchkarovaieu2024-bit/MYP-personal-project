


from kivymd.app import MDApp
from kivy.lang.builder import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window


Window.size = (300, 500)


screen_helper = """
ScreenManager:
    MenuScreen:
    ProfileScreen:
    UploadScreen:
<MenuScreen>:
    name: 'menu'
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "My money"
            right_action_items: [["dots-vertical", lambda x: app.callback()]]
            left_action_items: [["menu", lambda x: app.callback()]]
        MDButton:
            text: "costs"
            pos_hint: {"center_x": 0.5, "center_y": 0.6}
            style: "outlined"
            on_release: root.manager.current = "costs"
    
        MDButton:
            text: "income"
            pos_hint: {"center_x": 0.5, "center_y": 0.5}
            style: "outlined"
            on_release: root.manager.current = "income"

<ProfileScreen>:
    name: 'costs'
    MDTextField:
        hint_text: "Enter costs"
        helper_text_mode: "on_focus"
        pos_hint:{'center_x': 0.5, 'center_y': 0.5}
        size_hint_x:None
        width:200
    MDButton:
        text: "Back"
        pos_hint: {"center_x": 0.5, "center_y": 0.1}
        style: "outlined"
        on_release: root.manager.current = "menu"

<UploadScreen>:
    name: 'income'
    MDTextField:
        hint_text: "Enter income"
        helper_text_mode: "on_focus"
        pos_hint:{'center_x': 0.5, 'center_y': 0.5}
        size_hint_x:None
        width:200
    MDButton:
        text: 'Back'
        pos_hint: {'center_x':0.5,'center_y':0.1}
        style: "outlined"
        on_press: root.manager.current = 'menu'

"""


class MenuScreen(Screen):
    pass


class ProfileScreen(Screen):
    pass


class UploadScreen(Screen):
    pass


# Create the screen manager
sm = ScreenManager()
sm.add_widget(MenuScreen(name='menu'))
sm.add_widget(ProfileScreen(name='costs'))
sm.add_widget(UploadScreen(name='income'))


class MYM(MDApp):

    def build(self):
        self.theme_cls.primary_palette = "Purple"
        self.theme_cls.primary_hue = "700"
        self.theme_cls.theme_style = "Dark"
        screen = Builder.load_string(screen_helper)

        return screen


MYM().run()
