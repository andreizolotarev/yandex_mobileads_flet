import 'package:flet/flet.dart';
import 'package:flutter/widgets.dart';

import 'flet_yandex_mobileads.dart';
import 'interstitial_ad.dart';

class Extension extends FletExtension {
  @override
  Widget? createWidget(Key? key, Control control) {
    switch (control.type) {
      case "yandex_mobileads_interstitial":
        return InterstitialAdControl(control: control);
      case "FletYandexMobileads":
        return FletYandexMobileadsControl(control: control);
      default:
        return null;
    }
  }
}
