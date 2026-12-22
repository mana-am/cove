# Build interactive Web Apps (React 19 & TSX)

Cove lets you turn any HTML page or React 19 `.tsx` / `.jsx` component into a full-screen interactive app right on your iPhone or iPad—completely offline, with zero build step, full access to Cove's native device APIs and `@mana-sdk/*`, and one-tap pinning to your Home Screen, Widgets, Siri, Shortcuts, and Control Center.

## One-tap Run for React `.tsx`

Create a file called `counter.tsx` in Cove and press **▶ (Run)**:

```tsx
import React, { useState } from 'react';
import cove from 'cove';
import { haptics } from '@mana-sdk/device';

export default function App() {
  const [count, setCount] = useState(0);
  return (
    <main style={{ padding: 24, fontFamily: '-apple-system, sans-serif' }}>
      <h1>Counter: {count}</h1>
      <button
        onClick={() => {
          setCount((c) => c + 1);
          haptics.impact('light');
        }}
      >
        +1
      </button>
    </main>
  );
}
```

When a `.tsx` or `.jsx` file imports `'react'`, `'react-dom'`, or a client `'@mana-sdk/*'` package and exports a `default` or `App` component (and is not a `*.widget.tsx` or test file), Cove launches it full-screen automatically via `ui.showWebApp`. Set `COVE_NO_AUTO_WEBAPP=1` if you ever want to run the file in plain Node instead.

## Multi-file apps, CSS imports and local assets

You can also launch a whole folder (containing `index.html`, `App.tsx`, or `index.tsx`) from Python, Node, or the terminal:

```js
import { ui } from 'cove';

await ui.showWebApp({ path: 'my-app', title: 'My App' });
```

```python
import cove

cove.ui.show_web_app(path="my-app", title="My App")
```

```sh
cove call ui.showWebApp '{"path":"my-app","title":"My App"}'
```

Inside a Cove Web App:

- **Secure local origin (`http://127.0.0.1`)**: local apps run in a WebKit Secure Context, unlocking `localStorage`, `IndexedDB`, `crypto.subtle`, `getUserMedia`, and HTTP `Range` streaming for local audio and video files.
- **On-device TypeScript & CSS modules**: local `.tsx`, `.ts`, and `.jsx` files are transpiled automatically on the device with content caching, and `import './style.css'` injects stylesheets automatically.
- **Offline React 19 & `@mana-sdk/*`**: `react`, `react-dom/client`, `cove`, and client `@mana-sdk/*` packages (`core`, `device`, `media`, `pim`, `extension`, `data`, `communication`, `filters`, `interaction`, `game`, `settings`, `components`) are bundled offline via an automatic import map.

## Live camera Vision & World AR behind your UI

When a Web App starts `vision.start({ preview: true })` or `media.arWorld.start({ preview: true })`, Cove places the native 60fps camera or ARKit view directly *behind* a transparent `WKWebView`. Set `background: 'transparent'` on your root container so HTML/CSS controls float smoothly over the live feed:

```tsx
import React, { useEffect, useState } from 'react';
import cove from 'cove';

export default function App() {
  const [hands, setHands] = useState(0);

  useEffect(() => {
    let id = '';
    const off = cove.on('vision.frame', (frame: any) => {
      if (Array.isArray(frame?.hands)) setHands(frame.hands.length);
    });
    cove.vision.start({ camera: 'front', detectors: ['hand'], preview: true }).then((res: any) => {
      id = res?.id || '';
    });
    return () => {
      off();
      if (id) cove.vision.stop({ id });
    };
  }, []);

  return (
    <div style={{ minHeight: '100vh', background: 'transparent', padding: 24, color: '#fff' }}>
      Hands detected: {hands}
    </div>
  );
}
```

## Native video player with custom headers & Picture-in-Picture

For HLS (`.m3u8`), MP4 streams with custom HTTP headers (`Referer`, `User-Agent`, `Cookie`), or local video files, call `media.video.play` to present the native iOS `AVPlayerViewController` with playback speed, AirPlay, and Picture-in-Picture:

```js
import { media } from 'cove';

await media.video.play({
  url: 'https://example.com/stream.m3u8',
  title: 'Episode 1',
  headers: { Referer: 'https://example.com/' },
  allowsPictureInPicture: true,
});
```

## Pin your app to the Home Screen, Widget, Siri & Control Center

Every local Web App running in Cove shows an **Add to Phone** button next to the Close button (and scripts can open it directly with `ui.showAddToPhone`). From one sheet you can:

1. **Widget**: pin a one-tap launcher card to the **Cove Script** Home Screen or Lock Screen widget.
2. **Home Screen icon**: recommended—add an **Open Cove App** shortcut via Shortcuts › **Add to Home Screen** for instant offline launching with zero Safari redirect (even after restarting your device); or open the lightweight static `coveide.app/clip/` redirect page in Safari and tap **Share › Add to Home Screen** (no code or data is uploaded).
3. **Siri, Shortcuts, Action Button & Control Center**: your pinned app appears immediately in Siri ("Hey Siri, open Counter in Cove"), Shortcuts (**Open Cove App**), the iPhone Action Button, Back Tap, and iOS 18+ Control Center (**Cove App** control).

You can inspect or unpin apps anytime from **Manage Pinned Apps** inside the same sheet. Direct links use `cove://app?path=MyApp/App.tsx`, opening the Web App full-screen without showing a terminal first.
