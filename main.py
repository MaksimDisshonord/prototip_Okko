from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.uix.button import Button



OKKO_RED    = (0.89, 0.13, 0.13, 1)
OKKO_DARK   = (0.10, 0.10, 0.12, 1)
OKKO_CARD   = (0.14, 0.14, 0.17, 1)
OKKO_CARD2  = (0.18, 0.18, 0.22, 1)
OKKO_ACCENT = (1.0,  0.82, 0.0,  1)
OKKO_GREEN  = (0.2,  0.78, 0.35, 1)
OKKO_GRAY   = (0.55, 0.55, 0.60, 1)
OKKO_WHITE  = (1,    1,    1,    1)
OKKO_TEXTER = (0.65, 0.65, 0.70, 1)


Window.size = (400, 800)
Window.clearcolor = OKKO_DARK

class SplashScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = FloatLayout()

        logo = Label(
            text='OKKO',
            color=(1, 0, 0, 1),
            font_size=dp(56),
            bold=True,
            size_hint=(None, None),
            size=(dp(200), dp(80)),
            pos_hint={'center_x': 0.5, 'center_y': 0.6}
        )

        slogan = Label(
            text='Паливо. Сервіс. Турбота.',
            color=(0.6, 0.6, 0.6, 1),
            font_size=dp(14),
            size_hint=(None, None),
            size=(dp(300), dp(30)),
            pos_hint={'center_x': 0.5, 'center_y': 0.48}
        )

        layout.add_widget(logo)
        layout.add_widget(slogan)
        self.add_widget(layout)

        # через 2 секунды автоматически переходим на главный экран
        Clock.schedule_once(self.go_to_main, 2)

    def go_to_main(self, dt):
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'main'


