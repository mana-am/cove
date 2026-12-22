// Live 60fps camera & Vision effects underneath a transparent React Web App HUD.
// Open this file in Cove and tap ▶ to launch full-screen.
// May ask for: Camera.

import React, { useEffect, useState } from 'react';
import cove from 'cove';

const EFFECTS = ['none', 'comic', 'monochrome', 'bloom', 'pixellate'] as const;

export default function App() {
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [effect, setEffect] = useState<string>('none');
  const [hands, setHands] = useState<number>(0);
  const [status, setStatus] = useState<string>('Starting camera...');

  useEffect(() => {
    let activeId: string | null = null;
    const unsub = cove.on('vision.frame', (frame: any) => {
      if (frame && Array.isArray(frame.hands)) setHands(frame.hands.length);
    });

    (async () => {
      try {
        const res = await cove.vision.start({
          camera: 'front',
          detectors: ['hand'],
          preview: true,
        });
        activeId = res?.id ?? null;
        setSessionId(activeId);
        setStatus('Live Vision Active');
      } catch (err: any) {
        setStatus(err?.message || 'Camera unavailable on this device');
      }
    })();

    return () => {
      unsub();
      if (activeId) {
        cove.vision.stop({ id: activeId }).catch(() => {});
      }
    };
  }, []);

  const pickEffect = async (next: string) => {
    setEffect(next);
    if (!sessionId) return;
    const effects = next === 'none' ? [] : [{ type: next, intensity: 0.8 }];
    await cove.vision.setEffects({ id: sessionId, effects }).catch(() => {});
  };

  return (
    <div
      style={{
        minHeight: '100vh',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'space-between',
        padding: '20px 16px 36px',
        boxSizing: 'border-box',
        background: 'transparent',
        color: '#fff',
        fontFamily: '-apple-system, BlinkMacSystemFont, sans-serif',
      }}
    >
      <div
        style={{
          alignSelf: 'flex-start',
          padding: '8px 14px',
          borderRadius: 999,
          background: 'rgba(0,0,0,0.45)',
          backdropFilter: 'blur(12px)',
          fontSize: 13,
          fontWeight: 600,
        }}
      >
        {status} {sessionId ? `· Hands: ${hands}` : ''}
      </div>

      <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', justifyContent: 'center' }}>
        {EFFECTS.map((name) => (
          <button
            key={name}
            onClick={() => pickEffect(name)}
            style={{
              padding: '10px 16px',
              borderRadius: 999,
              border: '1px solid rgba(255,255,255,0.25)',
              background: effect === name ? '#007AFF' : 'rgba(0,0,0,0.45)',
              color: '#fff',
              fontSize: 14,
              fontWeight: 600,
              textTransform: 'capitalize',
            }}
          >
            {name}
          </button>
        ))}
      </div>
    </div>
  );
}
