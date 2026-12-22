# 构建交互式 Web 应用（React 19 与 TSX）

Cove 可让你直接在 iPhone 或 iPad 上将任意 HTML 页面或 React 19 `.tsx` / `.jsx` 组件变成全屏交互式应用——完全离线运行，零构建步骤，完整调用 Cove 原生设备 API 与 `@mana-sdk/*`，并支持一键固定到主屏幕、小组件、Siri、快捷指令与控制中心。

## 一键运行 React `.tsx`

在 Cove 中创建名为 `counter.tsx` 的文件，然后点击 **▶（运行）**：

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

当 `.tsx` 或 `.jsx` 文件导入了 `'react'`、`'react-dom'` 或客户端 `'@mana-sdk/*'` 包，并导出了 `default` 或 `App` 组件（且不是 `*.widget.tsx` 或测试文件）时，Cove 会自动通过 `ui.showWebApp` 全屏启动它。如果你希望改用普通 Node 运行该文件，可设置 `COVE_NO_AUTO_WEBAPP=1`。

## 多文件应用、CSS 导入与本地资源

你也可以从 Python、Node 或终端启动整个文件夹（包含 `index.html`、`App.tsx` 或 `index.tsx`）：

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

在 Cove Web 应用中：

- **安全的本地源（`http://127.0.0.1`）**：本地应用运行在 WebKit 安全上下文中，支持 `localStorage`、`IndexedDB`、`crypto.subtle`、`getUserMedia`，以及本地音视频文件的 HTTP `Range` 流式传输。
- **设备端 TypeScript 与 CSS 模块**：本地 `.tsx`、`.ts` 和 `.jsx` 文件会在设备端自动转译并按内容缓存，`import './style.css'` 会自动注入样式表。
- **离线 React 19 与 `@mana-sdk/*`**：`react`、`react-dom/client`、`cove` 以及客户端 `@mana-sdk/*` 包（`core`、`device`、`media`、`pim`、`extension`、`data`、`communication`、`filters`、`interaction`、`game`、`settings`、`components`）均已通过自动 import map 内置离线可用。

## 在界面背后叠加实时相机视觉与世界 AR

当 Web 应用启动 `vision.start({ preview: true })` 或 `media.arWorld.start({ preview: true })` 时，Cove 会将原生 60fps 相机或 ARKit 视图直接置于透明的 `WKWebView` *背后*。只需将根容器设为 `background: 'transparent'`，HTML/CSS 控件就能流畅地悬浮在实时画面之上：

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

## 支持自定义请求头与画中画的原生视频播放器

对于 HLS（`.m3u8`）、带自定义 HTTP 请求头（`Referer`、`User-Agent`、`Cookie`）的 MP4 流，或本地视频文件，调用 `media.video.play` 即可弹出原生的 iOS `AVPlayerViewController`，支持倍速播放、隔空播放与画中画：

```js
import { media } from 'cove';

await media.video.play({
  url: 'https://example.com/stream.m3u8',
  title: 'Episode 1',
  headers: { Referer: 'https://example.com/' },
  allowsPictureInPicture: true,
});
```

## 将应用固定到主屏幕、小组件、Siri 与控制中心

在 Cove 中运行的每个本地 Web 应用，在关闭按钮旁都会显示一个**添加到手机**按钮（脚本也可以通过 `ui.showAddToPhone` 直接打开）。在同一个弹窗中，你可以：

1. **小组件**：将一键启动卡片固定到 **Cove Script** 主屏幕或锁定屏幕小组件。
2. **主屏幕图标**：推荐方式——在“快捷指令”中通过 **Open Cove App** 快捷指令 › **添加到主屏幕**添加图标，即可零 Safari 跳转秒开离线启动（重启设备后同样有效）；或者在 Safari 中打开轻量的静态 `coveide.app/clip/` 跳转页，再点击**分享 › 添加到主屏幕**（不会上传任何代码或数据）。
3. **Siri、快捷指令、操作按钮与控制中心**：固定后的应用会立即出现在 Siri（“嘿 Siri，在 Cove 中打开 Counter”）、快捷指令（**Open Cove App**）、iPhone 操作按钮、轻点背面以及 iOS 18 及以上版本的控制中心（**Cove App** 控件）中。

你可以随时在同一弹窗的**管理已固定的应用**中查看或取消固定应用。直达链接使用 `cove://app?path=MyApp/App.tsx`，会直接全屏打开 Web 应用，而不会先显示终端。
