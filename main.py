from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.utils import platform
from kivy.core.window import Window


class LauncherRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=12, **kwargs)

        # Topo / Cabeçalho
        header = BoxLayout(orientation="vertical", size_hint_y=None, height=84, spacing=4)
        self.title_lbl = Label(
            text="TURZINN LAUNCHER",
            font_size="24sp",
            bold=True,
            halign="left",
            valign="middle",
        )
        self.title_lbl.bind(size=self.title_lbl.setter("text_size"))

        self.status_lbl = Label(
            text="Pronto • Moto G24 / Android",
            font_size="13sp",
            halign="left",
            valign="middle",
        )
        self.status_lbl.bind(size=self.status_lbl.setter("text_size"))

        header.add_widget(self.title_lbl)
        header.add_widget(self.status_lbl)
        self.add_widget(header)

        # Barra de abrir por package name (ex: com.android.settings)
        pkg_row = BoxLayout(orientation="horizontal", size_hint_y=None, height=52, spacing=8)
        self.pkg_input = TextInput(
            hint_text="Package name (ex: com.android.settings)",
            multiline=False,
            font_size="14sp",
        )
        open_pkg_btn = Button(
            text="Abrir",
            size_hint_x=None,
            width=96,
            font_size="15sp",
            bold=True,
        )
        open_pkg_btn.bind(on_press=lambda *_: self.launch_package(self.pkg_input.text.strip()))
        pkg_row.add_widget(self.pkg_input)
        pkg_row.add_widget(open_pkg_btn)
        self.add_widget(pkg_row)

        # Atalhos rápidos principais
        quick_grid = GridLayout(cols=2, size_hint_y=None, height=120, spacing=10)
        shortcuts = [
            ("Configurações", "com.android.settings"),
            ("Telefone", "com.android.dialer"),
            ("Mensagens", "com.google.android.apps.messaging"),
            ("Câmera", "com.android.camera2"),
        ]
        for label_txt, pkg_name in shortcuts:
            btn = Button(text=label_txt, font_size="15sp")
            btn.bind(on_press=lambda _, p=pkg_name: self.launch_package(p))
            quick_grid.add_widget(btn)
        self.add_widget(quick_grid)

        # Lista rolável de apps instalados (quando no Android)
        list_title = Label(
            text="Apps Instalados",
            font_size="16sp",
            bold=True,
            size_hint_y=None,
            height=30,
            halign="left",
        )
        list_title.bind(size=list_title.setter("text_size"))
        self.add_widget(list_title)

        scroll = ScrollView(do_scroll_x=False)
        self.apps_grid = GridLayout(cols=1, spacing=8, size_hint_y=None)
        self.apps_grid.bind(minimum_height=self.apps_grid.setter("height"))
        scroll.add_widget(self.apps_grid)
        self.add_widget(scroll)

        self.populate_apps()

    def populate_apps(self):
        self.apps_grid.clear_widgets()
        apps = self.get_installed_apps()

        if not apps:
            empty_lbl = Label(
                text="Nenhum app listado ou rodando fora do Android.",
                size_hint_y=None,
                height=48,
                font_size="14sp",
            )
            self.apps_grid.add_widget(empty_lbl)
            return

        for app_name, pkg_name in apps:
            btn = Button(
                text=f"{app_name}  ({pkg_name})",
                size_hint_y=None,
                height=54,
                font_size="13sp",
                halign="left",
            )
            btn.bind(size=btn.setter("text_size"))
            btn.padding = (14, 0)
            btn.bind(on_press=lambda _, p=pkg_name: self.launch_package(p))
            self.apps_grid.add_widget(btn)

    def get_installed_apps(self):
        if platform != "android":
            return [
                ("Configurações (Teste)", "com.android.settings"),
                ("Navegador (Teste)", "com.android.chrome"),
            ]

        try:
            from jnius import autoclass

            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            Intent = autoclass("android.content.Intent")
            PackageManager = autoclass("android.content.pm.PackageManager")

            activity = PythonActivity.mActivity
            pm = activity.getPackageManager()

            main_intent = Intent(Intent.ACTION_MAIN, None)
            main_intent.addCategory(Intent.CATEGORY_LAUNCHER)

            resolve_infos = pm.queryIntentActivities(main_intent, 0)
            found = []
            for i in range(resolve_infos.size()):
                ri = resolve_infos.get(i)
                label = str(ri.loadLabel(pm))
                pkg = str(ri.activityInfo.packageName)
                if pkg and pkg != activity.getPackageName():
                    found.append((label, pkg))

            found.sort(key=lambda item: item[0].lower())
            return found
        except Exception as exc:
            self.status_lbl.text = f"Aviso ao listar apps: {exc}"
            return []

    def launch_package(self, package_name):
        if not package_name:
            self.status_lbl.text = "Digite ou escolha um package name."
            return

        if platform != "android":
            self.status_lbl.text = f"[PC] Simulando abrir: {package_name}"
            return

        try:
            from jnius import autoclass

            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            Intent = autoclass("android.content.Intent")

            activity = PythonActivity.mActivity
            pm = activity.getPackageManager()
            intent = pm.getLaunchIntentForPackage(package_name)

            if intent is None:
                self.status_lbl.text = f"App não encontrado: {package_name}"
                return

            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            activity.startActivity(intent)
            self.status_lbl.text = f"Abrindo {package_name}..."
        except Exception as exc:
            self.status_lbl.text = f"Erro ao abrir {package_name}: {exc}"


class TurzinnLauncherApp(App):
    def build(self):
        if platform != "android":
            Window.size = (412, 915)
        self.title = "Turzinn Launcher"
        return LauncherRoot()


if __name__ == "__main__":
    TurzinnLauncherApp().run()
        
