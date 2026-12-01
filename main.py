from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.utils import platform
from kivy.core.window import Window


class TurzinnLauncherUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=12, **kwargs)

        # Topo do launcher
        top_box = BoxLayout(orientation="vertical", size_hint_y=None, height=78, spacing=4)
        self.title_label = Label(
            text="TURZINN LAUNCHER",
            font_size="24sp",
            bold=True,
            halign="left",
            valign="middle",
        )
        self.title_label.bind(size=self.title_label.setter("text_size"))

        self.status_label = Label(
            text="Moto G24 • Base pronta",
            font_size="13sp",
            halign="left",
            valign="middle",
        )
        self.status_label.bind(size=self.status_label.setter("text_size"))

        top_box.add_widget(self.title_label)
        top_box.add_widget(self.status_label)
        self.add_widget(top_box)

        # Grade de atalhos rápidos
        quick_title = Label(
            text="Acesso Rápido",
            font_size="15sp",
            bold=True,
            size_hint_y=None,
            height=28,
            halign="left",
        )
        quick_title.bind(size=quick_title.setter("text_size"))
        self.add_widget(quick_title)

        quick_grid = GridLayout(cols=2, size_hint_y=None, height=116, spacing=10)
        for nome in ["Home", "Ferramentas", "Jogos / Mods", "Ajustes"]:
            btn = Button(text=nome, font_size="15sp")
            btn.bind(on_press=lambda _, n=nome: self.selecionar_atalho(n))
            quick_grid.add_widget(btn)
        self.add_widget(quick_grid)

        # Lista expansível de módulos / atalhos do launcher
        list_title = Label(
            text="Módulos & Atalhos",
            font_size="15sp",
            bold=True,
            size_hint_y=None,
            height=28,
            halign="left",
        )
        list_title.bind(size=list_title.setter("text_size"))
        self.add_widget(list_title)

        scroll = ScrollView(do_scroll_x=False)
        self.lista_box = GridLayout(cols=1, spacing=8, size_hint_y=None)
        self.lista_box.bind(minimum_height=self.lista_box.setter("height"))

        itens = [
            "THZ Launcher Core — Tela principal",
            "Atalhos rápidos — Organização de apps",
            "Tema & Layout — Visual do Moto G24",
            "Próximos módulos — Em desenvolvimento",
        ]
        for item in itens:
            b = Button(
                text=item,
                size_hint_y=None,
                height=52,
                font_size="14sp",
                halign="left",
            )
            b.bind(size=b.setter("text_size"))
            b.padding = (14, 0)
            b.bind(on_press=lambda _, txt=item: self.selecionar_atalho(txt))
            self.lista_box.add_widget(b)

        scroll.add_widget(self.lista_box)
        self.add_widget(scroll)

    def selecionar_atalho(self, nome):
        self.status_label.text = f"Selecionado: {nome}"


class TurzinnLauncherApp(App):
    def build(self):
        if platform != "android":
            Window.size = (412, 915)
        self.title = "Turzinn Launcher"
        return TurzinnLauncherUI()


if __name__ == "__main__":
    TurzinnLauncherApp().run()
    
