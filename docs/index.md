# Introduction

FletYandexMobileads for Flet - Yandex MobileAds integration for Flet apps.

This extension allows you to display Yandex interstitial ads in your Flet desktop and mobile applications.

## Example

```python
import flet as ft
from flet_yandex_mobileads import InterstitialAd


# Test ad unit IDs for Yandex MobileAds
IDS = {
    ft.PagePlatform.ANDROID: "R-M-XXXXXXXXXX-X",
    ft.PagePlatform.IOS: "R-M-XXXXXXXXXX-X",
}


def main(page: ft.Page):
    page.title = "Yandex MobileAds Example"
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
        ft.ElevatedButton(
            "Show Interstitial Ad",
            on_click=on_show_ad_click,
        ),
    )


ft.run(main)
```

## Classes

[InterstitialAd](FletYandexMobileads.md)


