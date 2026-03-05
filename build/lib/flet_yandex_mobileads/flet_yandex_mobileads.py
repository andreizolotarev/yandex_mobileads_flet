from typing import Optional, Callable
import flet as ft


@ft.control("yandex_mobileads_interstitial")
class InterstitialAd(ft.Control):
    """
    Yandex MobileAds Interstitial Ad.
    
    Interstitial ads are full-screen ads that cover the entire interface.
    They are displayed at natural transition points in the app.
    
    Example:
        ```python
        def show_interstitial():
            async def on_load(e):
                await iad.show()
            
            iad = InterstitialAd(
                unit_id="your-ad-unit-id",
                on_load=on_load,
                on_error=lambda e: print("Error:", e.data),
            )
            page.add(iad)
        ```
    """
    
    def __init__(
        self,
        unit_id: str,
        on_load: Optional[Callable] = None,
        on_error: Optional[Callable] = None,
        on_open: Optional[Callable] = None,
        on_close: Optional[Callable] = None,
        on_click: Optional[Callable] = None,
        on_impression: Optional[Callable] = None,
    ):
        super().__init__()
        self.unit_id = unit_id
        self.on_load = on_load
        self.on_error = on_error
        self.on_open = on_open
        self.on_close = on_close
        self.on_click = on_click
        self.on_impression = on_impression

    async def show(self):
        """Show the interstitial ad."""
        await self._call_method("show")

    async def load(self):
        """Load the interstitial ad."""
        await self._call_method("load")