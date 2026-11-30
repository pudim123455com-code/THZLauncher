import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.utils import platform

# Cor de fundo escura estilo gamer/Terraria
Window.clearcolor = (0.08, 0.09, 0.12, 1)


class TLauncherApp(App):
    def build(self):
        self.title = "Turzinn Launcher"

        # Pasta onde os mods/mundos/texturas do seu app vão ficar salvos
        if platform == 'android':
            from android.storage import primary_external_storage_path
            base_dir = primary_external_storage_path()
            self.launcher_dir = os.path.join(base_dir, "TurzinnLauncher")
        else:
            self.launcher_dir = os.path.join(os.getcwd(), "TurzinnLauncher")

        # Cria as subpastas automaticamente se não existirem
        for subpasta in ["Mods", "Texturas", "Mundos", "Personagens"]:
            os.makedirs(os.path.join(self.launcher_dir, subpasta), exist_ok=True)

        # Layout principal (de cima para baixo)
        root = BoxLayout(orientation='vertical', padding=16, spacing=12)

        # 1. Cabeçalho
        header = Label(
            text="[b][color=38bdf8]TURZINN LAUNCHER[/color][/b]\n[size=14sp][color=94a3b8]Gerenciador de Mods, Texturas & Saves para Terraria[/color][/size]",
            markup=True,
            size_hint_y=0.16,
            halign="center",
            valign="middle"
        )
        root.add_widget(header)

        # 2. Barra de status / avisos
        self.status_label = Label(
            text=f"[color=a3e635]Pronto![/color] Pasta: {self.launcher_dir}",
            markup=True,
            size_hint_y=0.10,
            font_size='12sp'
        )
        root.add_widget(self.status_label)

        # 3. Área com rolagem para os botões de categoria
        scroll = ScrollView(size_hint_y=0.56)
        lista = GridLayout(cols=1, spacing=10, size_hint_y=None)
        lista.bind(minimum_height=lista.setter('height'))

        categorias = [
            ("MODS & SCRIPTS", "Mods", (0.15, 0.39, 0.92, 1)),
            ("PACOTES DE TEXTURA", "Texturas", (0.55, 0.24, 0.85, 1)),
            ("MUNDOS (.wld)", "Mundos", (0.06, 0.58, 0.35, 1)),
            ("PERSONAGENS (.plr)", "Personagens", (0.85, 0.46, 0.05, 1)),
        ]

        for titulo, pasta, cor in categorias:
            btn = Button(
                text=titulo,
                size_hint_y=None,
                height=110,
                background_normal='',
                background_color=cor,
                bold=True,
                font_size='16sp'
            )
            btn.bind(on_release=lambda instance, p=pasta: self.listar_arquivos(p))
            lista.add_widget(btn)

        scroll.add_widget(lista)
        root.add_widget(scroll)

        # 4. Botão gigante para abrir o Terraria
        btn_jogar = Button(
            text="JOGAR TERRARIA",
            size_hint_y=0.18,
            background_normal='',
            background_color=(0.13, 0.77, 0.37, 1),
            bold=True,
            font_size='20sp'
        )
        btn_jogar.bind(on_release=self.abrir_terraria)
        root.add_widget(btn_jogar)

        return root

    def listar_arquivos(self, subpasta):
        caminho = os.path.join(self.launcher_dir, subpasta)
        arquivos = os.listdir(caminho) if os.path.exists(caminho) else []
        qtd = len(arquivos)
        if qtd == 0:
            self.status_label.text = f"[color=facc15]{subpasta}:[/color] Nenhum arquivo ainda. Coloque arquivos em {caminho}"
        else:
            nomes = ", ".join(arquivos[:3])
            self.status_label.text = f"[color=38bdf8]{subpasta} ({qtd}):[/color] {nomes}"

    def abrir_terraria(self, instance):
        if platform != 'android':
            self.status_label.text = "[color=facc15]Modo teste no Pydroid:[/color] No APK instalado, isso abre o Terraria!"
            return

        try:
            from jnius import autoclass
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            activity = PythonActivity.mActivity
            pm = activity.getPackageManager()
            # Pacote oficial do Terraria na Play Store
            intent = pm.getLaunchIntentForPackage("com.and.games505.TerrariaPaid")
            if intent is not None:
                activity.startActivity(intent)
            else:
                self.status_label.text = "[color=f87171]Erro:[/color] Terraria não encontrado no celular!"
        except Exception as e:
            self.status_label.text = f"[color=f87171]Erro ao abrir:[/color] {str(e)}"


if __name__ == "__main__":
    TLauncherApp().run()
