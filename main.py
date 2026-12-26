
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.slider import Slider
from kivy.uix.button import Button
from kivy.metrics import dp, sp
from kivy.graphics import Color, Rectangle


class CipherNexus(App):

    def build(self):
        self.title = "Cipher Nexus"

        root = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(12)
        )

        with root.canvas.before:
            Color(0.06, 0.09, 0.12, 1)
            self.bg = Rectangle(
                pos=root.pos,
                size=root.size
            )

        root.bind(
            pos=self.update_bg,
            size=self.update_bg
        )

        title = Label(
            text="CIPHER NEXUS",
            font_size=sp(28),
            bold=True,
            color=(0, 0.9, 0.65, 1),
            size_hint_y=None,
            height=dp(55)
        )
        root.add_widget(title)

        root.add_widget(Label(
            text="ENTER YOUR MESSAGE",
            size_hint_y=None,
            height=dp(25)
        ))

        self.message = TextInput(
            hint_text="Type your message here...",
            multiline=True,
            font_size=sp(16),
            size_hint_y=None,
            height=dp(110),
            background_color=(0.15, 0.19, 0.23, 1),
            foreground_color=(1, 1, 1, 1),
            padding=dp(12)
        )
        root.add_widget(self.message)

        self.key_label = Label(
            text="SELECT YOUR KEY: 27",
            size_hint_y=None,
            height=dp(30)
        )
        root.add_widget(self.key_label)

        self.slider = Slider(
            min=1,
            max=99,
            value=27,
            step=1,
            size_hint_y=None,
            height=dp(40)
        )
        self.slider.bind(value=self.update_key)
        root.add_widget(self.slider)

        encrypt_btn = Button(
            text="ENCRYPT",
            bold=True,
            font_size=sp(16),
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=(0, 0.65, 0.48, 1)
        )
        encrypt_btn.bind(on_release=self.encrypt)
        root.add_widget(encrypt_btn)

        decrypt_btn = Button(
            text="DECRYPT",
            bold=True,
            font_size=sp(16),
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=(0.14, 0.38, 0.68, 1)
        )
        decrypt_btn.bind(on_release=self.decrypt)
        root.add_widget(decrypt_btn)

        root.add_widget(Label(
            text="RESULT",
            size_hint_y=None,
            height=dp(25)
        ))

        self.output = TextInput(
            hint_text="Your result will appear here...",
            multiline=True,
            readonly=True,
            font_size=sp(16),
            size_hint_y=1,
            background_color=(0.15, 0.19, 0.23, 1),
            foreground_color=(0, 1, 0.7, 1),
            padding=dp(12)
        )
        root.add_widget(self.output)

        self.status = Label(
            text="Ready",
            size_hint_y=None,
            height=dp(25),
            color=(0, 0.9, 0.65, 1)
        )
        root.add_widget(self.status)

        clear_btn = Button(
            text="CLEAR ALL",
            bold=True,
            size_hint_y=None,
            height=dp(45),
            background_normal="",
            background_color=(0.55, 0.16, 0.16, 1)
        )
        clear_btn.bind(on_release=self.clear_all)
        root.add_widget(clear_btn)

        return root

    def update_key(self, slider, value):
        self.key_label.text = (
            "SELECT YOUR KEY: " + str(int(value))
        )

    def encrypt(self, instance):
        message = self.message.text
        key = int(self.slider.value)

        if not message.strip():
            self.status.text = "Enter a message!"
            return

        result = ""

        for char in message:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                result += chr(
                    (ord(char) - base + key) % 26 + base
                )
            else:
                result += char

        self.output.text = result
        self.status.text = "Message encrypted!"

    def decrypt(self, instance):
        message = self.message.text
        key = int(self.slider.value)

        if not message.strip():
            self.status.text = "Enter a message!"
            return

        result = ""

        for char in message:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                result += chr(
                    (ord(char) - base - key) % 26 + base
                )
            else:
                result += char

        self.output.text = result
        self.status.text = "Message decrypted!"

    def clear_all(self, instance):
        self.message.text = ""
        self.output.text = ""
        self.status.text = "Ready"

    def update_bg(self, instance, value):
        self.bg.pos = instance.pos
        self.bg.size = instance.size


CipherNexus().run()