class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = BoxLayout(orientation='vertical')
        root.add_widget(self._build_topbar())

        scroll = ScrollView(do_scroll_x=False)
        content = BoxLayout(
            orientation='vertical',
            spacing=dp(14),
            padding=[dp(16), dp(12), dp(16), dp(24)],
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter('height'))

        content.add_widget(self._build_balance_card())
        content.add_widget(self._build_fuel_section())
        content.add_widget(self._build_promo_banner())

        scroll.add_widget(content)
        root.add_widget(scroll)
        self.add_widget(root)

    # ── Верхняя панель ──
    def _build_topbar(self):
        bar = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(60),
            padding=[dp(16), dp(8)]
        )
        with bar.canvas.before:
            Color(*OKKO_CARD)
            self.bar_bg = Rectangle(pos=bar.pos, size=bar.size)
        bar.bind(
            pos=lambda *a: setattr(self.bar_bg, 'pos', bar.pos),
            size=lambda *a: setattr(self.bar_bg, 'size', bar.size)
        )
        logo = Label(
            text='[b][color=e32121]OKKO[/color][/b]', markup=True,
            font_size=dp(26), size_hint_x=None, width=dp(90),
            halign='left', valign='middle'
        )
        logo.bind(size=lambda *a: setattr(logo, 'text_size', logo.size))

        city = Label(
            text='📍 Миколаїв', font_size=dp(13),
            color=OKKO_TEXTER, halign='left', valign='middle'
        )
        city.bind(size=lambda *a: setattr(city, 'text_size', city.size))

        bar.add_widget(logo)
        bar.add_widget(city)
        return bar

    # ── Карточка баланса ──
    def _build_balance_card(self):
        wrapper = BoxLayout(size_hint_y=None, height=dp(150))
        card = BoxLayout(
            orientation='vertical',
            spacing=dp(6),
            padding=[dp(16), dp(14)]
        )
        with card.canvas.before:
            Color(*OKKO_CARD)
            self.card_bg = RoundedRectangle(
                pos=card.pos, size=card.size, radius=[dp(18)]
            )
        card.bind(
            pos=lambda *a: setattr(self.card_bg, 'pos', card.pos),
            size=lambda *a: setattr(self.card_bg, 'size', card.size)
        )
        title = Label(
            text='Мій бонусний рахунок', font_size=dp(13),
            color=OKKO_TEXTER, halign='left', valign='middle',
            size_hint_y=None, height=dp(22)
        )
        title.bind(size=lambda *a: setattr(title, 'text_size', title.size))

        points = Label(
            text='[b]2 840[/b] балів', markup=True,
            font_size=dp(36), color=OKKO_WHITE,
            halign='left', valign='middle',
            size_hint_y=None, height=dp(50)
        )
        points.bind(size=lambda *a: setattr(points, 'text_size', points.size))

        equiv = Label(
            text='≈ 2200 грн', font_size=dp(13),
            color=OKKO_ACCENT, halign='left', valign='middle',
            size_hint_y=None, height=dp(20)
        )
        equiv.bind(size=lambda *a: setattr(equiv, 'text_size', equiv.size))

        card.add_widget(title)
        card.add_widget(points)
        card.add_widget(equiv)
        wrapper.add_widget(card)
        return wrapper

    # ── Секция топлива ──
    def _build_fuel_section(self):
        box = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10)
        )
        box.bind(minimum_height=box.setter('height'))

        header = Label(
            text='Паливо сьогодні',
            font_size=dp(18), color=OKKO_WHITE, bold=True,
            halign='left', valign='middle',
            size_hint_y=None, height=dp(40)
        )
        header.bind(size=lambda *a: setattr(header, 'text_size', header.size))
        box.add_widget(header)

        fuels = [
            ('A-95 Pulls', '42.99', '▲ 0.50', OKKO_RED),
            ('A-95',       '40.49', '—',       OKKO_GRAY),
            ('A-92',       '38.99', '▼ 0.20',  OKKO_GREEN),
            ('ДП Pulls',   '43.49', '▲ 0.30',  OKKO_RED),
            ('ДП',         '41.49', '—',        OKKO_GRAY),
            ('Gas LPG',    '19.99', '▲ 0.10',  OKKO_RED),
        ]

        grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None)
        grid.bind(minimum_height=grid.setter('height'))

        for name, price, delta, delta_color in fuels:
            grid.add_widget(
                self._build_fuel_card(name, price, delta, delta_color)
            )

        box.add_widget(grid)
        return box

    # ── Одна карточка топлива ──
    def _build_fuel_card(self, name, price, delta, delta_color):
        card = BoxLayout(
            orientation='vertical',
            size_hint_y=None, height=dp(86),
            spacing=dp(2), padding=[dp(12), dp(10)]
        )
        with card.canvas.before:
            Color(*OKKO_CARD2)
            bg = RoundedRectangle(pos=card.pos, size=card.size, radius=[dp(14)])
        card.bind(
            pos=lambda w, *a, b=bg: setattr(b, 'pos', w.pos),
            size=lambda w, *a, b=bg: setattr(b, 'size', w.size)
        )

        lbl_name = Label(
            text=name, font_size=dp(12), color=OKKO_TEXTER,
            halign='left', valign='middle',
            size_hint_y=None, height=dp(20)
        )
        lbl_name.bind(size=lambda w, *a: setattr(w, 'text_size', w.size))

        lbl_price = Label(
            text=f'[b]{price}[/b] грн/л', markup=True,
            font_size=dp(20), color=OKKO_WHITE,
            halign='left', valign='middle',
            size_hint_y=None, height=dp(32)
        )
        lbl_price.bind(size=lambda w, *a: setattr(w, 'text_size', w.size))

        lbl_delta = Label(
            text=delta, font_size=dp(11), color=delta_color,
            halign='left', valign='middle',
            size_hint_y=None, height=dp(18)
        )
        lbl_delta.bind(size=lambda w, *a: setattr(w, 'text_size', w.size))

        card.add_widget(lbl_name)
        card.add_widget(lbl_price)
        card.add_widget(lbl_delta)
        return card

    # ── Промо-баннер ──
    def _build_promo_banner(self):

        # Внешний wrapper задаёт высоту баннера
        banner = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(90),
            spacing=dp(12),
            padding=[dp(16), dp(14)]
        )

        # Тёмно-красный фон баннера
        with banner.canvas.before:
            Color(0.50, 0.10, 0.10, 1)   #OKKO_RED
            bg = RoundedRectangle(
                pos=banner.pos,
                size=banner.size,
                radius=[dp(18)]
            )
        banner.bind(
            pos=lambda w, *a, b=bg: setattr(b, 'pos', w.pos),
            size=lambda w, *a, b=bg: setattr(b, 'size', w.size)
        )

        # ── Левая часть: текст ──
        text_box = BoxLayout(orientation='vertical')

        lbl_tag = Label(
            text='🔥 Акція',
            font_size=dp(11), color=OKKO_ACCENT,  # жёлтый
            bold=True, halign='left', valign='middle'
        )
        lbl_tag.bind(size=lambda *a: setattr(lbl_tag, 'text_size', lbl_tag.size))


        lbl_discount = Label(
            text='[b][color=e32121]–10%[/color] знижки[/b]\nна Pulls 95',
            markup=True,
            font_size=dp(15), color=OKKO_WHITE,
            halign='left', valign='middle'
        )
        lbl_discount.bind(
            size=lambda *a: setattr(lbl_discount, 'text_size', lbl_discount.size)
        )

        lbl_date = Label(
            text='До 31 березня',
            font_size=dp(11), color=OKKO_TEXTER,
            halign='left', valign='top'
        )
        lbl_date.bind(size=lambda *a: setattr(lbl_date, 'text_size', lbl_date.size))

        text_box.add_widget(lbl_tag)
        text_box.add_widget(lbl_discount)
        text_box.add_widget(lbl_date)

        # ── Правая часть: кнопка ──
        btn_box = BoxLayout(
            size_hint_x=None,
            width=dp(110)
        )

        btn = Button(
            text='Детальніше',
            font_size=dp(13),
            bold=True,
            color=OKKO_WHITE,
            size_hint=(None, None),
            size=(dp(100), dp(40)),
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            background_normal='',
            background_down='',
            background_color=(0, 0, 0, 0)   # прозрачный
        )


        with btn.canvas.before:
            Color(*OKKO_RED)
            btn_bg = RoundedRectangle(
                pos=btn.pos,
                size=btn.size,
                radius=[dp(12)]
            )
        btn.bind(
            pos=lambda w, *a, b=btn_bg: setattr(b, 'pos', w.pos),
            size=lambda w, *a, b=btn_bg: setattr(b, 'size', w.size)
        )


        btn.bind(on_press=self.on_promo_press)

        btn_box.add_widget(btn)

        banner.add_widget(text_box)
        banner.add_widget(btn_box)
        return banner

    def on_promo_press(self, instance):
        print('Кнопка Детальніше натиснута!')

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(MainScreen(name='main'))
        sm.current = 'splash'
        return sm


if __name__ == '__main__':
    MyApp().run()