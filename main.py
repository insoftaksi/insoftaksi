from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.window import Window

Window.clearcolor = (0.96, 0.96, 0.96, 1)

class TaksiIlova(App):
    def build(self):
        self.title = "Insof Taksi"
        asosiy = BoxLayout(orientation='vertical', padding=25, spacing=15)

        sarlavha = Label(
            text="INSOF TAKSI",
            font_size='28sp',
            bold=True,
            color=(0.1, 0.1, 0.1, 1),
            size_hint_y=None,
            height=60
        )

        self.qayerdan = TextInput(
            hint_text="Qayerdan? (Manzilingizni yozing)",
            multiline=False,
            font_size='18sp',
            size_hint_y=None,
            height=55
        )

        self.qayerga = TextInput(
            hint_text="Qayerga borasiz?",
            multiline=False,
            font_size='18sp',
            size_hint_y=None,
            height=55
        )

        self.telefon = TextInput(
            hint_text="Telefon raqamingiz (+998...)",
            multiline=False,
            input_filter='int',
            font_size='18sp',
            size_hint_y=None,
            height=55
        )

        tugma = Button(
            text="TAKSI CHAQIRISH",
            font_size='20sp',
            bold=True,
            background_color=(1, 0.75, 0, 1),
            color=(0, 0, 0, 1),
            size_hint_y=None,
            height=65
        )
        tugma.bind(on_press=self.buyurtma_berish)

        asosiy.add_widget(sarlavha)
        asosiy.add_widget(self.qayerdan)
        asosiy.add_widget(self.qayerga)
        asosiy.add_widget(self.telefon)
        asosiy.add_widget(tugma)

        return asosiy

    def buyurtma_berish(self, instance):
        if not self.qayerdan.text or not self.qayerga.text or not self.telefon.text:
            xabar = "Iltimos, barcha maydonlarni to'ldiring!"
        else:
            xabar = (
                f"Buyurtmangiz qabul qilindi!\n\n"
                f"Manzil: {self.qayerdan.text} -> {self.qayerga.text}\n"
                f"Tel: +{self.telefon.text}\n"
                f"Haydovchi tez orada bog'lanadi."
            )

        oyna = Popup(
            title="Buyurtma holati",
            content=Label(text=xabar, halign='center'),
            size_hint=(0.85, 0.4)
        )
        oyna.open()

if __name__ == '__main__':
    TaksiIlova().run()
      
