import flet as ft
from flet_yandex_mobileads import InterstitialAd


# Test ad unit IDs for Yandex MobileAds
# Replace these with your actual ad unit IDs from Yandex Ads
IDS = {
    ft.PagePlatform.ANDROID: "demo-interstitial-yandex",  # Replace with your Android test ID
    ft.PagePlatform.IOS: "demo-interstitial-yandex",      # Replace with your iOS test ID
    ft.PagePlatform.WINDOWS: "demo-interstitial-yandex",  # Replace with your Windows test ID
    ft.PagePlatform.MACOS: "demo-interstitial-yandex",    # Replace with your macOS test ID
    ft.PagePlatform.LINUX: "demo-interstitial-yandex",    # Replace with your Linux test ID
}


def main(page: ft.Page):
    page.title = "Yandex MobileAds Interstitial Example"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def show_new_interstitial_ad():
        async def show_iad(e: ft.Event[InterstitialAd]):
            # Ad loaded successfully, show it
            await iad.show()

        iad = InterstitialAd(
            unit_id=IDS.get(page.platform, IDS[ft.PagePlatform.ANDROID]),
            on_load=show_iad,
            on_error=lambda e: print("InterstitialAd error:", e.data),
            on_open=lambda e: print("InterstitialAd opened"),
            on_close=lambda e: print("InterstitialAd closed"),
            on_impression=lambda e: print("InterstitialAd impression"),
            on_click=lambda e: print("InterstitialAd clicked"),
        )
        page.add(iad)

    def on_show_ad_click(e):
        show_new_interstitial_ad()

    page.add(
        ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Yandex MobileAds Interstitial Example",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Click the button below to show an interstitial ad",
                    size=14,
                ),
                ft.ElevatedButton(
                    "Show Interstitial Ad",
                    on_click=on_show_ad_click,
                    icon=ft.Icons.AD_UNITS,
                ),
            ],
        ),
    )


ft.run(main)
