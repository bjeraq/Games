# أكمل الآية: native app wrapper (Capacitor)

Wraps the web game in `../ayah-complete/` as an iOS and Android app. The game itself is not edited here.

- `npm run sync`: copies the game into `www/` (fonts bundled locally so it works offline, safe-area padding added), then `cap sync`.
- `npm run ios` / `npm run android`: sync, then open Xcode / Android Studio.
- `npm run assets`: regenerate icons and splash screens from `assets/`.
- `design/`: HTML sources for the icon, splash and Play feature graphic.
- `legal/privacy-policy.html`: privacy policy and support page.
- `STORE-GUIDE.md`: store listing text (Arabic) and the publishing checklist.

Needs Node.js 24+ (Capacitor 9). App id: `com.bjeraq.ayah`.
