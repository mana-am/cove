// React 19 interactive Web App with offline @mana-sdk/device and Cove SDK.
// Open this file in Cove and tap ▶ to launch it full-screen right away (no build step).
// May ask for: Nothing.

import React, { useEffect, useState } from 'react';
import cove from 'cove';
import { haptics } from '@mana-sdk/device';

export default function App() {
  const [count, setCount] = useState<number>(() => Number(localStorage.getItem('cove_demo_count') || '0'));
  const [accent, setAccent] = useState<string>(() => localStorage.getItem('cove_demo_accent') || '#007AFF');
  const [deviceModel, setDeviceModel] = useState<string>('');

  useEffect(() => {
    localStorage.setItem('cove_demo_count', String(count));
  }, [count]);

  useEffect(() => {
    localStorage.setItem('cove_demo_accent', accent);
  }, [accent]);

  useEffect(() => {
    cove.device.deviceInfo.getInfo().then((info: any) => {
      if (info && info.model) setDeviceModel(`${info.model} · iOS ${info.systemVersion || ''}`);
    }).catch(() => {});
  }, []);

  const step = async (delta: number) => {
    setCount((c) => Math.max(0, c + delta));
    try { await haptics.impact('light'); } catch {}
  };

  const pickAccent = async () => {
    const picked = await cove.ui.pickColor({ color: accent, supportsAlpha: false, title: 'Accent Color' });
    if (picked) setAccent(picked);
  };

  return (
    <main
      style={{
        minHeight: '100vh',
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        gap: 20,
        padding: 24,
        boxSizing: 'border-box',
        background: 'linear-gradient(160deg, #0b1020, #16203a)',
        color: '#fff',
        fontFamily: '-apple-system, BlinkMacSystemFont, sans-serif',
      }}
    >
      <div style={{ fontSize: 13, opacity: 0.7 }}>{deviceModel || 'Cove Web App'}</div>
      <div style={{ fontSize: 72, fontWeight: 700, fontVariantNumeric: 'tabular-nums' }}>{count}</div>
      <div style={{ display: 'flex', gap: 12 }}>
        <button
          onClick={() => step(-1)}
          style={{
            padding: '12px 24px', borderRadius: 999, border: '1px solid rgba(255,255,255,0.2)',
            background: 'rgba(255,255,255,0.1)', color: '#fff', fontSize: 18, fontWeight: 600,
          }}
        >
          -1
        </button>
        <button
          onClick={() => step(1)}
          style={{
            padding: '12px 28px', borderRadius: 999, border: 0,
            background: accent, color: '#fff', fontSize: 18, fontWeight: 600,
          }}
        >
          +1
        </button>
      </div>
      <div style={{ display: 'flex', gap: 10, marginTop: 8 }}>
        <button
          onClick={pickAccent}
          style={{
            padding: '10px 16px', borderRadius: 999, border: '1px solid rgba(255,255,255,0.2)',
            background: 'transparent', color: '#fff', fontSize: 14,
          }}
        >
          Theme Color
        </button>
        <button
          onClick={() => cove.finish({ count, accent })}
          style={{
            padding: '10px 16px', borderRadius: 999, border: '1px solid rgba(255,255,255,0.2)',
            background: 'transparent', color: '#fff', fontSize: 14,
          }}
        >
          Done
        </button>
      </div>
    </main>
  );
}
