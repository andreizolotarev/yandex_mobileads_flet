# InterstitialAd

Yandex MobileAds Interstitial Ad control for Flet.

Interstitial ads are full-screen ads that cover the entire interface. They are displayed at natural transition points in the app, such as during level transitions in games or after completing an action.

## Usage

```python
from flet_yandex_mobileads import InterstitialAd
import flet as ft

def show_ad():
    async def on_load(e: ft.Event[InterstitialAd]):
        # Ad loaded successfully, show it
        await iad.show()
    
    iad = InterstitialAd(
        unit_id="R-M-XXXXXXXXXX-X",
        on_load=on_load,
        on_error=lambda e: print("Error:", e.data),
        on_open=lambda e: print("Ad opened"),
        on_close=lambda e: print("Ad closed"),
        on_impression=lambda e: print("Ad impression"),
        on_click=lambda e: print("Ad clicked"),
    )
    page.add(iad)
```

## Properties

- `unit_id` (str): The Yandex ad unit ID for the interstitial ad.

## Events

- `on_load`: Triggered when the ad is successfully loaded. Use this event to call `iad.show()` to display the ad.
- `on_error`: Triggered when an error occurs during ad loading or display.
- `on_open`: Triggered when the ad is opened.
- `on_close`: Triggered when the ad is closed.
- `on_impression`: Triggered when the ad is viewed by the user.
- `on_click`: Triggered when the user clicks on the ad.

## Methods

- `load()`: Load the interstitial ad. This is called automatically when the control is added to the page.
- `show()`: Show the loaded interstitial ad. Call this method in the `on_load` event handler.

## Platform Setup

### Android

Add the following to your `pyproject.toml`:

```toml
[tool.flet.android.meta_data]
"com.yandex.ads.app_id" = "your-yandex-app-id"
```

### iOS

Add the following to your `pyproject.toml`:

```toml
[tool.flet.ios.info]
YandexAdsAppId = "your-yandex-app-id"
```

## Test Ad Unit IDs

For testing purposes, use Yandex test ad unit IDs. Replace `R-M-XXXXXXXXXX-X` with actual test IDs from Yandex Ads documentation.

## See Also

- [Yandex MobileAds Flutter Documentation](https://ads.yandex.com/helpcenter/en/dev/flutter)
- [Flet Ads Documentation](https://docs.flet.dev/ads/)