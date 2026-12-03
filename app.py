import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EquilibraX — Laboratorio Algebraico",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"], .main, section.main {
            background-color: #060913 !important;
            background: #060913 !important;
            margin: 0 !important;
            padding: 0 !important;
            overflow: hidden !important;
            height: 100dvh !important;
            width: 100vw !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            height: 100dvh !important;
            background-color: #060913 !important;
        }
        [data-testid="stVerticalBlock"], [data-testid="stElementContainer"], .element-container,
        [data-testid="stCustomComponentV1"], [data-testid="stIFrame"] {
            padding: 0 !important;
            margin: 0 !important;
            gap: 0 !important;
            height: 100dvh !important;
            width: 100vw !important;
            background-color: #060913 !important;
        }
        header[data-testid="stHeader"],
        footer,
        #MainMenu,
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"],
        [data-testid="stSidebar"],
        [data-testid="collapsedControl"] {
            display: none !important;
            visibility: hidden !important;
            height: 0 !important;
        }
        [data-testid="stIFrame"] iframe, iframe {
            width: 100vw !important;
            height: 100dvh !important;
            min-height: 100dvh !important;
            border: none !important;
            display: block !important;
            background-color: #060913 !important;
        }
    </style>
""",
    unsafe_allow_html=True,
)

html_code = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#060913">
<title>EquilibraX — Balanza Algebraica</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800;900&family=JetBrains+Mono:wght@600;700;800&display=swap');

  :root {
    --bg-deep: #060913;
    --bg-panel: rgba(13, 19, 34, 0.94);
    --bg-card: rgba(23, 33, 56, 0.85);
    --border-subtle: rgba(148, 163, 184, 0.2);
    --accent-cyan: #38bdf8;
    --accent-gold: #fbbf24;
    --accent-emerald: #10b981;
    --accent-rose: #f43f5e;
    --text-main: #f8fafc;
    --text-muted: #94a3b8;
  }

  * {
    box-sizing: border-box;
    -webkit-tap-highlight-color: transparent;
    font-family: 'Outfit', system-ui, -apple-system, sans-serif;
  }

  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100dvh;
    background-color: #060913;
    background: radial-gradient(circle at 50% 18%, #131e38 0%, #060913 78%);
    color: var(--text-main);
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }

  .bg-grid {
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(to right, rgba(56, 189, 248, 0.035) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(56, 189, 248, 0.035) 1px, transparent 1px);
    background-size: 44px 44px;
    pointer-events: none;
    z-index: 0;
  }

  #splash-screen {
    position: fixed;
    inset: 0;
    background: radial-gradient(circle at 50% 30%, #162342 0%, #050811 85%);
    z-index: 200;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 20px;
    overflow-y: auto;
    transition: opacity 0.28s ease, transform 0.28s ease;
  }
  #splash-screen.hidden {
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transform: scale(1.03);
  }

  .app-logo-badge {
    width: 78px;
    height: 78px;
    border-radius: 22px;
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2.6rem;
    box-shadow: 0 18px 40px rgba(245, 158, 11, 0.35), inset 0 2px 4px rgba(255,255,255,0.5);
    margin-bottom: 12px;
    flex-shrink: 0;
  }

  .app-title {
    font-size: 2.3rem;
    font-weight: 900;
    letter-spacing: -0.5px;
    margin: 0;
    background: linear-gradient(90deg, #ffffff 0%, #93c5fd 50%, #fbbf24 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  .app-subtitle {
    color: var(--text-muted);
    font-size: 0.94rem;
    margin: 6px 0 20px 0;
    text-align: center;
    max-width: 480px;
    line-height: 1.4;
  }

  .mode-cards {
    display: grid;
    grid-template-columns: repeat(3, minmax(180px, 225px));
    gap: 14px;
    width: 100%;
    max-width: 720px;
    justify-content: center;
  }
  .mode-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: 18px;
    padding: 18px 14px;
    text-align: center;
    cursor: pointer;
    transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
  }
  .mode-card:hover, .mode-card:active {
    transform: translateY(-3px);
    border-color: var(--accent-cyan);
    box-shadow: 0 14px 30px rgba(56, 189, 248, 0.22);
  }
  .mode-card .icon { font-size: 2rem; margin-bottom: 8px; }
  .mode-card h3 { margin: 0 0 5px 0; font-size: 1.02rem; font-weight: 800; color: #fff; }
  .mode-card p { margin: 0; font-size: 0.78rem; color: var(--text-muted); line-height: 1.35; }

  /* Modal Constructor de Ecuación Propia en Pantalla */
  .custom-modal {
    position: fixed;
    inset: 0;
    background: rgba(5, 8, 17, 0.85);
    backdrop-filter: blur(8px);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 250;
    padding: 16px;
  }
  .custom-card {
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1px solid rgba(56, 189, 248, 0.45);
    border-radius: 22px;
    padding: 22px;
    width: 440px;
    max-width: 100%;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.7);
  }
  .custom-tabs {
    display: flex;
    gap: 8px;
    margin-bottom: 16px;
    background: rgba(15, 23, 42, 0.8);
    padding: 4px;
    border-radius: 12px;
    border: 1px solid #1e293b;
  }
  .custom-tab {
    flex: 1;
    padding: 8px;
    border-radius: 9px;
    font-size: 0.8rem;
    font-weight: 700;
    border: none;
    background: transparent;
    color: var(--text-muted);
    cursor: pointer;
  }
  .custom-tab.active {
    background: linear-gradient(135deg, #2563eb, #3b82f6);
    color: #ffffff;
  }
  .custom-input-text {
    width: 100%;
    background: #060913;
    border: 2px solid #334155;
    border-radius: 12px;
    padding: 12px 14px;
    color: #fff;
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.3rem;
    font-weight: 800;
    text-align: center;
    outline: none;
    transition: border-color 0.2s;
  }
  .custom-input-text:focus {
    border-color: var(--accent-cyan);
  }
  .stepper-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }
  .stepper-side {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid #1e293b;
    border-radius: 14px;
    padding: 10px;
    text-align: center;
  }
  .stepper-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #060913;
    border-radius: 10px;
    padding: 5px 8px;
    margin-top: 8px;
    border: 1px solid #1e293b;
  }
  .stepper-btn {
    width: 30px;
    height: 30px;
    padding: 0;
    border-radius: 8px;
    font-size: 1.1rem;
    font-weight: 900;
  }
  .stepper-val {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.95rem;
    font-weight: 800;
    color: #fff;
  }
  .custom-preview-box {
    margin: 14px 0;
    padding: 10px;
    border-radius: 12px;
    background: rgba(6, 9, 19, 0.9);
    border: 1px solid rgba(56, 189, 248, 0.3);
    text-align: center;
  }
  .custom-preview-eq {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.25rem;
    font-weight: 800;
    color: #38bdf8;
  }
  .custom-preview-status {
    font-size: 0.78rem;
    margin-top: 4px;
    font-weight: 700;
  }

  /* Barra Superior HUD */
  .hud-top {
    position: relative;
    z-index: 40;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 16px;
    padding-top: max(8px, env(safe-area-inset-top));
    background: var(--bg-panel);
    border-bottom: 1px solid var(--border-subtle);
    gap: 10px;
    flex-shrink: 0;
  }

  .player-profile { display: flex; align-items: center; gap: 8px; }
  .level-badge {
    background: linear-gradient(135deg, #2563eb, #4f46e5);
    border: 1px solid #818cf8;
    border-radius: 10px;
    padding: 4px 9px;
    font-weight: 800;
    font-size: 0.78rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    line-height: 1.05;
  }
  .xp-box { display: flex; flex-direction: column; gap: 3px; min-width: 96px; }
  .xp-labels { display: flex; justify-content: space-between; font-size: 0.68rem; font-weight: 700; color: var(--text-muted); }
  .xp-bar-bg { width: 100%; height: 6px; background: #1e293b; border-radius: 999px; overflow: hidden; }
  .xp-bar-fill { height: 100%; width: 20%; background: linear-gradient(90deg, #38bdf8, #fbbf24); border-radius: 999px; transition: width 0.35s ease; }

  .streak-pill {
    background: rgba(245, 158, 11, 0.14);
    border: 1px solid rgba(251, 191, 36, 0.35);
    color: #fbbf24;
    padding: 5px 9px;
    border-radius: 9px;
    font-size: 0.78rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
    display: inline-flex;
    align-items: center;
    gap: 3px;
  }
  .ach-pill {
    background: rgba(251, 191, 36, 0.12);
    border: 1px solid rgba(251, 191, 36, 0.4);
    color: #fde047;
    padding: 5px 9px;
    border-radius: 9px;
    font-size: 0.78rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
  }

  .toolbar { display: flex; align-items: center; gap: 6px; }
  button {
    background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
    color: #e2e8f0;
    border: 1px solid #334155;
    padding: 7px 10px;
    border-radius: 10px;
    cursor: pointer;
    font-weight: 700;
    font-size: 0.78rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
    transition: all 0.14s ease;
    white-space: nowrap;
  }
  button:hover:not(:disabled), button:active:not(:disabled) { border-color: var(--accent-cyan); color: #ffffff; }
  button:disabled { opacity: 0.32; cursor: not-allowed; }
  .btn-mirror { background: linear-gradient(135deg, #6d28d9 0%, #7c3aed 100%); border-color: #a78bfa; color: #fff; }
  .btn-divide { background: linear-gradient(135deg, #059669 0%, #10b981 100%); border-color: #34d399; color: #fff; }
  .btn-hint { background: linear-gradient(135deg, #b45309 0%, #d97706 100%); border-color: #fbbf24; color: #fff; }
  .btn-primary { background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%); border-color: #60a5fa; color: #fff; }
  .btn-edit { background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%); border-color: #38bdf8; color: #fff; }
  #btn-notebook-toggle { display: none; }

  .main-arena { position: relative; flex: 1; display: flex; width: 100%; overflow: hidden; z-index: 5; }
  .stage { position: relative; flex: 1; height: 100%; overflow: hidden; }

  /* Línea divisoria central y ecuación centrada exactamente sobre ella */
  .portal-line {
    position: absolute;
    top: 46px;
    bottom: 12px;
    left: 50%;
    width: 2px;
    transform: translateX(-50%);
    background: linear-gradient(180deg, rgba(56, 189, 248, 0.7) 0%, rgba(56, 189, 248, 0.4) 55%, transparent 100%);
    pointer-events: none;
    z-index: 8;
  }
  .portal-line.active {
    width: 5px;
    background: linear-gradient(180deg, #fbbf24 0%, #fbbf24 60%, transparent 100%);
    box-shadow: 0 0 28px rgba(251, 191, 36, 0.95);
  }

  /* Ecuación en el medio de la pantalla con el '=' alineado a la línea divisoria (50%) */
  .eq-board-center {
    position: absolute;
    top: 12px;
    left: 50%;
    transform: translateX(-50%);
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    background: rgba(6, 9, 19, 0.95);
    padding: 7px 22px;
    border-radius: 15px;
    border: 1.5px solid rgba(56, 189, 248, 0.48);
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.6), 0 0 18px rgba(56, 189, 248, 0.15);
    z-index: 22;
    pointer-events: none;
    min-width: 300px;
  }
  .eq-term-left {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.65rem;
    font-weight: 800;
    color: #ffffff;
    text-align: right;
    padding-right: 14px;
    white-space: nowrap;
  }
  .eq-operator {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.85rem;
    font-weight: 900;
    width: 32px;
    text-align: center;
    line-height: 1;
  }
  .eq-term-right {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.65rem;
    font-weight: 800;
    color: #ffffff;
    text-align: left;
    padding-left: 14px;
    white-space: nowrap;
  }
  .op-eq { color: #34d399; }
  .op-neq { color: #fb7185; }

  .portal-pill {
    position: absolute;
    top: 64px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(13, 19, 34, 0.92);
    border: 1px solid rgba(56, 189, 248, 0.35);
    color: #7dd3fc;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    white-space: nowrap;
    pointer-events: none;
    z-index: 12;
  }
  .portal-pill.flipping {
    background: #d97706;
    border-color: #fef08a;
    color: #ffffff;
    transform: translateX(-50%) scale(1.08);
  }

  .floating-toast {
    position: absolute;
    top: 98px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(15, 23, 42, 0.96);
    border: 1px solid rgba(56, 189, 248, 0.45);
    color: #f8fafc;
    padding: 7px 16px;
    border-radius: 12px;
    font-size: 0.84rem;
    font-weight: 700;
    pointer-events: none;
    opacity: 0;
    transition: opacity 0.25s ease, transform 0.25s ease;
    z-index: 35;
    max-width: 92%;
    text-align: center;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
  }
  .floating-toast.show { opacity: 1; transform: translate(-50%, 4px); }
  .floating-toast.lesson {
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.97) 0%, rgba(15, 23, 42, 0.97) 100%);
    border: 2px solid #34d399;
    font-size: 0.95rem;
    padding: 10px 20px;
    box-shadow: 0 14px 32px rgba(16, 185, 129, 0.35);
  }

  #drag-ghost { position: fixed; pointer-events: none; z-index: 9999; display: none; transform: translate(-50%, -50%); }
  .ghost-label {
    position: absolute; top: -32px; left: 50%; transform: translateX(-50%);
    background: #fbbf24; color: #090d16; font-size: 0.68rem; font-weight: 900;
    padding: 2px 8px; border-radius: 6px; white-space: nowrap;
  }

  .pan-zone {
    position: absolute;
    width: 320px;
    min-height: 175px;
    border-radius: 16px 16px 6px 6px;
    border: 2px dashed rgba(148, 163, 184, 0.24);
    background: linear-gradient(180deg, rgba(30, 41, 59, 0.18) 0%, rgba(13, 19, 34, 0.72) 100%);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    align-items: center;
    padding: 10px 10px 12px 10px;
    transform: translate(-50%, -100%);
    z-index: 15;
  }
  .pan-zone.drag-over { border-color: var(--accent-cyan); background: rgba(56, 189, 248, 0.16); }

  .pan-balloons {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: flex-start;
    gap: 10px;
    min-height: 52px;
    padding-bottom: 6px;
  }

  .pan-weights {
    width: 100%;
    display: flex;
    flex-wrap: wrap-reverse;
    align-content: flex-start;
    justify-content: center;
    gap: 6px;
  }

  .pan-plate {
    position: absolute; bottom: -12px; left: -10px; right: -10px; height: 12px;
    background: linear-gradient(180deg, #cbd5e1 0%, #64748b 50%, #1e293b 100%);
    border-radius: 4px 4px 12px 12px;
  }
  .pan-caption {
    position: absolute; bottom: -29px; font-size: 0.64rem; font-weight: 800;
    letter-spacing: 1px; color: #64748b; text-transform: uppercase; white-space: nowrap;
  }

  .box {
    width: 42px;
    height: 42px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 1.05rem;
    cursor: grab;
    position: relative;
    touch-action: none;
    user-select: none;
    -webkit-user-select: none;
    transition: transform 0.14s ease, box-shadow 0.14s ease;
  }
  .box:hover { transform: translateY(-3px) scale(1.07); z-index: 30; }
  .box.hint-glow { animation: pulseHint 0.9s infinite alternate; }
  @keyframes pulseHint {
    from { box-shadow: 0 0 4px #fbbf24; transform: scale(1); }
    to { box-shadow: 0 0 24px #fbbf24, 0 0 0 3px #fef08a; transform: scale(1.1); }
  }

  .box-x {
    width: 52px; height: 48px;
    background: linear-gradient(145deg, #fde047 0%, #eab308 55%, #ca8a04 100%);
    color: #1e1b04; border: 1px solid #fef08a;
    font-family: 'JetBrains Mono', monospace; font-style: italic; font-size: 1.38rem;
    box-shadow: 0 4px 10px rgba(0,0,0,0.4);
  }
  .box-pos {
    background: linear-gradient(145deg, #60a5fa 0%, #2563eb 60%, #1d4ed8 100%);
    color: #ffffff; border: 1px solid #93c5fd;
    box-shadow: 0 4px 10px rgba(0,0,0,0.4);
  }

  @keyframes balloonFloat {
    0%, 100% { transform: translateY(0px) rotate(-2deg); }
    50% { transform: translateY(-5px) rotate(2deg); }
  }

  .box-neg {
    width: 42px;
    height: 46px;
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #fda4af 0%, #f43f5e 52%, #9f1239 100%);
    color: #ffffff;
    border: 1.5px solid #fecdd3;
    box-shadow: 0 -4px 14px rgba(244, 63, 94, 0.45), inset -3px -4px 8px rgba(0,0,0,0.28);
    animation: balloonFloat 2.4s ease-in-out infinite;
    margin-bottom: 10px;
  }
  .box-neg::before {
    content: "";
    position: absolute;
    bottom: -5px;
    left: 50%;
    transform: translateX(-50%);
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-bottom: 5px solid #e11d48;
  }
  .box-neg::after {
    content: "";
    position: absolute;
    bottom: -14px;
    left: 50%;
    width: 1.5px;
    height: 10px;
    background: rgba(253, 164, 175, 0.75);
    transform: translateX(-50%);
  }

  .box-nx {
    width: 50px;
    height: 52px;
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #fed7aa 0%, #f97316 52%, #9a3412 100%);
    color: #ffffff;
    border: 1.5px solid #ffedd5;
    font-family: 'JetBrains Mono', monospace;
    font-style: italic;
    font-size: 1.24rem;
    box-shadow: 0 -4px 16px rgba(249, 115, 22, 0.5), inset -3px -4px 8px rgba(0,0,0,0.28);
    animation: balloonFloat 2.2s ease-in-out infinite;
    margin-bottom: 10px;
  }
  .box-nx::before {
    content: "";
    position: absolute;
    bottom: -5px;
    left: 50%;
    transform: translateX(-50%);
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-bottom: 5px solid #ea580c;
  }
  .box-nx::after {
    content: "";
    position: absolute;
    bottom: -14px;
    left: 50%;
    width: 1.5px;
    height: 10px;
    background: rgba(254, 215, 170, 0.8);
    transform: translateX(-50%);
  }

  .box-neg:hover, .box-nx:hover {
    animation: none;
    transform: translateY(-6px) scale(1.08);
  }

  @keyframes vanish {
    0% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.25); opacity: 0.8; }
    100% { transform: scale(0) rotate(-18deg); opacity: 0; }
  }
  .annihilating { animation: vanish 0.34s forwards ease-out !important; pointer-events: none; }

  .notebook-panel {
    width: 265px;
    background: rgba(10, 15, 28, 0.94);
    border-left: 1px solid var(--border-subtle);
    display: flex;
    flex-direction: column;
    z-index: 25;
    transition: transform 0.25s ease;
  }
  .notebook-header {
    padding: 12px 14px; font-size: 0.76rem; font-weight: 800; color: var(--text-muted);
    text-transform: uppercase; letter-spacing: 0.8px; border-bottom: 1px solid var(--border-subtle);
    display: flex; justify-content: space-between; align-items: center;
  }
  .notebook-list { flex: 1; overflow-y: auto; padding: 10px; display: flex; flex-direction: column; gap: 7px; }
  .log-item { background: rgba(30, 41, 59, 0.5); border: 1px solid rgba(148, 163, 184, 0.14); border-radius: 10px; padding: 7px 11px; }
  .log-item.active { border-color: rgba(56, 189, 248, 0.5); background: rgba(30, 41, 59, 0.88); }
  .log-item.warn { border-color: rgba(251, 113, 133, 0.45); background: rgba(136, 19, 55, 0.2); }
  .log-meta { font-size: 0.7rem; color: var(--text-muted); margin-bottom: 2px; font-weight: 600; line-height: 1.3; }
  .log-math { font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; font-weight: 800; color: #fff; }

  .dock-bar {
    position: relative; z-index: 30; min-height: 96px; padding: 8px 16px;
    padding-bottom: max(8px, env(safe-area-inset-bottom));
    background: var(--bg-panel); border-top: 1px solid var(--border-subtle);
    display: flex; justify-content: center; align-items: center; gap: 16px; flex-shrink: 0;
  }
  .tray-spawners {
    display: flex; align-items: center; gap: 14px; background: rgba(30, 41, 59, 0.68);
    padding: 7px 16px; border-radius: 14px; border: 1px solid var(--border-subtle);
  }
  .tray-info { font-size: 0.74rem; color: var(--text-muted); max-width: 145px; line-height: 1.25; }
  .tray-slot { display: flex; flex-direction: column; align-items: center; gap: 2px; }
  .tray-slot span { font-size: 0.65rem; font-weight: 800; color: var(--text-muted); }
  .tray-slot .box-neg, .tray-slot .box-nx { animation: none; margin-bottom: 6px; width: 38px; height: 40px; }

  .trash-bin {
    width: 195px; height: 68px; border: 2px dashed rgba(148, 163, 184, 0.34);
    border-radius: 14px; background: rgba(15, 23, 42, 0.6); display: flex;
    align-items: center; justify-content: center; gap: 8px; color: var(--text-muted);
    font-weight: 700; font-size: 0.78rem;
  }
  .trash-bin.drag-over { border-color: var(--accent-rose); background: rgba(244, 63, 94, 0.18); color: #fda4af; }

  .victory-overlay {
    position: absolute; inset: 0; background: rgba(6, 9, 19, 0.72);
    display: none; align-items: center; justify-content: center; z-index: 100; padding: 16px;
  }
  .victory-modal {
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1px solid rgba(52, 211, 153, 0.5); border-radius: 22px;
    padding: 24px 28px; text-align: center; max-width: 380px; width: 100%;
  }
  .stars-row { font-size: 2.2rem; letter-spacing: 5px; margin-bottom: 8px; }
  .victory-sol { font-family: 'JetBrains Mono', monospace; font-size: 1.8rem; font-weight: 900; color: #34d399; margin: 4px 0 8px 0; }
  .victory-stats { display: flex; justify-content: center; gap: 16px; margin: 12px 0 18px 0; font-size: 0.84rem; color: var(--text-muted); }
  .victory-stats span strong { color: #fbbf24; }
  .btn-continue {
    width: 100%; justify-content: center; padding: 12px 18px; font-size: 0.98rem;
    border-radius: 14px; background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    border-color: #6ee7b7; color: #ffffff;
  }

  .achievements-modal {
    position: fixed; inset: 0; background: rgba(6, 9, 19, 0.8);
    display: none; align-items: center; justify-content: center; z-index: 150; padding: 16px;
  }
  .ach-card { background: #0f172a; border: 1px solid #334155; border-radius: 20px; padding: 20px; width: 420px; max-width: 100%; }
  .ach-item {
    display: flex; align-items: center; gap: 12px; padding: 9px; border-radius: 12px;
    background: rgba(30, 41, 59, 0.45); margin-bottom: 8px; opacity: 0.45;
  }
  .ach-item.unlocked { opacity: 1; border: 1px solid rgba(251, 191, 36, 0.45); background: rgba(245, 158, 11, 0.1); }

  #fx-canvas { position: absolute; inset: 0; pointer-events: none; z-index: 45; }

  @media (max-width: 900px) {
    .mode-cards { grid-template-columns: 1fr; max-width: 360px; gap: 10px; }
    .mode-card { display: flex; align-items: center; text-align: left; gap: 14px; padding: 13px 16px; }
    .mode-card .icon { font-size: 1.8rem; margin-bottom: 0; }
    .app-logo-badge { width: 66px; height: 66px; font-size: 2.2rem; margin-bottom: 10px; }
    .app-title { font-size: 1.95rem; }
    .app-subtitle { font-size: 0.86rem; margin-bottom: 16px; }

    .hud-top { flex-wrap: wrap; padding: 6px 10px; gap: 6px; }
    .player-profile { order: 1; width: 100%; justify-content: space-between; gap: 6px; }
    .xp-box { flex: 1; min-width: 72px; }
    .toolbar { order: 2; width: 100%; justify-content: space-between; overflow-x: auto; padding-top: 2px; }
    .toolbar button { padding: 6px 8px; font-size: 0.74rem; flex: 1; }
    .btn-text-hide { display: none; }
    #btn-notebook-toggle { display: flex; }

    .eq-board-center {
      top: 8px;
      padding: 5px 14px;
      min-width: 240px;
    }
    .eq-term-left { font-size: 1.25rem; padding-right: 10px; }
    .eq-operator { font-size: 1.45rem; width: 26px; }
    .eq-term-right { font-size: 1.25rem; padding-left: 10px; }
    .portal-pill { top: 52px; font-size: 0.65rem; padding: 3px 10px; }
    .floating-toast { top: 82px; font-size: 0.78rem; }

    .notebook-panel {
      position: fixed; top: 0; right: 0; bottom: 0; width: 270px; max-width: 82vw;
      transform: translateX(100%); z-index: 120;
    }
    .notebook-panel.open { transform: translateX(0); }

    .pan-zone { min-height: 140px; padding: 8px 6px 10px 6px; }
    .box { width: 34px; height: 34px; font-size: 0.9rem; border-radius: 8px; }
    .box-x { width: 40px; height: 38px; font-size: 1.1rem; }
    .box-neg { width: 34px; height: 37px; border-radius: 50%; margin-bottom: 8px; }
    .box-nx { width: 40px; height: 42px; border-radius: 50%; font-size: 1.05rem; margin-bottom: 8px; }

    .dock-bar { min-height: 78px; padding: 6px 10px; gap: 8px; }
    .tray-info { display: none; }
    .tray-spawners { padding: 6px 10px; gap: 8px; flex: 1; justify-content: space-around; }
    .trash-bin { width: 82px; height: 56px; flex-direction: column; gap: 2px; font-size: 0.65rem; text-align: center; padding: 4px; }
    .trash-text-desktop { display: none; }
  }
</style>
</head>
<body>
  <div class="bg-grid"></div>

  <!-- PANTALLA DE BIENVENIDA -->
  <div id="splash-screen">
    <div class="app-logo-badge">⚖️</div>
    <h1 class="app-title">EquilibraX</h1>
    <p class="app-subtitle">Domina las ecuaciones usando pesas que bajan el platillo y globos negativos que tiran hacia arriba.</p>
    <div class="mode-cards">
      <div class="mode-card" id="mode-campaign" role="button" tabindex="0">
        <div class="icon">🚀</div>
        <div>
          <h3>Campaña Infinita</h3>
          <p>Ecuaciones siempre nuevas y únicas que suben de nivel mientras ganas XP.</p>
        </div>
      </div>
      <div class="mode-card" id="mode-academy" role="button" tabindex="0">
        <div class="icon">🎓</div>
        <div>
          <h3>Academia Guiada</h3>
          <p>10 retos diseñados paso a paso, desde nivel básico hasta globos negativos.</p>
        </div>
      </div>
      <div class="mode-card" id="mode-custom" role="button" tabindex="0">
        <div class="icon">🛠️</div>
        <div>
          <h3>Crear Ecuación</h3>
          <p>Escribe tu propia ecuación directamente en pantalla y resuélvela en la balanza.</p>
        </div>
      </div>
    </div>
  </div>

  <!-- MODAL CONSTRUCTOR DE ECUACIÓN PROPIA -->
  <div class="custom-modal" id="custom-modal">
    <div class="custom-card">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
        <h3 style="margin:0; font-size:1.15rem;">🛠️ Escribe tu Ecuación</h3>
        <button id="btn-close-custom">✕</button>
      </div>

      <div class="custom-tabs">
        <button class="custom-tab active" id="tab-write">✍️ Escribir texto</button>
        <button class="custom-tab" id="tab-steppers">🎛️ Ajustar fichas</button>
      </div>

      <div id="panel-write">
        <div style="font-size:0.78rem; color:#94a3b8; margin-bottom:8px;">
          Escribe una ecuación de primer grado (ej. <code>3x - 2 = x + 6</code> o <code>2x + 5 = 11</code>):
        </div>
        <input type="text" id="custom-eq-input" class="custom-input-text" value="3x - 2 = x + 6" placeholder="Ej: 2x + 3 = x + 7" autocomplete="off" spellcheck="false" />
      </div>

      <div id="panel-steppers" style="display:none;">
        <div class="stepper-grid">
          <div class="stepper-side">
            <div style="font-size:0.74rem; font-weight:800; color:#94a3b8;">PLATILLO IZQUIERDO</div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="lx" data-delta="-1">−</button>
              <span class="stepper-val" id="val-lx">3x</span>
              <button class="stepper-btn" data-step="lx" data-delta="1">+</button>
            </div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="lu" data-delta="-1">−</button>
              <span class="stepper-val" id="val-lu">-2</span>
              <button class="stepper-btn" data-step="lu" data-delta="1">+</button>
            </div>
          </div>
          <div class="stepper-side">
            <div style="font-size:0.74rem; font-weight:800; color:#94a3b8;">PLATILLO DERECHO</div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="rx" data-delta="-1">−</button>
              <span class="stepper-val" id="val-rx">1x</span>
              <button class="stepper-btn" data-step="rx" data-delta="1">+</button>
            </div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="ru" data-delta="-1">−</button>
              <span class="stepper-val" id="val-ru">+6</span>
              <button class="stepper-btn" data-step="ru" data-delta="1">+</button>
            </div>
          </div>
        </div>
      </div>

      <div class="custom-preview-box">
        <div class="custom-preview-eq" id="custom-preview-eq">3x - 2 = x + 6</div>
        <div class="custom-preview-status" id="custom-preview-status" style="color:#34d399;">✅ Válida (Solución: x = 4)</div>
      </div>

      <button class="btn-continue" id="btn-apply-custom">⚖️ Cargar en la Balanza</button>
    </div>
  </div>

  <div id="drag-ghost">
    <div class="ghost-label" id="ghost-label">Cambia signo: 🎈-1</div>
    <div class="box box-neg" id="ghost-box">-1</div>
  </div>

  <div class="hud-top">
    <div class="player-profile">
      <button id="btn-lobby" title="Menú principal">🏠</button>
      <div class="level-badge">
        <span style="font-size: 0.58rem; color: #c7d2fe;">NIVEL</span>
        <span id="player-lvl" style="font-size: 0.98rem;">1</span>
      </div>
      <div class="xp-box">
        <div class="xp-labels">
          <span id="rank-name">Aprendiz</span>
          <span id="xp-text">0/100</span>
        </div>
        <div class="xp-bar-bg">
          <div class="xp-bar-fill" id="xp-bar-fill"></div>
        </div>
      </div>
      <div class="streak-pill" title="Racha">🔥<span id="streak-val">0</span></div>
      <button id="btn-ach" class="ach-pill" title="Logros desbloqueados">🏅 <span id="ach-count">0/5</span></button>
    </div>

    <div class="toolbar">
      <button id="btn-undo" disabled title="Deshacer (Ctrl+Z)">↩️ <span class="btn-text-hide">Deshacer</span></button>
      <button id="btn-mirror" class="btn-mirror" disabled title="Simplificar (S)">⚡ <span class="btn-text-hide">Simplificar</span></button>
      <button id="btn-divide" class="btn-divide" disabled title="Dividir ambos lados (D)">➗ <span class="btn-text-hide">Dividir (÷)</span></button>
      <button id="btn-hint" class="btn-hint" title="Pista (H)">💡 <span class="btn-text-hide">Pista</span></button>
      <button id="btn-edit-eq" class="btn-edit" title="Escribir ecuación propia">✏️ <span class="btn-text-hide">Crear</span></button>
      <button id="btn-notebook-toggle" title="Cuaderno de pasos">📒</button>
      <button id="btn-reset" title="Reiniciar (R)">🔄</button>
      <button id="btn-next" class="btn-primary" title="Siguiente ecuación">🎲 <span class="btn-text-hide">Nueva</span></button>
      <button id="btn-sound" title="Audio">🔊</button>
    </div>
  </div>

  <div class="main-arena">
    <div class="stage" id="stage">
      <canvas id="fx-canvas"></canvas>

      <!-- Ecuación centrada en la pantalla con el '=' sobre la línea divisoria -->
      <div class="eq-board-center">
        <div class="eq-term-left" id="eq-left">2x + 3</div>
        <div class="eq-operator op-eq" id="eq-sign">=</div>
        <div class="eq-term-right" id="eq-right">x + 6</div>
      </div>

      <div class="portal-line" id="portal-line"></div>
      <div class="portal-pill" id="portal-pill">⚡ Cruzar '=' cambia pesa ↔ globo</div>
      <div class="floating-toast" id="floating-toast">Mensaje</div>

      <div class="victory-overlay" id="victory-overlay">
        <div class="victory-modal">
          <div class="stars-row" id="victory-stars">⭐⭐⭐</div>
          <div style="font-size: 0.8rem; color: #94a3b8; font-weight: 700; text-transform: uppercase; letter-spacing: 1px;">¡Ecuación Equilibrada!</div>
          <div class="victory-sol" id="victory-sol">x = 4</div>
          <div class="victory-stats">
            <span>Movimientos: <strong id="vic-moves">3</strong></span>
            <span>Recompensa: <strong id="vic-xp">+45 XP</strong></span>
          </div>
          <button class="btn-continue" id="btn-continue">Siguiente Reto ➔</button>
        </div>
      </div>

      <svg id="scale-svg" width="100%" height="100%">
        <defs>
          <linearGradient id="baseGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#1e293b"/>
            <stop offset="50%" stop-color="#cbd5e1"/>
            <stop offset="100%" stop-color="#1e293b"/>
          </linearGradient>
          <linearGradient id="pillarGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#1e293b"/>
            <stop offset="55%" stop-color="#94a3b8"/>
            <stop offset="100%" stop-color="#1e293b"/>
          </linearGradient>
          <linearGradient id="beamGrad" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#e2e8f0"/>
            <stop offset="100%" stop-color="#334155"/>
          </linearGradient>
        </defs>
        <path id="angle-arc" fill="none" stroke="rgba(148, 163, 184, 0.2)" stroke-width="2" stroke-dasharray="4 4" />
        <line id="center-plumb" stroke="rgba(56, 189, 248, 0.25)" stroke-width="1.5" stroke-dasharray="5 5" />
        <rect id="pillar-rod" width="18" rx="4" fill="url(#pillarGrad)" />
        <path id="pillar-neck" fill="#334155" />
        <path id="pillar-base-top" fill="url(#baseGrad)" />
        <rect id="pillar-base-bottom" height="10" rx="4" fill="#0f172a" stroke="#334155" stroke-width="1.5" />
        <line id="left-stem-outer" stroke="#334155" stroke-width="8" stroke-linecap="round" />
        <line id="left-stem-inner" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" />
        <line id="right-stem-outer" stroke="#334155" stroke-width="8" stroke-linecap="round" />
        <line id="right-stem-inner" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" />
        <g id="beam-group">
          <rect id="beam-bar" height="14" rx="7" fill="url(#beamGrad)" stroke="#475569" stroke-width="1" />
          <polygon id="beam-needle" fill="#38bdf8" />
          <circle id="left-rivet" r="4.5" fill="#f8fafc" />
          <circle id="right-rivet" r="4.5" fill="#f8fafc" />
        </g>
        <circle id="pivot-ring" r="20" fill="#0f172a" stroke="#64748b" stroke-width="3.5" />
        <circle id="pivot-core" r="8" fill="#38bdf8" />
      </svg>

      <div class="pan-zone" id="pan-left" data-side="left">
        <div class="pan-balloons" id="pan-left-balloons"></div>
        <div class="pan-weights" id="pan-left-weights"></div>
        <div class="pan-plate"></div>
        <div class="pan-caption">Izquierda</div>
      </div>

      <div class="pan-zone" id="pan-right" data-side="right">
        <div class="pan-balloons" id="pan-right-balloons"></div>
        <div class="pan-weights" id="pan-right-weights"></div>
        <div class="pan-plate"></div>
        <div class="pan-caption">Derecha</div>
      </div>
    </div>

    <div class="notebook-panel" id="notebook-panel">
      <div class="notebook-header">
        <span>📒 Cuaderno</span>
        <div style="display:flex; align-items:center; gap:8px;">
          <span id="move-count-badge" style="color: #38bdf8;">0 movs</span>
          <button id="btn-close-notebook" style="padding:3px 7px; display:none;">✕</button>
        </div>
      </div>
      <div class="notebook-list" id="notebook-list"></div>
    </div>
  </div>

  <div class="dock-bar">
    <div class="tray-spawners">
      <div class="tray-info"><strong>Pesas (+) y Globos (-):</strong><br>Globos tiran hacia arriba</div>
      <div class="tray-slot"><div class="box box-x" data-type="x" data-source="dock">x</div><span>Pesa +x</span></div>
      <div class="tray-slot"><div class="box box-nx" data-type="nx" data-source="dock">-x</div><span>Globo -x</span></div>
      <div class="tray-slot"><div class="box box-pos" data-type="pos" data-source="dock">+1</div><span>Pesa +1</span></div>
      <div class="tray-slot"><div class="box box-neg" data-type="neg" data-source="dock">-1</div><span>Globo -1</span></div>
    </div>
    <div class="trash-bin" id="trash-zone">
      <span style="font-size: 1.35rem;">🗑️</span>
      <span class="trash-text-desktop">Suelta aquí para quitar</span>
      <span class="trash-text-mobile" style="display:none;">Quitar</span>
    </div>
  </div>

  <div class="achievements-modal" id="ach-modal">
    <div class="ach-card">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
        <h3 style="margin:0; font-size:1.15rem;">🏅 Medallas Desbloqueadas</h3>
        <button id="btn-close-ach">✕</button>
      </div>
      <div id="ach-list"></div>
    </div>
  </div>

<script>
(function() {
  function checkResponsiveUI() {
    const isMob = window.innerWidth <= 900;
    document.getElementById('btn-close-notebook').style.display = isMob ? 'flex' : 'none';
    document.querySelector('.trash-text-mobile').style.display = isMob ? 'inline' : 'none';
    if (!isMob) document.getElementById('notebook-panel').classList.remove('open');
  }
  window.addEventListener('resize', checkResponsiveUI);
  checkResponsiveUI();

  function toggleNotebook() {
    document.getElementById('notebook-panel').classList.toggle('open');
  }

  let soundEnabled = true;
  const AudioCtx = window.AudioContext || window.webkitAudioContext;
  let audioCtx = null;

  function playTone(freq, type, duration, vol, delay) {
    if (!soundEnabled || !AudioCtx) return;
    try {
      if (!audioCtx) audioCtx = new AudioCtx();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type || 'sine';
      osc.frequency.setValueAtTime(freq, audioCtx.currentTime + (delay || 0));
      gain.gain.setValueAtTime(vol || 0.1, audioCtx.currentTime + (delay || 0));
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + (delay || 0) + (duration || 0.12));
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(audioCtx.currentTime + (delay || 0));
      osc.stop(audioCtx.currentTime + (delay || 0) + (duration || 0.12));
    } catch (_) {}
  }

  const sfx = {
    pop: () => playTone(430, 'sine', 0.08, 0.1, 0),
    flip: () => { playTone(520, 'triangle', 0.11, 0.11, 0); playTone(780, 'triangle', 0.15, 0.11, 0.05); },
    boom: () => { playTone(620, 'sine', 0.13, 0.13, 0); playTone(290, 'sawtooth', 0.18, 0.08, 0.04); },
    win: () => [523.25, 659.25, 783.99, 1046.50].forEach((f, i) => playTone(f, 'triangle', 0.28, 0.14, i * 0.08))
  };

  let currentMode = 'campaign';
  let academyIndex = 0;
  let customEqData = { x_val: 4, lx: 3, lu: -2, rx: 1, ru: 6 };

  const seenEquations = new Set();

  const ACADEMY_LEVELS = [
    { title: "Nivel 1: Primer Equilibrio", x_val: 4, lx: 1, lu: 3, rx: 0, ru: 7 },
    { title: "Nivel 2: Globos Negativos (-1)", x_val: 5, lx: 1, lu: -2, rx: 0, ru: 3 },
    { title: "Nivel 3: Doble Incógnita (División)", x_val: 3, lx: 2, lu: 1, rx: 0, ru: 7 },
    { title: "Nivel 4: Incógnitas a Ambos Lados", x_val: 4, lx: 2, lu: 2, rx: 1, ru: 6 },
    { title: "Nivel 5: Simplificación Espejo", x_val: 3, lx: 3, lu: 2, rx: 1, ru: 8 },
    { title: "Nivel 6: Globos que Tiran Hacia Arriba", x_val: 4, lx: 3, lu: -4, rx: 1, ru: 4 },
    { title: "Nivel 7: Incógnita a la Derecha", x_val: 3, lx: 1, lu: 7, rx: 3, ru: 1 },
    { title: "Nivel 8: Solución Negativa", x_val: -2, lx: 2, lu: 5, rx: 0, ru: 1 },
    { title: "Nivel 9: Desafío Completo", x_val: -3, lx: 3, lu: 4, rx: 1, ru: -2 },
    { title: "Nivel 10: Maestro del Álgebra", x_val: -2, lx: 4, lu: -1, rx: 1, ru: -7 }
  ];

  let profile = {
    xp: 0, level: 1, solved: 0, streak: 0,
    achievements: {
      first_win: { title: "Primer Equilibrio", desc: "Resuelve tu primera ecuación", icon: "⚖️", unlocked: false },
      portal_master: { title: "Viajero del Portal", desc: "Convierte una pesa en globo al cruzar el '='", icon: "⚡", unlocked: false },
      mirror_ninja: { title: "Ninja del Espejo", desc: "Simplifica piezas idénticas en ambos lados", icon: "🥷", unlocked: false },
      streak_5: { title: "Racha Imparable", desc: "Resuelve 5 ecuaciones seguidas sin reiniciar", icon: "🔥", unlocked: false },
      neg_genius: { title: "Mente Negativa", desc: "Resuelve una ecuación donde x < 0", icon: "🧠", unlocked: false }
    }
  };

  let toastTimer = null;
  function showToast(msg, isLesson = false, duration = 2600) {
    const t = document.getElementById('floating-toast');
    t.textContent = msg;
    t.className = 'floating-toast show' + (isLesson ? ' lesson' : '');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      t.classList.remove('show');
    }, duration);
  }

  function addXP(amount) {
    profile.xp += amount;
    const needed = profile.level * 100;
    if (profile.xp >= needed) {
      profile.xp -= needed;
      profile.level++;
      showToast("🎉 ¡Subiste a Nivel " + profile.level + "!");
    }
    updateProfileHUD();
  }

  function unlockAchievement(key) {
    const ach = profile.achievements[key];
    if (ach && !ach.unlocked) {
      ach.unlocked = true;
      showToast("🏅 Logro: " + ach.title);
      updateProfileHUD();
    }
  }

  function updateProfileHUD() {
    document.getElementById('player-lvl').textContent = profile.level;
    const needed = profile.level * 100;
    document.getElementById('xp-text').textContent = profile.xp + "/" + needed;
    document.getElementById('xp-bar-fill').style.width = Math.min(100, (profile.xp / needed) * 100) + "%";
    document.getElementById('streak-val').textContent = profile.streak;
    const ranks = ["Aprendiz", "Calculista", "Algebrista", "Estratega", "Gran Maestro"];
    document.getElementById('rank-name').textContent = ranks[Math.min(ranks.length - 1, profile.level - 1)];
    const totalAch = Object.keys(profile.achievements).length;
    const unlockedCount = Object.values(profile.achievements).filter(a => a.unlocked).length;
    document.getElementById('ach-count').textContent = unlockedCount + "/" + totalAch;
  }

  function openAchievements() {
    const list = document.getElementById('ach-list');
    list.innerHTML = '';
    Object.values(profile.achievements).forEach(a => {
      const div = document.createElement('div');
      div.className = "ach-item " + (a.unlocked ? "unlocked" : "");
      div.innerHTML = '<div style="font-size:1.6rem;">' + a.icon + '</div><div><div style="font-weight:800; font-size:0.9rem; color:#fff;">' + a.title + '</div><div style="font-size:0.76rem; color:#94a3b8;">' + a.desc + '</div></div>';
      list.appendChild(div);
    });
    document.getElementById('ach-modal').style.display = 'flex';
  }

  let draftCustom = { lx: 3, lu: -2, rx: 1, ru: 6 };
  let parsedValidEq = { x_val: 4, lx: 3, lu: -2, rx: 1, ru: 6 };

  function parseSidePolynomial(sideStr) {
    const clean = sideStr.replace(/\s+/g, '').toLowerCase();
    if (!clean) return null;
    if (!/^[0-9x+\-]+$/.test(clean)) return null;
    const normalized = (clean[0] === '+' || clean[0] === '-') ? clean : '+' + clean;
    const tokens = normalized.match(/[+\-][^+\-]+/g);
    if (!tokens || tokens.join('') !== normalized) return null;

    let xCount = 0;
    let uCount = 0;
    for (const tok of tokens) {
      if (tok.includes('x')) {
        const coefPart = tok.replace('x', '');
        if (tok.indexOf('x') !== tok.length - 1) return null;
        if (coefPart === '+') xCount += 1;
        else if (coefPart === '-') xCount -= 1;
        else {
          const val = parseInt(coefPart, 10);
          if (isNaN(val)) return null;
          xCount += val;
        }
      } else {
        const val = parseInt(tok, 10);
        if (isNaN(val)) return null;
        uCount += val;
      }
    }
    return { xCount, uCount };
  }

  function validateAndPreviewCustom(lx, lu, rx, ru) {
    const previewEq = document.getElementById('custom-preview-eq');
    const previewStatus = document.getElementById('custom-preview-status');
    const applyBtn = document.getElementById('btn-apply-custom');

    previewEq.textContent = formatExpression(lx, lu) + " = " + formatExpression(rx, ru);

    if (Math.abs(lx) > 8 || Math.abs(rx) > 8 || Math.abs(lu) > 12 || Math.abs(ru) > 12) {
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = '⚠️ Usa números más pequeños (máx. 8x y 12 unidades) para que quepan en la balanza';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    const dx = lx - rx;
    const du = ru - lu;

    if (dx === 0) {
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = du === 0
        ? '⚠️ Identidad infinita (0 = 0): debe quedar alguna X sin cancelar'
        : '⚠️ Ecuación imposible: las X son iguales en ambos lados';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    if (du % dx !== 0) {
      previewStatus.style.color = '#fbbf24';
      previewStatus.textContent = '⚠️ La solución (' + du + '/' + dx + ') es decimal; ajusta para que sea un número entero';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    const sol = du / dx;
    previewStatus.style.color = '#34d399';
    previewStatus.textContent = '✅ Ecuación válida · Solución: x = ' + sol;
    applyBtn.disabled = false;
    parsedValidEq = { x_val: sol, lx, lu, rx, ru };
  }

  function syncStepperUI() {
    document.getElementById('val-lx').textContent = draftCustom.lx + "x";
    document.getElementById('val-lu').textContent = (draftCustom.lu >= 0 ? "+" : "") + draftCustom.lu;
    document.getElementById('val-rx').textContent = draftCustom.rx + "x";
    document.getElementById('val-ru').textContent = (draftCustom.ru >= 0 ? "+" : "") + draftCustom.ru;
    validateAndPreviewCustom(draftCustom.lx, draftCustom.lu, draftCustom.rx, draftCustom.ru);
  }

  function openCustomBuilder() {
    const input = document.getElementById('custom-eq-input');
    input.value = formatExpression(customEqData.lx, customEqData.lu) + " = " + formatExpression(customEqData.rx, customEqData.ru);
    draftCustom = { lx: customEqData.lx, lu: customEqData.lu, rx: customEqData.rx, ru: customEqData.ru };
    syncStepperUI();
    validateAndPreviewCustom(draftCustom.lx, draftCustom.lu, draftCustom.rx, draftCustom.ru);
    document.getElementById('custom-modal').style.display = 'flex';
    setTimeout(() => input.focus(), 80);
  }

  document.getElementById('custom-eq-input').addEventListener('input', e => {
    const raw = e.target.value;
    const parts = raw.split('=');
    const previewEq = document.getElementById('custom-preview-eq');
    const previewStatus = document.getElementById('custom-preview-status');
    const applyBtn = document.getElementById('btn-apply-custom');

    if (parts.length !== 2) {
      previewEq.textContent = raw || '...';
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = '⚠️ Escribe exactamente un signo "=" entre ambos lados';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    const leftParsed = parseSidePolynomial(parts[0]);
    const rightParsed = parseSidePolynomial(parts[1]);
    if (!leftParsed || !rightParsed) {
      previewEq.textContent = raw;
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = '⚠️ Formato no reconocido (usa términos como 2x, -x, +4, -3)';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    draftCustom = { lx: leftParsed.xCount, lu: leftParsed.uCount, rx: rightParsed.xCount, ru: rightParsed.uCount };
    validateAndPreviewCustom(draftCustom.lx, draftCustom.lu, draftCustom.rx, draftCustom.ru);
  });

  document.getElementById('tab-write').addEventListener('click', () => {
    document.getElementById('tab-write').classList.add('active');
    document.getElementById('tab-steppers').classList.remove('active');
    document.getElementById('panel-write').style.display = 'block';
    document.getElementById('panel-steppers').style.display = 'none';
    document.getElementById('custom-eq-input').value = formatExpression(draftCustom.lx, draftCustom.lu) + " = " + formatExpression(draftCustom.rx, draftCustom.ru);
  });

  document.getElementById('tab-steppers').addEventListener('click', () => {
    document.getElementById('tab-steppers').classList.add('active');
    document.getElementById('tab-write').classList.remove('active');
    document.getElementById('panel-steppers').style.display = 'block';
    document.getElementById('panel-write').style.display = 'none';
    syncStepperUI();
  });

  document.querySelectorAll('.stepper-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const key = btn.dataset.step;
      const delta = parseInt(btn.dataset.delta, 10);
      const limit = (key === 'lx' || key === 'rx') ? 8 : 12;
      draftCustom[key] = Math.max(-limit, Math.min(limit, draftCustom[key] + delta));
      syncStepperUI();
    });
  });

  document.getElementById('btn-close-custom').addEventListener('click', () => {
    document.getElementById('custom-modal').style.display = 'none';
  });

  document.getElementById('btn-apply-custom').addEventListener('click', () => {
    if (!parsedValidEq) return;
    customEqData = { ...parsedValidEq };
    currentMode = 'custom';
    document.getElementById('custom-modal').style.display = 'none';
    document.getElementById('splash-screen').classList.add('hidden');
    applyEquationToBoard(customEqData);
    showToast("🛠️ Ecuación personalizada cargada: " + formatExpression(customEqData.lx, customEqData.lu) + " = " + formatExpression(customEqData.rx, customEqData.ru));
  });

  function launchGame(mode) {
    if (mode === 'custom') {
      openCustomBuilder();
      return;
    }
    currentMode = mode;
    const splash = document.getElementById('splash-screen');
    splash.classList.add('hidden');
    if (mode === 'academy') {
      academyIndex = 0;
      applyEquationToBoard(ACADEMY_LEVELS[0]);
    } else {
      loadNextEquation();
    }
  }

  document.getElementById('mode-campaign').addEventListener('click', () => launchGame('campaign'));
  document.getElementById('mode-academy').addEventListener('click', () => launchGame('academy'));
  document.getElementById('mode-custom').addEventListener('click', () => launchGame('custom'));
  document.getElementById('btn-edit-eq').addEventListener('click', openCustomBuilder);
  document.getElementById('btn-lobby').addEventListener('click', () => {
    document.getElementById('splash-screen').classList.remove('hidden');
  });
  document.getElementById('btn-ach').addEventListener('click', openAchievements);
  document.getElementById('btn-close-ach').addEventListener('click', () => {
    document.getElementById('ach-modal').style.display = 'none';
  });
  document.getElementById('btn-notebook-toggle').addEventListener('click', toggleNotebook);
  document.getElementById('btn-close-notebook').addEventListener('click', toggleNotebook);
  document.getElementById('btn-sound').addEventListener('click', () => {
    soundEnabled = !soundEnabled;
    document.getElementById('btn-sound').textContent = soundEnabled ? '🔊' : '🔇';
  });

  let currentEquation = null;
  let state = { xValue: 1, left: [], right: [] };
  let undoStack = [];
  let stepHistory = [];
  let movesMade = 0;
  let alreadyScored = false;
  let nextId = 1;
  let currentAngle = 0, targetAngle = 0, angularVelocity = 0;

  const fxCanvas = document.getElementById('fx-canvas');
  const fxCtx = fxCanvas.getContext('2d');
  let particles = [];

  function spawnParticles(x, y, colors, count, spread) {
    for (let i = 0; i < count; i++) {
      const angle = Math.random() * Math.PI * 2;
      const speed = (Math.random() * 0.7 + 0.3) * spread;
      particles.push({
        x, y, vx: Math.cos(angle) * speed, vy: Math.sin(angle) * speed - 2,
        size: Math.random() * 5 + 3, color: colors[Math.floor(Math.random() * colors.length)],
        alpha: 1, gravity: 0.15, rotation: Math.random() * 360, vRot: (Math.random() - 0.5) * 12
      });
    }
  }

  function updateParticles() {
    fxCtx.clearRect(0, 0, fxCanvas.width, fxCanvas.height);
    for (let i = particles.length - 1; i >= 0; i--) {
      const p = particles[i];
      p.x += p.vx; p.y += p.vy; p.vy += p.gravity; p.rotation += p.vRot; p.alpha -= 0.017;
      if (p.alpha <= 0) { particles.splice(i, 1); continue; }
      fxCtx.save();
      fxCtx.globalAlpha = p.alpha;
      fxCtx.translate(p.x, p.y);
      fxCtx.rotate((p.rotation * Math.PI) / 180);
      fxCtx.fillStyle = p.color;
      fxCtx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size * 0.65);
      fxCtx.restore();
    }
  }

  function saveUndoSnapshot() {
    undoStack.push({
      left: JSON.parse(JSON.stringify(state.left)),
      right: JSON.parse(JSON.stringify(state.right)),
      stepHistory: JSON.parse(JSON.stringify(stepHistory)),
      movesMade
    });
    document.getElementById('btn-undo').disabled = false;
  }

  function undoLastAction() {
    if (undoStack.length === 0) return;
    const prev = undoStack.pop();
    state.left = prev.left; state.right = prev.right; stepHistory = prev.stepHistory; movesMade = prev.movesMade;
    document.getElementById('btn-undo').disabled = undoStack.length === 0;
    renderHistory(); renderAll(); sfx.pop();
  }

  function generateUniqueCampaignEquation() {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    let candidate = null;
    let attempts = 0;

    while (attempts < 400) {
      attempts++;
      let x_val, lx, lu, rx, ru;

      if (profile.level <= 2) {
        x_val = randInt(-4, 7);
        if (x_val === 0) x_val = randInt(1, 6);
        lx = randInt(1, 4);
        rx = 0;
        lu = randInt(-7, 7);
        ru = lx * x_val + lu;
      } else if (profile.level <= 5) {
        x_val = randInt(-5, 7);
        if (x_val === 0) x_val = 3;
        lx = randInt(1, 5);
        rx = randInt(1, 4);
        if (lx === rx) lx++;
        lu = randInt(-8, 8);
        ru = (lx - rx) * x_val + lu;
      } else {
        x_val = randInt(-6, 7);
        if (x_val === 0) x_val = -3;
        lx = randInt(-3, 5);
        rx = randInt(-3, 5);
        if (lx === rx || (lx === 0 && rx === 0)) lx = rx + 2;
        lu = randInt(-9, 9);
        ru = (lx - rx) * x_val + lu;
      }

      if (Math.abs(lu) > 10 || Math.abs(ru) > 10) continue;
      if (lu === 0 && ru === 0) continue;
      if ((lx === 1 && lu === 0 && rx === 0) || (rx === 1 && ru === 0 && lx === 0)) continue;

      const signature = lx + "|" + lu + "|" + rx + "|" + ru;
      if (!seenEquations.has(signature)) {
        seenEquations.add(signature);
        if (seenEquations.size > 150) {
          const oldest = seenEquations.values().next().value;
          seenEquations.delete(oldest);
        }
        candidate = { x_val, lx, lu, rx, ru };
        break;
      }
    }

    if (!candidate) {
      seenEquations.clear();
      const x_val = randInt(2, 6);
      const lx = randInt(2, 4);
      const lu = randInt(1, 5);
      candidate = { x_val, lx, lu, rx: 1, ru: (lx - 1) * x_val + lu };
      seenEquations.add(candidate.lx + "|" + candidate.lu + "|" + candidate.rx + "|" + candidate.ru);
    }

    return candidate;
  }

  function pushBoxes(arr, count, posType, negType) {
    if (count > 0) for (let i = 0; i < count; i++) arr.push({ id: nextId++, type: posType, isNew: true });
    else if (count < 0) for (let i = 0; i < Math.abs(count); i++) arr.push({ id: nextId++, type: negType, isNew: true });
  }

  function applyEquationToBoard(eq) {
    currentEquation = eq;
    alreadyScored = false;
    state.xValue = eq.x_val;
    state.left = []; state.right = []; undoStack = []; stepHistory = []; movesMade = 0; nextId = 1;
    document.getElementById('btn-undo').disabled = true;
    document.getElementById('victory-overlay').style.display = 'none';
    pushBoxes(state.left, eq.lx, 'x', 'nx');
    pushBoxes(state.left, eq.lu, 'pos', 'neg');
    pushBoxes(state.right, eq.rx, 'x', 'nx');
    pushBoxes(state.right, eq.ru, 'pos', 'neg');
    if (eq.title) showToast(eq.title);
    recordStep('Ecuación inicial');
    renderAll();
  }

  function resetCurrentEquation() {
    if (currentEquation) { profile.streak = 0; updateProfileHUD(); applyEquationToBoard(currentEquation); }
  }

  function loadNextEquation() {
    if (currentMode === 'academy') {
      academyIndex = (academyIndex + 1) % ACADEMY_LEVELS.length;
      applyEquationToBoard(ACADEMY_LEVELS[academyIndex]);
    } else {
      if (currentMode === 'custom') currentMode = 'campaign';
      applyEquationToBoard(generateUniqueCampaignEquation());
    }
  }

  document.getElementById('btn-undo').addEventListener('click', undoLastAction);
  document.getElementById('btn-reset').addEventListener('click', resetCurrentEquation);
  document.getElementById('btn-next').addEventListener('click', loadNextEquation);
  document.getElementById('btn-continue').addEventListener('click', loadNextEquation);

  function recordStep(description) {
    const L = getSideStats('left');
    const R = getSideStats('right');
    const isBalanced = Math.abs(R.totalMass - L.totalMass) < 0.001;
    const eqStr = formatExpression(L.xCount, L.uCount) + " " + (isBalanced ? "=" : "≠") + " " + formatExpression(R.xCount, R.uCount);
    if (stepHistory.length > 0 && stepHistory[stepHistory.length - 1].eqStr === eqStr && stepHistory[stepHistory.length - 1].description === description) return;
    stepHistory.push({ description, eqStr, isBalanced });
    renderHistory();
  }

  function renderHistory() {
    const list = document.getElementById('notebook-list');
    list.innerHTML = '';
    document.getElementById('move-count-badge').textContent = movesMade + " movs";
    stepHistory.forEach((step, idx) => {
      const card = document.createElement('div');
      const isLatest = idx === stepHistory.length - 1;
      card.className = "log-item " + (isLatest ? "active " : "") + (!step.isBalanced ? "warn" : "");
      card.innerHTML = '<div class="log-meta">' + (idx + 1) + '. ' + step.description + '</div><div class="log-math">' + step.eqStr + '</div>';
      list.appendChild(card);
    });
    list.scrollTop = list.scrollHeight;
  }

  const getOppositeType = t => ({ x: 'nx', nx: 'x', pos: 'neg', neg: 'pos' }[t] || t);
  const getTypeLabel = t => ({ x: 'Pesa +x', nx: 'Globo -x', pos: 'Pesa +1', neg: 'Globo -1' }[t] || t);
  const getShortLabel = t => ({ x: '+x', nx: '🎈-x', pos: '+1', neg: '🎈-1' }[t] || t);
  const getBoxClass = t => ({ x: 'box-x', nx: 'box-nx', pos: 'box-pos', neg: 'box-neg' }[t]);
  const getBoxText = t => ({ x: 'x', nx: '-x', pos: '+1', neg: '-1' }[t]);
  const isBalloon = t => t === 'neg' || t === 'nx';

  let activeDrag = null;
  const dragGhost = document.getElementById('drag-ghost');
  const ghostBox = document.getElementById('ghost-box');
  const ghostLabel = document.getElementById('ghost-label');
  const portalLine = document.getElementById('portal-line');
  const portalPill = document.getElementById('portal-pill');

  function updateTiltWithHeldItem() {
    const L = getSideStats('left');
    const R = getSideStats('right');
    let leftMass = L.totalMass;
    let rightMass = R.totalMass;

    if (activeDrag && (activeDrag.source === 'left' || activeDrag.source === 'right')) {
      const itemMass =
        activeDrag.originalType === 'x' ? state.xValue :
        activeDrag.originalType === 'nx' ? -state.xValue :
        activeDrag.originalType === 'pos' ? 1 : -1;

      if (activeDrag.source === 'left') {
        leftMass -= itemMass;
      } else {
        rightMass -= itemMass;
      }
    }

    const diff = rightMass - leftMass;
    const isBalanced = Math.abs(diff) < 0.001;
    targetAngle = isBalanced ? 0 : Math.max(-20, Math.min(20, diff * 2.5));

    const pivotCore = document.getElementById('pivot-core');
    const beamNeedle = document.getElementById('beam-needle');
    if (isBalanced) {
      pivotCore.setAttribute('fill', '#38bdf8');
      beamNeedle.setAttribute('fill', '#38bdf8');
    } else {
      pivotCore.setAttribute('fill', '#fb7185');
      beamNeedle.setAttribute('fill', '#fb7185');
    }
  }

  function startPointerDrag(e, item, source) {
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    e.preventDefault();
    const offsetY = e.pointerType === 'touch' ? -28 : 0;
    activeDrag = { id: item.id, originalType: item.type, source, crossedPortal: false, sourceEl: e.currentTarget, offsetY };
    if (source !== 'dock') {
      e.currentTarget.style.opacity = '0.2';
      sfx.pop();
      updateTiltWithHeldItem();
    }
    updateGhost(e.clientX, e.clientY + offsetY);
    dragGhost.style.display = 'block';
  }

  function updateGhost(cx, cy) {
    if (!activeDrag) return;
    dragGhost.style.left = cx + "px";
    dragGhost.style.top = cy + "px";
    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const midX = stageRect.left + stageRect.width / 2;
    let effType = activeDrag.originalType, crossed = false;
    if (activeDrag.source === 'left' && cx > midX) { effType = getOppositeType(activeDrag.originalType); crossed = true; }
    else if (activeDrag.source === 'right' && cx < midX) { effType = getOppositeType(activeDrag.originalType); crossed = true; }

    if (crossed !== activeDrag.crossedPortal) {
      activeDrag.crossedPortal = crossed;
      if (crossed) {
        sfx.flip(); portalLine.classList.add('active'); portalPill.classList.add('flipping');
        portalPill.textContent = "⚡ ¡Signo invertido! (" + getShortLabel(activeDrag.originalType) + " → " + getShortLabel(effType) + ")";
      } else {
        portalLine.classList.remove('active'); portalPill.classList.remove('flipping');
        portalPill.textContent = "⚡ Cruzar '=' cambia pesa ↔ globo";
      }
    }
    ghostBox.className = "box " + getBoxClass(effType);
    ghostBox.textContent = getBoxText(effType);
    ghostLabel.style.display = crossed ? 'block' : 'none';
    if (crossed) ghostLabel.textContent = "Cruza '=' → " + getTypeLabel(effType);

    const panL = document.getElementById('pan-left'), panR = document.getElementById('pan-right'), trash = document.getElementById('trash-zone');
    panL.classList.toggle('drag-over', isInside(cx, cy, panL));
    panR.classList.toggle('drag-over', isInside(cx, cy, panR));
    trash.classList.toggle('drag-over', isInside(cx, cy, trash));
  }

  function isInside(x, y, el) {
    const r = el.getBoundingClientRect();
    return x >= r.left - 22 && x <= r.right + 22 && y >= r.top - 22 && y <= r.bottom + 22;
  }

  window.addEventListener('pointermove', e => {
    if (activeDrag) updateGhost(e.clientX, e.clientY + (activeDrag.offsetY || 0));
  }, { passive: false });

  window.addEventListener('pointerup', e => {
    if (!activeDrag) return;
    const dropY = e.clientY + (activeDrag.offsetY || 0);
    const panL = document.getElementById('pan-left'), panR = document.getElementById('pan-right'), trash = document.getElementById('trash-zone');
    panL.classList.remove('drag-over'); panR.classList.remove('drag-over'); trash.classList.remove('drag-over');
    portalLine.classList.remove('active'); portalPill.classList.remove('flipping');
    portalPill.textContent = "⚡ Cruzar '=' cambia pesa ↔ globo";
    dragGhost.style.display = 'none';
    if (activeDrag.sourceEl && activeDrag.source !== 'dock') activeDrag.sourceEl.style.opacity = '1';

    const targetSide = isInside(e.clientX, dropY, panL) ? 'left' : (isInside(e.clientX, dropY, panR) ? 'right' : null);
    if (targetSide) {
      if (activeDrag.source === 'dock') {
        saveUndoSnapshot(); movesMade++;
        state[targetSide].push({ id: nextId++, type: activeDrag.originalType, isNew: true });
        sfx.pop();
        const desc = "Añadido " + getTypeLabel(activeDrag.originalType) + " a " + (targetSide === 'left' ? 'izq' : 'der');
        activeDrag = null;
        renderAll();
        if (!checkZeroPairs(targetSide, desc)) recordStep(desc);
        return;
      } else if (activeDrag.source !== targetSide) {
        saveUndoSnapshot(); movesMade++; unlockAchievement('portal_master');
        const oldSide = activeDrag.source, newType = getOppositeType(activeDrag.originalType);
        state[oldSide] = state[oldSide].filter(i => i.id !== activeDrag.id);
        state[targetSide].push({ id: activeDrag.id, type: newType, isNew: true });
        const desc = "Cruza '=': " + getShortLabel(activeDrag.originalType) + " → " + getShortLabel(newType);
        activeDrag = null;
        renderAll();
        if (!checkZeroPairs(targetSide, desc)) recordStep(desc);
        return;
      }
    } else if (isInside(e.clientX, dropY, trash) && activeDrag.source !== 'dock') {
      saveUndoSnapshot(); movesMade++;
      const oldSide = activeDrag.source;
      const origType = activeDrag.originalType;
      state[oldSide] = state[oldSide].filter(i => i.id !== activeDrag.id);
      activeDrag = null;
      sfx.pop(); renderAll();
      recordStep("Quitado " + getTypeLabel(origType) + " de " + (oldSide === 'left' ? 'izq' : 'der'));
      return;
    }

    activeDrag = null;
    renderAll();
  });

  document.querySelectorAll('.dock-bar .box').forEach(sp => {
    sp.addEventListener('pointerdown', e => startPointerDrag(e, { id: null, type: sp.dataset.type }, 'dock'));
  });

  function checkZeroPairs(side, desc) {
    const arr = state[side];
    let i1 = arr.findIndex(i => i.type === 'pos'), i2 = arr.findIndex(i => i.type === 'neg');
    if (i1 === -1 || i2 === -1) { i1 = arr.findIndex(i => i.type === 'x'); i2 = arr.findIndex(i => i.type === 'nx'); }
    if (i1 !== -1 && i2 !== -1) {
      const id1 = arr[i1].id, id2 = arr[i2].id;
      const el1 = document.querySelector('.box[data-id="' + id1 + '"]'), el2 = document.querySelector('.box[data-id="' + id2 + '"]');
      if (el1 && el2) {
        const r = el1.getBoundingClientRect(), sr = document.getElementById('stage').getBoundingClientRect();
        spawnParticles(r.left - sr.left + 18, r.top - sr.top + 18, ['#fbbf24', '#60a5fa', '#fb7185', '#fff'], 24, 6);
        el1.classList.add('annihilating'); el2.classList.add('annihilating'); sfx.boom();
      }
      showToast("💥 ¡Pesa + Globo = 0! Se neutralizan entre sí", false, 2000);
      setTimeout(() => {
        state[side] = state[side].filter(i => i.id !== id1 && i.id !== id2);
        if (!checkZeroPairs(side, desc)) { renderAll(); recordStep(desc + " (pesa+globo=0)"); }
      }, 340);
      return true;
    }
    return false;
  }

  const hasMirrorPairs = () => ['x', 'nx', 'pos', 'neg'].some(t => state.left.some(i => i.type === t) && state.right.some(i => i.type === t));

  function cancelMirrorPairs() {
    for (const t of ['pos', 'neg', 'x', 'nx']) {
      const lItem = state.left.find(i => i.type === t), rItem = state.right.find(i => i.type === t);
      if (lItem && rItem) {
        saveUndoSnapshot(); movesMade++; unlockAchievement('mirror_ninja');
        const sr = document.getElementById('stage').getBoundingClientRect();
        [lItem.id, rItem.id].forEach(id => {
          const el = document.querySelector('.box[data-id="' + id + '"]');
          if (el) {
            const r = el.getBoundingClientRect();
            spawnParticles(r.left - sr.left + 18, r.top - sr.top + 18, ['#c084fc', '#38bdf8', '#fff'], 18, 5);
            el.classList.add('annihilating');
          }
        });
        sfx.boom();
        setTimeout(() => {
          state.left = state.left.filter(i => i.id !== lItem.id);
          state.right = state.right.filter(i => i.id !== rItem.id);
          renderAll(); recordStep("Quitado " + getShortLabel(t) + " igual en ambos lados");
        }, 340);
        return;
      }
    }
  }

  function divideBothSides() {
    const L = getSideStats('left'), R = getSideStats('right');

    if (L.xCount === -1 && L.uCount === 0 && R.xCount === 0) {
      saveUndoSnapshot(); movesMade++;
      const oldU = R.uCount;
      const newU = -oldU;
      state.left = [{ id: nextId++, type: 'x', isNew: true }];
      state.right = [];
      pushBoxes(state.right, newU, 'pos', 'neg');
      sfx.flip(); renderAll();
      const msg = "➗ División entre -1 (cambiamos signos): (-x ÷ -1 = x) y (" + oldU + " ÷ -1 = " + newU + ")";
      showToast(msg, true, 4200);
      recordStep("Dividimos entre -1: x = " + newU);
      return;
    }

    if (R.xCount === -1 && R.uCount === 0 && L.xCount === 0) {
      saveUndoSnapshot(); movesMade++;
      const oldU = L.uCount;
      const newU = -oldU;
      state.right = [{ id: nextId++, type: 'x', isNew: true }];
      state.left = [];
      pushBoxes(state.left, newU, 'pos', 'neg');
      sfx.flip(); renderAll();
      const msg = "➗ División entre -1 (cambiamos signos): (" + oldU + " ÷ -1 = " + newU + ") y (-x ÷ -1 = x)";
      showToast(msg, true, 4200);
      recordStep("Dividimos entre -1: " + newU + " = x");
      return;
    }

    if (Math.abs(L.xCount) > 1 && L.uCount === 0 && R.xCount === 0 && R.uCount % L.xCount === 0) {
      saveUndoSnapshot(); movesMade++;
      const div = L.xCount;
      const totalU = R.uCount;
      const newU = totalU / div;
      state.left = [{ id: nextId++, type: 'x', isNew: true }];
      state.right = [];
      pushBoxes(state.right, newU, 'pos', 'neg');
      sfx.pop(); renderAll();
      const msg = "➗ División entre " + div + " en ambos lados: (" + div + "x ÷ " + div + " = x) y (" + totalU + " ÷ " + div + " = " + newU + ")";
      showToast(msg, true, 4500);
      recordStep("Dividimos entre " + div + ": " + totalU + " ÷ " + div + " = " + newU);
    }
    else if (Math.abs(R.xCount) > 1 && R.uCount === 0 && L.xCount === 0 && L.uCount % R.xCount === 0) {
      saveUndoSnapshot(); movesMade++;
      const div = R.xCount;
      const totalU = L.uCount;
      const newU = totalU / div;
      state.right = [{ id: nextId++, type: 'x', isNew: true }];
      state.left = [];
      pushBoxes(state.left, newU, 'pos', 'neg');
      sfx.pop(); renderAll();
      const msg = "➗ División entre " + div + " en ambos lados: (" + totalU + " ÷ " + div + " = " + newU + ") y (" + div + "x ÷ " + div + " = x)";
      showToast(msg, true, 4500);
      recordStep("Dividimos entre " + div + ": " + totalU + " ÷ " + div + " = " + newU);
    }
  }

  function showSmartHint() {
    document.querySelectorAll('.box').forEach(b => b.classList.remove('hint-glow'));
    for (const t of ['pos', 'neg', 'x', 'nx']) {
      const l = state.left.find(i => i.type === t), r = state.right.find(i => i.type === t);
      if (l && r) {
        document.querySelector('.box[data-id="' + l.id + '"]')?.classList.add('hint-glow');
        document.querySelector('.box[data-id="' + r.id + '"]')?.classList.add('hint-glow');
        showToast('💡 Hay piezas iguales a ambos lados: pulsa ⚡ Simplificar'); return;
      }
    }
    const L = getSideStats('left'), R = getSideStats('right');
    if (L.xCount !== 0 && L.uCount === 0 && R.xCount === 0 && Math.abs(L.xCount) > 1) {
      showToast("💡 Tienes " + L.xCount + "x = " + R.uCount + ". Pulsa ➗ Dividir ÷" + L.xCount + "!");
      return;
    }
    if (R.xCount !== 0 && R.uCount === 0 && L.xCount === 0 && Math.abs(R.xCount) > 1) {
      showToast("💡 Tienes " + L.uCount + " = " + R.xCount + "x. Pulsa ➗ Dividir ÷" + R.xCount + "!");
      return;
    }
    const b = (L.xCount !== 0 && L.uCount !== 0) ? state.left.find(i => i.type === 'pos' || i.type === 'neg') : ((R.xCount !== 0 && R.uCount !== 0) ? state.right.find(i => i.type === 'pos' || i.type === 'neg') : null);
    if (b) {
      document.querySelector('.box[data-id="' + b.id + '"]')?.classList.add('hint-glow');
      showToast('💡 Arrastra las pesas o globos de unidades al otro platillo para dejar la X sola');
    }
  }

  document.getElementById('btn-mirror').addEventListener('click', cancelMirrorPairs);
  document.getElementById('btn-divide').addEventListener('click', divideBothSides);
  document.getElementById('btn-hint').addEventListener('click', showSmartHint);

  function getSideStats(side) {
    let xCount = 0, uCount = 0;
    state[side].forEach(i => {
      if (i.type === 'x') xCount++; else if (i.type === 'nx') xCount--;
      else if (i.type === 'pos') uCount++; else if (i.type === 'neg') uCount--;
    });
    return { xCount, uCount, totalMass: xCount * state.xValue + uCount };
  }

  function formatExpression(xCount, uCount) {
    const parts = [];
    if (xCount !== 0) parts.push(xCount === 1 ? 'x' : (xCount === -1 ? '-x' : xCount + 'x'));
    if (uCount !== 0) {
      if (parts.length === 0) parts.push(String(uCount));
      else parts.push(uCount > 0 ? "+ " + uCount : "- " + Math.abs(uCount));
    }
    return parts.length === 0 ? '0' : parts.join(' ');
  }

  function createBoxElement(item, side) {
    const el = document.createElement('div');
    el.className = "box " + getBoxClass(item.type);
    el.textContent = getBoxText(item.type);
    el.dataset.id = item.id;
    el.title = isBalloon(item.type) ? "Globo negativo: tira del platillo hacia arriba" : "Pesa positiva: empuja el platillo hacia abajo";
    el.addEventListener('pointerdown', e => startPointerDrag(e, item, side));
    return el;
  }

  function renderSideItems(side) {
    const balloonsContainer = document.getElementById('pan-' + side + '-balloons');
    const weightsContainer = document.getElementById('pan-' + side + '-weights');
    balloonsContainer.innerHTML = '';
    weightsContainer.innerHTML = '';

    const order = { nx: 1, neg: 2, x: 3, pos: 4 };
    const sorted = [...state[side]].sort((a, b) => order[a.type] - order[b.type]);

    sorted.forEach(item => {
      const el = createBoxElement(item, side);
      if (isBalloon(item.type)) {
        balloonsContainer.appendChild(el);
      } else {
        weightsContainer.appendChild(el);
      }
    });
  }

  function renderAll() {
    renderSideItems('left');
    renderSideItems('right');

    const L = getSideStats('left'), R = getSideStats('right');
    document.getElementById('eq-left').textContent = formatExpression(L.xCount, L.uCount);
    document.getElementById('eq-right').textContent = formatExpression(R.xCount, R.uCount);

    const diff = R.totalMass - L.totalMass;
    const isBalanced = Math.abs(diff) < 0.001;
    targetAngle = isBalanced ? 0 : Math.max(-20, Math.min(20, diff * 2.5));

    const eqSign = document.getElementById('eq-sign'), pivotCore = document.getElementById('pivot-core'), beamNeedle = document.getElementById('beam-needle');
    const isSolved = isBalanced && ((L.xCount === 1 && L.uCount === 0 && R.xCount === 0) || (R.xCount === 1 && R.uCount === 0 && L.xCount === 0));

    if (isSolved) {
      eqSign.textContent = '='; eqSign.className = 'eq-operator op-eq';
      pivotCore.setAttribute('fill', '#34d399'); beamNeedle.setAttribute('fill', '#34d399');
      if (!alreadyScored) {
        alreadyScored = true;
        const solVal = L.xCount === 1 ? R.uCount : L.uCount;
        profile.solved++; profile.streak++;
        unlockAchievement('first_win');
        if (profile.streak >= 5) unlockAchievement('streak_5');
        if (solVal < 0) unlockAchievement('neg_genius');
        const stars = movesMade <= 3 ? '⭐⭐⭐' : (movesMade <= 6 ? '⭐⭐' : '⭐');
        const xpGain = movesMade <= 3 ? 50 : (movesMade <= 6 ? 35 : 20);
        document.getElementById('victory-stars').textContent = stars;
        document.getElementById('victory-sol').textContent = "x = " + solVal;
        document.getElementById('vic-moves').textContent = movesMade;
        document.getElementById('vic-xp').textContent = "+" + xpGain + " XP";
        addXP(xpGain); sfx.win();
        const w = fxCanvas.width, h = fxCanvas.height, pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a78bfa'];
        spawnParticles(w * 0.3, h * 0.35, pal, 45, 9); spawnParticles(w * 0.7, h * 0.35, pal, 45, 9);
        setTimeout(() => { document.getElementById('victory-overlay').style.display = 'flex'; }, 550);
      }
    } else if (isBalanced) {
      eqSign.textContent = '='; eqSign.className = 'eq-operator op-eq';
      pivotCore.setAttribute('fill', '#38bdf8'); beamNeedle.setAttribute('fill', '#38bdf8');
    } else {
      eqSign.textContent = diff > 0 ? '<' : '>'; eqSign.className = 'eq-operator op-neq';
      pivotCore.setAttribute('fill', '#fb7185'); beamNeedle.setAttribute('fill', '#fb7185');
    }

    document.getElementById('btn-mirror').disabled = !hasMirrorPairs();
    const canDivL = isBalanced && L.uCount === 0 && R.xCount === 0 && (L.xCount === -1 || (Math.abs(L.xCount) > 1 && R.uCount % L.xCount === 0));
    const canDivR = isBalanced && R.uCount === 0 && L.xCount === 0 && (R.xCount === -1 || (Math.abs(R.xCount) > 1 && L.uCount % R.xCount === 0));
    const btnDiv = document.getElementById('btn-divide');
    btnDiv.disabled = !(canDivL || canDivR);

    const divLabelSpan = btnDiv.querySelector('.btn-text-hide');
    if (canDivL) {
      divLabelSpan.textContent = "Dividir ÷" + L.xCount;
    } else if (canDivR) {
      divLabelSpan.textContent = "Dividir ÷" + R.xCount;
    } else {
      divLabelSpan.textContent = "Dividir (÷)";
    }
  }

  window.addEventListener('keydown', e => {
    if (document.getElementById('custom-modal').style.display === 'flex') {
      if (e.key === 'Enter' && !document.getElementById('btn-apply-custom').disabled) {
        document.getElementById('btn-apply-custom').click();
      } else if (e.key === 'Escape') {
        document.getElementById('custom-modal').style.display = 'none';
      }
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); undoLastAction(); }
    else if (e.key.toLowerCase() === 'h') showSmartHint();
    else if (e.key.toLowerCase() === 's' && !document.getElementById('btn-mirror').disabled) cancelMirrorPairs();
    else if (e.key.toLowerCase() === 'd' && !document.getElementById('btn-divide').disabled) divideBothSides();
    else if (e.key.toLowerCase() === 'r') resetCurrentEquation();
  });

  function animateLoop() {
    const stage = document.getElementById('stage');
    const w = stage.clientWidth || window.innerWidth;
    const h = stage.clientHeight || (window.innerHeight - 160);
    const isMobile = w < 620;
    if (fxCanvas.width !== w || fxCanvas.height !== h) { fxCanvas.width = w; fxCanvas.height = h; }
    updateParticles();

    angularVelocity = (angularVelocity + (targetAngle - currentAngle) * 0.085) * 0.78;
    currentAngle += angularVelocity;

    const cx = w / 2, pivotY = isMobile ? h * 0.74 : h * 0.69;
    const beamHalfLen = isMobile ? Math.max(85, w * 0.245) : Math.min(w * 0.29, 285);
    const panWidth = isMobile ? Math.min(188, w * 0.44) : 320;
    const stemHeight = isMobile ? 34 : 44;

    const rod = document.getElementById('pillar-rod');
    rod.setAttribute('x', cx - 9); rod.setAttribute('y', pivotY); rod.setAttribute('height', Math.max(10, (h - 24) - pivotY));
    document.getElementById('pillar-neck').setAttribute('d', "M " + (cx - 22) + " " + (h - 24) + " L " + (cx + 22) + " " + (h - 24) + " L " + (cx + 13) + " " + (h - 40) + " L " + (cx - 13) + " " + (h - 40) + " Z");
    document.getElementById('pillar-base-top').setAttribute('d', "M " + (cx - 82) + " " + (h - 12) + " L " + (cx + 82) + " " + (h - 12) + " L " + (cx + 55) + " " + (h - 26) + " L " + (cx - 55) + " " + (h - 26) + " Z");
    const baseBot = document.getElementById('pillar-base-bottom');
    baseBot.setAttribute('x', cx - 90); baseBot.setAttribute('y', h - 12); baseBot.setAttribute('width', 180);

    const arcRadius = isMobile ? 52 : 70;
    document.getElementById('angle-arc').setAttribute('d', "M " + (cx - arcRadius) + " " + pivotY + " A " + arcRadius + " " + arcRadius + " 0 0 1 " + (cx + arcRadius) + " " + pivotY);
    const plumb = document.getElementById('center-plumb');
    plumb.setAttribute('x1', cx); plumb.setAttribute('y1', pivotY - (isMobile ? 65 : 90)); plumb.setAttribute('x2', cx); plumb.setAttribute('y2', pivotY);

    const rad = (currentAngle * Math.PI) / 180, cos = Math.cos(rad), sin = Math.sin(rad);
    const leftTipX = cx - beamHalfLen * cos, leftTipY = pivotY - beamHalfLen * sin;
    const rightTipX = cx + beamHalfLen * cos, rightTipY = pivotY + beamHalfLen * sin;
    const leftPanX = leftTipX, leftPanY = leftTipY - stemHeight;
    const rightPanX = rightTipX, rightPanY = rightTipY - stemHeight;

    const beamBar = document.getElementById('beam-bar');
    beamBar.setAttribute('x', cx - beamHalfLen - 14); beamBar.setAttribute('y', pivotY - 7);
    beamBar.setAttribute('width', (beamHalfLen + 14) * 2);
    beamBar.setAttribute('transform', "rotate(" + currentAngle + ", " + cx + ", " + pivotY + ")");

    const needleLen = isMobile ? 48 : 64;
    const needleTipX = cx + needleLen * sin, needleTipY = pivotY - needleLen * cos;
    document.getElementById('beam-needle').setAttribute('points', needleTipX + "," + needleTipY + " " + (cx - 6 * cos) + "," + (pivotY - 6 * sin) + " " + (cx + 6 * cos) + "," + (pivotY + 6 * sin));

    document.getElementById('left-rivet').setAttribute('cx', leftTipX); document.getElementById('left-rivet').setAttribute('cy', leftTipY);
    document.getElementById('right-rivet').setAttribute('cx', rightTipX); document.getElementById('right-rivet').setAttribute('cy', rightTipY);

    ['left', 'right'].forEach(side => {
      const tx = side === 'left' ? leftTipX : rightTipX, ty = side === 'left' ? leftTipY : rightTipY;
      const px = side === 'left' ? leftPanX : rightPanX, py = side === 'left' ? leftPanY : rightPanY;
      document.getElementById(side + '-stem-outer').setAttribute('x1', tx); document.getElementById(side + '-stem-outer').setAttribute('y1', ty);
      document.getElementById(side + '-stem-outer').setAttribute('x2', px); document.getElementById(side + '-stem-outer').setAttribute('y2', py);
      document.getElementById(side + '-stem-inner').setAttribute('x1', tx); document.getElementById(side + '-stem-inner').setAttribute('y1', ty);
      document.getElementById(side + '-stem-inner').setAttribute('x2', px); document.getElementById(side + '-stem-inner').setAttribute('y2', py);
    });

    document.getElementById('pivot-ring').setAttribute('cx', cx); document.getElementById('pivot-ring').setAttribute('cy', pivotY);
    document.getElementById('pivot-core').setAttribute('cx', cx); document.getElementById('pivot-core').setAttribute('cy', pivotY);

    const panL = document.getElementById('pan-left');
    panL.style.width = panWidth + "px"; panL.style.left = leftPanX + "px"; panL.style.top = leftPanY + "px";
    const panR = document.getElementById('pan-right');
    panR.style.width = panWidth + "px"; panR.style.left = rightPanX + "px"; panR.style.top = rightPanY + "px";

    requestAnimationFrame(animateLoop);
  }

  updateProfileHUD();
  applyEquationToBoard(generateUniqueCampaignEquation());
  requestAnimationFrame(animateLoop);
})();
</script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=False)
