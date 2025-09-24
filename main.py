from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.camera import Camera
from kivy.uix.button import Button

class CameraApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')
        self.camera = Camera(play=True)
        btn = Button(text='Capturar')
        btn.bind(on_press=self.capturar)
        layout.add_widget(self.camera)
        layout.add_widget(btn)
        return layout

    def capturar(self, *args):
        self.camera.export_to_png("captura.png")

if __name__ == '__main__':
    CameraApp().run()