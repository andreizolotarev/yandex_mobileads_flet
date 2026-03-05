import 'package:flet/flet.dart';
import 'package:flutter/material.dart';
import 'package:yandex_mobileads/yandex_mobileads.dart';

class InterstitialAdControl extends StatefulWidget {
  final Control control;

  const InterstitialAdControl({
    super.key,
    required this.control,
  });

  @override
  State<InterstitialAdControl> createState() => _InterstitialAdControlState();
}

class _InterstitialAdControlState extends State<InterstitialAdControl> {
  InterstitialAd? _interstitialAd;
  bool _isLoaded = false;

  @override
  void initState() {
    super.initState();
    widget.control.addInvokeMethodListener(_invokeMethod);
    // Auto-load the ad when control is created
    _load();
  }

  @override
  void dispose() {
    widget.control.removeInvokeMethodListener(_invokeMethod);
    super.dispose();
  }

  Future<dynamic> _invokeMethod(String name, dynamic args) async {
    switch (name) {
      case "load":
        await _load();
        return null;
      case "show":
        await _show();
        return null;
      default:
        throw Exception("Unknown method: $name");
    }
  }

  Future<void> _load() async {
    final unitId = widget.control.getString("unit_id", "");
    
    if (unitId == null || unitId.isEmpty) {
      widget.control.triggerEvent("error", "unit_id is required");
      return;
    }

    try {
      final loader = await InterstitialAdLoader.create(
        onAdLoaded: (ad) {
          setState(() {
            _interstitialAd = ad;
            _isLoaded = true;
          });
          // Set up ad event listeners
          ad.setAdEventListener(
            eventListener: InterstitialAdEventListener(
              onAdShown: () {
                widget.control.triggerEvent("open");
              },
              onAdDismissed: () {
                setState(() {
                  _isLoaded = false;
                });
                widget.control.triggerEvent("close");
              },
              onAdClicked: () {
                widget.control.triggerEvent("click");
              },
              onAdImpression: (impressionData) {
                widget.control.triggerEvent("impression");
              },
              onAdFailedToShow: (error) {
                widget.control.triggerEvent("error", error.toString());
              },
            ),
          );
          widget.control.triggerEvent("load");
        },
        onAdFailedToLoad: (error) {
          widget.control.triggerEvent("error", error.toString());
        },
      );

      await loader.loadAd(
        adRequestConfiguration: AdRequestConfiguration(adUnitId: unitId),
      );
    } catch (e) {
      widget.control.triggerEvent("error", e.toString());
    }
  }

  Future<void> _show() async {
    if (_interstitialAd != null && _isLoaded) {
      await _interstitialAd!.show();
    } else {
      widget.control.triggerEvent("error", "Ad is not loaded");
    }
  }

  @override
  Widget build(BuildContext context) {
    // InterstitialAd is not a visual control, return empty container
    return const SizedBox.shrink();
  }
}
