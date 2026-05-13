import flet as ft

def main(page: ft.Page):
    page.title = "Thai Lottery VIP"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = "always"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    header = ft.Container(
        content=ft.Text("থাই লটারি ভিআইপি প্রেডিকশন", size=28, weight="bold", color="gold"),
        padding=20, bgcolor="blue900", border_radius=10
    )

    numbers = ft.Card(
        content=ft.Container(
            content=ft.Column([
                ft.Text("আজকের স্পেশাল টিপস", size=20, weight="bold"),
                ft.Row([
                    ft.Container(content=ft.Text("741", size=30), bgcolor="red", padding=10, border_radius=5),
                    ft.Container(content=ft.Text("852", size=30), bgcolor="red", padding=10, border_radius=5),
                ], alignment=ft.MainAxisAlignment.CENTER),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=20
        )
    )

    buttons = ft.Column([
        ft.ElevatedButton("ইমোতে মেসেজ দিন", icon=ft.Icons.CHAT, bgcolor="blue", color="white", width=250),
        ft.ElevatedButton("হোয়াটসঅ্যাপে যোগাযোগ", icon=ft.Icons.PHONE, bgcolor="green", color="white", width=250),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    page.add(header, ft.Divider(height=20), numbers, ft.Divider(height=20), buttons)

ft.app(target=main, port=8081, host="0.0.0.0", view=ft.AppView.WEB_BROWSER)
