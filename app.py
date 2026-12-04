import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EquilibraX — Laboratorio Algebraico",
    page_icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0%25' y1='0%25' x2='100%25' y2='100%25'%3E%3Cstop offset='0%25' stop-color='%23fde047'/%3E%3Cstop offset='55%25' stop-color='%23eab308'/%3E%3Cstop offset='100%25' stop-color='%23ca8a04'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect x='4' y='8' width='56' height='48' rx='12' fill='url(%23g)' stroke='%23fef08a' stroke-width='3'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='JetBrains Mono, monospace' font-size='34' font-weight='800' font-style='normal' fill='%231e1b04'%3Ex%3C/text%3E%3C/svg%3E",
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
            overscroll-behavior: none !important;
            position: fixed !important;
            inset: 0 !important;
            height: 100dvh !important;
            max-height: 100dvh !important;
            width: 100vw !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            height: 100dvh !important;
            max-height: 100dvh !important;
            overflow: hidden !important;
            background-color: #060913 !important;
        }
        [data-testid="stVerticalBlock"], [data-testid="stElementContainer"], .element-container,
        [data-testid="stCustomComponentV1"], [data-testid="stIFrame"] {
            padding: 0 !important;
            margin: 0 !important;
            gap: 0 !important;
            position: fixed !important;
            inset: 0 !important;
            height: 100dvh !important;
            max-height: 100dvh !important;
            width: 100vw !important;
            overflow: hidden !important;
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
            position: fixed !important;
            inset: 0 !important;
            width: 100vw !important;
            height: 100dvh !important;
            min-height: 100dvh !important;
            max-height: 100dvh !important;
            border: none !important;
            display: block !important;
            overflow: hidden !important;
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
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0%25' y1='0%25' x2='100%25' y2='100%25'%3E%3Cstop offset='0%25' stop-color='%23fde047'/%3E%3Cstop offset='55%25' stop-color='%23eab308'/%3E%3Cstop offset='100%25' stop-color='%23ca8a04'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect x='4' y='8' width='56' height='48' rx='12' fill='url(%23g)' stroke='%23fef08a' stroke-width='3'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='JetBrains Mono, monospace' font-size='34' font-weight='800' font-style='normal' fill='%231e1b04'%3Ex%3C/text%3E%3C/svg%3E">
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
    --accent-violet: #a855f7;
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
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100dvh;
    max-height: 100dvh;
    background-color: #060913;
    background: radial-gradient(circle at 50% 18%, #131e38 0%, #060913 78%);
    color: var(--text-main);
    overflow: hidden;
    overscroll-behavior: none;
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
    max-width: 520px;
    line-height: 1.4;
  }

  .mode-cards {
    display: grid;
    grid-template-columns: repeat(4, minmax(170px, 215px));
    gap: 14px;
    width: 100%;
    max-width: 900px;
    justify-content: center;
  }
  .mode-card {
    position: relative;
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
  .mode-card.mode-fractions {
    border-color: rgba(168, 85, 247, 0.45);
    background: linear-gradient(160deg, rgba(46, 16, 101, 0.55) 0%, rgba(23, 33, 56, 0.85) 100%);
  }
  .mode-card.mode-fractions:hover {
    border-color: #c084fc;
    box-shadow: 0 14px 30px rgba(168, 85, 247, 0.3);
  }
  .new-pill {
    position: absolute;
    top: 10px;
    right: 10px;
    background: linear-gradient(135deg, #9333ea, #c084fc);
    color: #fff;
    font-size: 0.62rem;
    font-weight: 900;
    padding: 2px 7px;
    border-radius: 999px;
    letter-spacing: 0.5px;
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
    width: 450px;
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
    background: linear-gradient(135deg, #1d4ed8, #6d28d9);
    border: 1.5px solid #a5b4fc;
    border-radius: 11px;
    padding: 4px 11px;
    font-weight: 800;
    font-size: 0.78rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    line-height: 1.1;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.32);
  }
  .level-rank-tag {
    font-size: 0.62rem;
    font-weight: 800;
    color: #fde047;
    letter-spacing: 0.3px;
    margin-top: 1px;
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

  .timer-pill {
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.42);
    color: #7dd3fc;
    padding: 5px 10px;
    border-radius: 9px;
    font-size: 0.8rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    transition: all 0.25s ease;
  }
  .timer-pill.warn {
    background: rgba(245, 158, 11, 0.2);
    border-color: #fbbf24;
    color: #fde047;
  }
  .timer-pill.danger {
    background: rgba(244, 63, 94, 0.22);
    border-color: #fb7185;
    color: #fda4af;
  }

  .learn-pill {
    background: rgba(16, 185, 129, 0.15);
    border: 1px solid rgba(52, 211, 153, 0.42);
    color: #6ee7b7;
    padding: 5px 10px;
    border-radius: 9px;
    font-size: 0.75rem;
    font-weight: 800;
    display: none;
    align-items: center;
    gap: 4px;
    white-space: nowrap;
  }
  .btn-flip-all {
    background: linear-gradient(135deg, #be185d 0%, #e11d48 100%);
    border-color: #fda4af;
    color: #fff;
  }
  @keyframes scaleFlip3D {
    0% { transform: perspective(900px) rotateY(0deg) scale(1); }
    45% { transform: perspective(900px) rotateY(90deg) scale(0.95); filter: brightness(1.3); }
    55% { transform: perspective(900px) rotateY(-90deg) scale(0.95); filter: brightness(1.3); }
    100% { transform: perspective(900px) rotateY(0deg) scale(1); }
  }
  .stage.flipping-scale {
    animation: scaleFlip3D 0.62s cubic-bezier(0.22, 1, 0.36, 1);
  }

  /* Vibración suave al tocar el límite exacto (=) en inecuaciones con <= o >= */
  @keyframes boundaryVibrate {
    0%, 100% { transform: translate(0, 0); }
    15% { transform: translate(-2.5px, -1px); }
    30% { transform: translate(2.5px, 1px); }
    45% { transform: translate(-2px, 1px); }
    60% { transform: translate(2px, -1px); }
    75% { transform: translate(-1.5px, 0); }
    90% { transform: translate(1.5px, 0); }
  }
  .stage.boundary-vibrate {
    animation: boundaryVibrate 0.42s ease-in-out;
  }

  .btn-reset-profile {
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.28);
    color: #94a3b8;
    padding: 4px 8px;
    border-radius: 8px;
    font-size: 0.68rem;
    font-weight: 700;
  }
  .btn-reset-profile:hover {
    border-color: #fb7185;
    color: #fecdd3;
  }
  .structure-chip-hud {
    background: rgba(14, 165, 233, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.42);
    color: #bae6fd;
    padding: 4px 10px;
    border-radius: 9px;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.2px;
    white-space: nowrap;
    max-width: 310px;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .structure-chip-hud.frac-tone {
    background: rgba(168, 85, 247, 0.16);
    border-color: rgba(192, 132, 252, 0.45);
    color: #e9d5ff;
  }
  .structure-chip-hud.custom-tone {
    background: rgba(16, 185, 129, 0.14);
    border-color: rgba(52, 211, 153, 0.45);
    color: #a7f3d0;
  }
  .mode-badge-hud {
    background: rgba(168, 85, 247, 0.16);
    border: 1px solid rgba(192, 132, 252, 0.45);
    color: #e9d5ff;
    padding: 4px 8px;
    border-radius: 8px;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.3px;
    display: none;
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
  .btn-mult { background: linear-gradient(135deg, #7e22ce 0%, #a855f7 100%); border-color: #d8b4fe; color: #fff; }
  .btn-hint { background: linear-gradient(135deg, #b45309 0%, #d97706 100%); border-color: #fbbf24; color: #fff; }
  .btn-solution { background: linear-gradient(135deg, #be123c 0%, #e11d48 100%); border-color: #fda4af; color: #fff; }
  .btn-primary { background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%); border-color: #60a5fa; color: #fff; }
  .btn-edit { background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%); border-color: #38bdf8; color: #fff; }
  #btn-notebook-toggle { display: none; }

  .main-arena { position: relative; flex: 1; display: flex; width: 100%; overflow: hidden; z-index: 5; }
  .stage { position: relative; flex: 1; height: 100%; overflow: hidden; }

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
    min-width: 310px;
  }
  .eq-term-left {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.62rem;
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
    font-size: 1.62rem;
    font-weight: 800;
    color: #ffffff;
    text-align: left;
    padding-left: 14px;
    white-space: nowrap;
  }
  .op-eq { color: #34d399; }
  .op-neq { color: #fb7185; }
  .op-ineq { color: #fbbf24; }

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
  .portal-pill.threshold-hit {
    background: rgba(245, 158, 11, 0.25);
    border-color: #fbbf24;
    color: #fde047;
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
    height: auto;
    border-radius: 16px 16px 6px 6px;
    border: 2px dashed rgba(148, 163, 184, 0.24);
    background: linear-gradient(180deg, rgba(30, 41, 59, 0.18) 0%, rgba(13, 19, 34, 0.72) 100%);
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: center;
    gap: 8px;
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
    align-items: flex-end;
    align-content: flex-start;
    justify-content: center;
    gap: 6px;
  }

  .pan-plate {
    position: absolute; bottom: -12px; left: -10px; right: -10px; height: 12px;
    background: linear-gradient(180deg, #cbd5e1 0%, #64748b 50%, #1e293b 100%);
    border-radius: 4px 4px 12px 12px;
  }

  .box {
    width: 44px;
    height: 44px;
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
    transition: transform 0.14s ease, box-shadow 0.14s ease, outline 0.12s ease;
  }
  .box:hover { transform: translateY(-3px) scale(1.06); z-index: 30; }
  .box.merge-target {
    outline: 3px solid #34d399 !important;
    box-shadow: 0 0 24px rgba(52, 211, 153, 0.9) !important;
    transform: scale(1.08) !important;
    z-index: 32;
  }
  .box.hint-glow { animation: pulseHint 0.9s infinite alternate; }
  @keyframes pulseHint {
    from { box-shadow: 0 0 4px #fbbf24; transform: scale(1); }
    to { box-shadow: 0 0 24px #fbbf24, 0 0 0 3px #fef08a; transform: scale(1.1); }
  }

  .box-x {
    width: 76px;
    height: 48px;
    background: linear-gradient(145deg, #fde047 0%, #eab308 55%, #ca8a04 100%);
    color: #1e1b04;
    border: 1.5px solid #fef08a;
    font-family: 'JetBrains Mono', monospace;
    font-style: normal;
    font-size: 1.48rem;
    box-shadow: 0 4px 12px rgba(0,0,0,0.45);
  }
  .box-pos {
    width: 44px;
    height: 44px;
    background: linear-gradient(145deg, #60a5fa 0%, #2563eb 60%, #1d4ed8 100%);
    color: #ffffff;
    border: 1.5px solid #93c5fd;
    box-shadow: 0 4px 10px rgba(0,0,0,0.4);
  }

  .box-frac-x {
    width: 38px;
    height: 48px;
    background: linear-gradient(145deg, rgba(253, 224, 71, 0.9) 0%, rgba(202, 138, 4, 0.96) 100%);
    color: #1e1b04;
    border: 2px dashed #fef08a;
    font-family: 'JetBrains Mono', monospace;
    font-style: normal;
    font-size: 0.86rem;
    font-weight: 900;
    box-shadow: 0 4px 12px rgba(234, 179, 8, 0.35);
  }
  .box-frac-pos {
    width: 44px;
    height: 22px;
    border-radius: 7px;
    background: linear-gradient(145deg, #38bdf8 0%, #0284c7 100%);
    color: #ffffff;
    border: 1.5px dashed #bae6fd;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 900;
    box-shadow: 0 3px 8px rgba(2, 132, 199, 0.4);
  }

  @keyframes balloonFloat {
    0%, 100% { transform: translateY(0px) rotate(-2deg); }
    50% { transform: translateY(-5px) rotate(2deg); }
  }

  .box-neg {
    width: 44px;
    height: 48px;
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

  .box-frac-neg {
    width: 31px;
    height: 34px;
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #f5d0fe 0%, #c026d3 55%, #701a75 100%);
    color: #ffffff;
    border: 1.5px dashed #fae8ff;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.64rem;
    font-weight: 900;
    box-shadow: 0 -3px 10px rgba(192, 38, 211, 0.45);
    animation: balloonFloat 2.3s ease-in-out infinite;
    margin-bottom: 10px;
  }
  .box-frac-neg::after {
    content: "";
    position: absolute;
    bottom: -12px;
    left: 50%;
    width: 1.5px;
    height: 9px;
    background: rgba(245, 208, 254, 0.8);
    transform: translateX(-50%);
  }

  .box-nx {
    width: 66px;
    height: 68px;
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #fed7aa 0%, #f97316 52%, #9a3412 100%);
    color: #ffffff;
    border: 1.5px solid #ffedd5;
    font-family: 'JetBrains Mono', monospace;
    font-style: normal;
    font-size: 1.42rem;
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

  .box-frac-nx {
    width: 46px;
    height: 48px;
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #fed7aa 0%, #ea580c 55%, #7c2d12 100%);
    color: #ffffff;
    border: 2px dashed #ffedd5;
    font-family: 'JetBrains Mono', monospace;
    font-style: normal;
    font-size: 0.78rem;
    font-weight: 900;
    box-shadow: 0 -4px 14px rgba(234, 88, 12, 0.45);
    animation: balloonFloat 2.2s ease-in-out infinite;
    margin-bottom: 10px;
  }
  .box-frac-nx::after {
    content: "";
    position: absolute;
    bottom: -13px;
    left: 50%;
    width: 1.5px;
    height: 9px;
    background: rgba(254, 215, 170, 0.8);
    transform: translateX(-50%);
  }

  .box-neg:hover, .box-nx:hover, .box-frac-neg:hover, .box-frac-nx:hover {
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
  .log-item.check-step {
    border-color: rgba(52, 211, 153, 0.65);
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.42), rgba(15, 23, 42, 0.9));
  }
  .log-meta { font-size: 0.7rem; color: var(--text-muted); margin-bottom: 2px; font-weight: 600; line-height: 1.3; }
  .log-math { font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; font-weight: 800; color: #fff; line-height: 1.4; }
  .log-subline { font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; font-weight: 700; color: #6ee7b7; margin-top: 6px; line-height: 1.35; }
  .log-subline-title { font-family: 'Outfit', sans-serif; font-size: 0.72rem; font-weight: 700; color: #94a3b8; display: block; margin-bottom: 1px; }

  .dock-bar {
    position: relative; z-index: 30; min-height: 96px; padding: 8px 16px;
    padding-bottom: max(8px, env(safe-area-inset-bottom));
    background: var(--bg-panel); border-top: 1px solid var(--border-subtle);
    display: flex; justify-content: center; align-items: center; gap: 14px; flex-shrink: 0;
  }
  .tray-spawners {
    display: flex; align-items: center; gap: 11px; background: rgba(30, 41, 59, 0.68);
    padding: 7px 14px; border-radius: 14px; border: 1px solid var(--border-subtle);
    overflow-x: auto;
  }
  .tray-info { font-size: 0.72rem; color: var(--text-muted); max-width: 130px; line-height: 1.25; }
  .tray-slot { display: flex; flex-direction: column; align-items: center; gap: 2px; }
  .tray-slot span { font-size: 0.63rem; font-weight: 800; color: var(--text-muted); }
  .tray-slot .box-neg, .tray-slot .box-nx, .tray-slot .box-frac-neg { animation: none; margin-bottom: 6px; }
  .tray-slot .box-x { width: 58px; height: 38px; font-size: 1.2rem; }
  .tray-slot .box-frac-x { width: 29px; height: 38px; font-size: 0.75rem; }
  .tray-slot .box-pos { width: 36px; height: 36px; font-size: 0.9rem; }
  .tray-slot .box-frac-pos { width: 36px; height: 18px; font-size: 0.65rem; }
  .tray-slot .box-neg { width: 36px; height: 38px; }
  .tray-slot .box-frac-neg { width: 26px; height: 28px; font-size: 0.58rem; }
  .tray-slot .box-nx { width: 46px; height: 48px; font-size: 1.1rem; }
  .tray-divider { width: 1px; height: 42px; background: rgba(148, 163, 184, 0.22); }

  .trash-bin {
    width: 185px; height: 68px; border: 2px dashed rgba(148, 163, 184, 0.34);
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
    padding: 24px 28px; text-align: center; max-width: 390px; width: 100%;
  }
  .stars-row { font-size: 2.2rem; letter-spacing: 5px; margin-bottom: 8px; }
  .victory-sol { font-family: 'JetBrains Mono', monospace; font-size: 1.8rem; font-weight: 900; color: #34d399; margin: 4px 0 6px 0; }
  .victory-dec { font-size: 0.85rem; color: #7dd3fc; font-family: 'JetBrains Mono', monospace; margin-bottom: 6px; }
  .victory-stats { display: flex; justify-content: center; gap: 18px; margin: 12px 0 18px 0; font-size: 0.84rem; color: var(--text-muted); }
  .victory-stats strong { font-family: 'JetBrains Mono', monospace; font-size: 1.02rem; font-weight: 900; color: #fbbf24; }
  .btn-continue {
    width: 100%; justify-content: center; padding: 12px 18px; font-size: 0.98rem;
    border-radius: 14px; background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    border-color: #6ee7b7; color: #ffffff;
  }

  .op-dialog-overlay {
    position: fixed; inset: 0; background: rgba(5, 8, 17, 0.82);
    backdrop-filter: blur(6px);
    display: none; align-items: center; justify-content: center; z-index: 180; padding: 16px;
  }
  .op-dialog-card {
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1.5px solid rgba(56, 189, 248, 0.5);
    border-radius: 22px; padding: 22px 24px; width: 390px; max-width: 100%;
    text-align: center; box-shadow: 0 24px 60px rgba(0,0,0,0.75);
  }
  .op-dialog-eq {
    font-family: 'JetBrains Mono', monospace; font-size: 1.25rem; font-weight: 800;
    color: #38bdf8; background: rgba(6, 9, 19, 0.85); border: 1px solid #1e293b;
    padding: 8px 12px; border-radius: 12px; margin: 10px 0 14px 0;
  }
  .op-presets {
    display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; margin-top: 10px;
  }
  .op-preset-btn {
    padding: 5px 10px; font-family: 'JetBrains Mono', monospace; font-size: 0.82rem;
    border-radius: 8px; background: rgba(30, 41, 59, 0.9); border-color: #475569;
  }
  .solve-prompt-bar {
    position: absolute; bottom: 12px; left: 50%; transform: translateX(-50%);
    background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(14, 116, 144, 0.32));
    border: 1.5px solid rgba(56, 189, 248, 0.55); border-radius: 15px; padding: 8px 14px;
    display: flex; align-items: center; gap: 9px; z-index: 60;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.55); max-width: 95%;
    transition: border-color 0.25s ease, background 0.25s ease, box-shadow 0.25s ease;
  }
  .solve-prompt-bar.isolated {
    background: linear-gradient(135deg, rgba(15, 23, 42, 0.97), rgba(6, 78, 59, 0.94));
    border: 2px solid #34d399;
    box-shadow: 0 12px 32px rgba(16, 185, 129, 0.38);
  }
  .solve-prompt-input {
    width: 118px; background: #060913; border: 1.5px solid #34d399; border-radius: 10px;
    padding: 6px 10px; color: #fff; font-family: 'JetBrains Mono', monospace;
    font-size: 1.05rem; font-weight: 800; text-align: center; outline: none;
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

  /* =========================================================
     NUEVA SECCIÓN: TALLER SIMBÓLICO (SIN BALANZA)
     ========================================================= */
  .mode-cards {
    grid-template-columns: repeat(5, minmax(150px, 195px));
    max-width: 1030px;
  }
  .mode-card.mode-symbolic {
    border-color: rgba(16, 185, 129, 0.5);
    background: linear-gradient(160deg, rgba(6, 78, 59, 0.55) 0%, rgba(23, 33, 56, 0.88) 100%);
  }
  .mode-card.mode-symbolic:hover {
    border-color: #34d399;
    box-shadow: 0 14px 30px rgba(16, 185, 129, 0.3);
  }

  .symbolic-arena {
    position: absolute;
    inset: 0;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    padding: 16px 18px 86px 18px;
    overflow-y: auto;
    z-index: 28;
    background: radial-gradient(circle at 50% 25%, rgba(16, 185, 129, 0.08) 0%, rgba(6, 9, 19, 0.96) 78%);
  }
  .symbolic-arena.active {
    display: flex;
  }

  .sym-header-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
    max-width: 780px;
    margin-bottom: 10px;
    gap: 10px;
    flex-wrap: wrap;
  }
  .sym-badge {
    background: rgba(16, 185, 129, 0.16);
    border: 1px solid rgba(52, 211, 153, 0.45);
    color: #6ee7b7;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 800;
  }
  .sym-level-pills {
    display: flex;
    gap: 6px;
  }
  .sym-lvl-btn {
    padding: 5px 10px;
    font-size: 0.74rem;
    border-radius: 8px;
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid #334155;
    color: #94a3b8;
  }
  .sym-lvl-btn.active {
    background: linear-gradient(135deg, #059669, #10b981);
    border-color: #6ee7b7;
    color: #fff;
  }

  .sym-workspace-card {
    width: 100%;
    max-width: 780px;
    background: rgba(13, 19, 34, 0.92);
    border: 1.5px solid rgba(56, 189, 248, 0.35);
    border-radius: 22px;
    padding: 20px 22px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55);
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 16px;
  }

  .sym-instruction {
    font-size: 0.84rem;
    color: #cbd5e1;
    text-align: center;
    line-height: 1.4;
  }
  .sym-instruction strong {
    color: #38bdf8;
  }

  .sym-equation-stage {
    width: 100%;
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    gap: 12px;
    background: rgba(6, 9, 19, 0.92);
    border: 1.5px solid rgba(148, 163, 184, 0.25);
    border-radius: 18px;
    padding: 18px 14px;
    min-height: 108px;
    position: relative;
  }

  .sym-side-zone {
    min-height: 68px;
    border-radius: 14px;
    border: 2px dashed rgba(148, 163, 184, 0.22);
    background: rgba(15, 23, 42, 0.55);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 10px 12px;
    transition: all 0.16s ease;
  }
  .sym-side-zone.drop-target {
    border-color: #fbbf24;
    background: rgba(251, 191, 36, 0.12);
    box-shadow: 0 0 20px rgba(251, 191, 36, 0.25);
  }

  .sym-equals-pillar {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 0 6px;
  }
  .sym-equals-sign {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2.3rem;
    font-weight: 900;
    color: #34d399;
    line-height: 1;
  }
  .sym-equals-hint {
    font-size: 0.62rem;
    font-weight: 800;
    color: #64748b;
    margin-top: 4px;
    text-transform: uppercase;
  }

  .sym-term-chip {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.38rem;
    font-weight: 800;
    padding: 9px 15px;
    border-radius: 12px;
    cursor: grab;
    user-select: none;
    -webkit-user-select: none;
    touch-action: none;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: transform 0.14s ease, box-shadow 0.14s ease;
    position: relative;
  }
  .sym-term-chip:hover {
    transform: translateY(-2px) scale(1.04);
  }
  .sym-term-chip.term-x {
    background: linear-gradient(135deg, rgba(234, 179, 8, 0.22), rgba(202, 138, 4, 0.35));
    border: 1.5px solid #facc15;
    color: #fef08a;
    box-shadow: 0 6px 16px rgba(234, 179, 8, 0.2);
  }
  .sym-term-chip.term-u {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.22), rgba(37, 99, 235, 0.35));
    border: 1.5px solid #60a5fa;
    color: #dbeafe;
    box-shadow: 0 6px 16px rgba(59, 130, 246, 0.2);
  }
  .sym-term-chip.term-zero {
    background: rgba(30, 41, 59, 0.5);
    border: 1px dashed #475569;
    color: #64748b;
    cursor: default;
  }
  .sym-term-chip.term-zero:hover {
    transform: none;
  }
  .sym-move-arrow {
    font-size: 0.72rem;
    opacity: 0.75;
    background: rgba(255,255,255,0.1);
    padding: 2px 5px;
    border-radius: 6px;
  }

  .sym-ops-toolbar {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px;
    width: 100%;
    padding-top: 4px;
  }
  .sym-op-btn {
    padding: 9px 14px;
    font-size: 0.84rem;
    border-radius: 12px;
    font-weight: 800;
  }

  .sym-inline-op-box {
    width: 100%;
    background: rgba(15, 23, 42, 0.92);
    border: 1.5px solid rgba(56, 189, 248, 0.45);
    border-radius: 14px;
    padding: 12px 14px;
    display: none;
    flex-direction: column;
    align-items: center;
    gap: 10px;
  }
  .sym-inline-op-box.open {
    display: flex;
  }

  .sym-ghost-pill {
    position: fixed;
    pointer-events: none;
    z-index: 9999;
    display: none;
    transform: translate(-50%, -50%);
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.25rem;
    font-weight: 900;
    padding: 8px 14px;
    border-radius: 12px;
    background: #1e293b;
    border: 2px solid #38bdf8;
    color: #fff;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.65);
  }
  .sym-ghost-pill.flipped {
    background: #78350f;
    border-color: #fbbf24;
    color: #fef08a;
  }

  .mode-card.mode-ineq {
    border-color: rgba(251, 191, 36, 0.52);
    background: linear-gradient(160deg, rgba(120, 53, 15, 0.45) 0%, rgba(23, 33, 56, 0.88) 100%);
  }
  .mode-card.mode-ineq:hover {
    border-color: #fbbf24;
    box-shadow: 0 14px 30px rgba(251, 191, 36, 0.28);
  }
  .ineq-number-line {
    margin: 10px 0 6px 0;
    padding: 8px 10px;
    border-radius: 12px;
    background: rgba(6, 9, 19, 0.88);
    border: 1px solid rgba(148, 163, 184, 0.25);
  }
  .ineq-number-line svg {
    width: 100%;
    height: 46px;
    display: block;
  }

  .mode-card.mode-traps {
    border-color: rgba(244, 63, 94, 0.5);
    background: linear-gradient(160deg, rgba(136, 19, 55, 0.45) 0%, rgba(23, 33, 56, 0.88) 100%);
  }
  .mode-card.mode-traps:hover {
    border-color: #fb7185;
    box-shadow: 0 14px 30px rgba(244, 63, 94, 0.28);
  }
  .sym-frac-breakdown {
    width: 100%;
    display: none;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    background: rgba(88, 28, 135, 0.24);
    border: 1px solid rgba(192, 132, 252, 0.4);
    border-radius: 12px;
    padding: 8px 14px;
    font-size: 0.78rem;
    color: #f3e8ff;
  }
  .sym-frac-breakdown.visible {
    display: flex;
  }
  .sym-mcm-tag {
    font-family: 'JetBrains Mono', monospace;
    font-weight: 800;
    background: rgba(168, 85, 247, 0.28);
    border: 1px solid rgba(216, 180, 254, 0.5);
    color: #fff;
    padding: 3px 9px;
    border-radius: 8px;
    cursor: pointer;
  }
  .sym-mcm-tag:hover {
    background: rgba(168, 85, 247, 0.45);
  }

  .sym-term-chip.merging-glow {
    outline: 3px solid #34d399 !important;
    box-shadow: 0 0 24px rgba(52, 211, 153, 0.95) !important;
    transform: scale(1.09) !important;
    z-index: 20;
  }
  .op-live-preview {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    font-weight: 800;
    color: #34d399;
    background: rgba(6, 78, 59, 0.35);
    border: 1px solid rgba(52, 211, 153, 0.45);
    padding: 6px 12px;
    border-radius: 10px;
    margin-top: 8px;
    display: none;
  }

  @media (max-width: 900px) {
    .mode-cards { grid-template-columns: 1fr; max-width: 370px; gap: 10px; }
    .mode-card { display: flex; align-items: center; text-align: left; gap: 14px; padding: 13px 16px; }
    .mode-card .icon { font-size: 1.8rem; margin-bottom: 0; }
    .app-logo-badge { width: 66px; height: 66px; font-size: 2.2rem; margin-bottom: 10px; }
    .app-title { font-size: 1.95rem; }
    .app-subtitle { font-size: 0.86rem; margin-bottom: 16px; }

    .hud-top { flex-wrap: wrap; padding: 6px 10px; gap: 6px; }
    .player-profile { order: 1; width: 100%; justify-content: space-between; gap: 6px; }
    .xp-box { flex: 1; min-width: 66px; }
    .structure-chip-hud { max-width: 175px; font-size: 0.66rem; padding: 3px 8px; }

    .toolbar { order: 2; width: 100%; justify-content: space-between; overflow-x: auto; padding-top: 2px; }
    .toolbar button { padding: 6px 8px; font-size: 0.74rem; flex: 1; }
    .btn-text-hide { display: none; }
    #btn-notebook-toggle { display: flex; }

    .eq-board-center {
      top: 8px;
      padding: 5px 14px;
      min-width: 245px;
    }
    .eq-term-left { font-size: 1.2rem; padding-right: 10px; }
    .eq-operator { font-size: 1.45rem; width: 26px; }
    .eq-term-right { font-size: 1.2rem; padding-left: 10px; }
    .portal-pill { top: 52px; font-size: 0.65rem; padding: 3px 10px; }
    .floating-toast { top: 82px; font-size: 0.78rem; }

    .notebook-panel {
      position: fixed; top: 0; right: 0; bottom: 0; width: 270px; max-width: 82vw;
      transform: translateX(100%); z-index: 120;
    }
    .notebook-panel.open { transform: translateX(0); }

    .pan-zone { min-height: 140px; padding: 8px 6px 10px 6px; }
    .box { width: 34px; height: 34px; font-size: 0.86rem; border-radius: 8px; }
    .box-x { width: 56px; height: 38px; font-size: 1.15rem; }
    .box-frac-x { width: 28px; height: 38px; font-size: 0.68rem; }
    .box-pos { width: 34px; height: 34px; }
    .box-frac-pos { width: 34px; height: 17px; font-size: 0.6rem; border-radius: 5px; }
    .box-neg { width: 34px; height: 37px; border-radius: 50%; margin-bottom: 8px; }
    .box-frac-neg { width: 24px; height: 26px; font-size: 0.54rem; margin-bottom: 8px; }
    .box-nx { width: 48px; height: 50px; border-radius: 50%; font-size: 1.1rem; margin-bottom: 8px; }
    .box-frac-nx { width: 34px; height: 36px; font-size: 0.64rem; margin-bottom: 8px; }

    .dock-bar { min-height: 78px; padding: 6px 10px; gap: 8px; }
    .tray-info { display: none; }
    .tray-spawners { padding: 6px 10px; gap: 8px; flex: 1; justify-content: space-around; }
    .trash-bin { width: 76px; height: 56px; flex-direction: column; gap: 2px; font-size: 0.65rem; text-align: center; padding: 4px; }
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
          <p>Ecuaciones enteras únicas que suben de nivel mientras ganas XP.</p>
        </div>
      </div>
      <div class="mode-card" id="mode-academy" role="button" tabindex="0">
        <div class="icon">🎓</div>
        <div>
          <h3>Academia Guiada</h3>
          <p>10 retos diseñados paso a paso, desde nivel básico hasta globos negativos.</p>
        </div>
      </div>
      <div class="mode-card mode-fractions" id="mode-fractions" role="button" tabindex="0">
        <span class="new-pill">NUEVO</span>
        <div class="icon">🧩</div>
        <div>
          <h3>Laboratorio Fracciones</h3>
          <p>Medias pesas (1/2), tercios (1/3), globos fraccionarios y soluciones exactas a/b.</p>
        </div>
      </div>
      <div class="mode-card mode-symbolic" id="mode-symbolic" role="button" tabindex="0">
        <span class="new-pill" style="background:linear-gradient(135deg,#059669,#10b981);">SIN BALANZA</span>
        <div class="icon">✍️</div>
        <div>
          <h3>Taller Simbólico</h3>
          <p>Sin balanza: mueve términos de lado cambiando signo, multiplica y divide paso a paso.</p>
        </div>
      </div>
      <div class="mode-card" id="mode-custom" role="button" tabindex="0">
        <div class="icon">🛠️</div>
        <div>
          <h3>Crear Ecuación</h3>
          <p>Escribe tu ecuación (con enteros o fracciones como 1/2x + 1 = 5/2).</p>
        </div>
      </div>
      <div class="mode-card mode-traps" id="mode-traps" role="button" tabindex="0">
        <span class="new-pill" style="background:linear-gradient(135deg,#e11d48,#f43f5e);">TRAMPAS</span>
        <div class="icon">🪤</div>
        <div>
          <h3>Errores Frecuentes</h3>
          <p>Retos trampa: -2x = 8, x a la derecha, restas negativas y fracciones.</p>
        </div>
      </div>
      <div class="mode-card mode-ineq" id="mode-ineq" role="button" tabindex="0">
        <span class="new-pill" style="background:linear-gradient(135deg,#d97706,#fbbf24);color:#1e1b04;">NUEVO</span>
        <div class="icon">📐</div>
        <div>
          <h3>Inecuaciones</h3>
          <p>Desigualdades (&lt;, &gt;, ≤, ≥), giro por signo negativo y recta real.</p>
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
          Soporta enteros y fracciones (ej. <code>3x - 2 = x + 6</code>, <code>2x + 1 = 4</code> o <code>1/2x + 1 = 5/2</code>):
        </div>
        <input type="text" id="custom-eq-input" class="custom-input-text" value="2x + 1 = 4" placeholder="Ej: 1/2x + 1 = 5/2" autocomplete="off" spellcheck="false" />
      </div>

      <div id="panel-steppers" style="display:none;">
        <div class="stepper-grid">
          <div class="stepper-side">
            <div style="font-size:0.74rem; font-weight:800; color:#94a3b8;">PLATILLO IZQUIERDO</div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="lx" data-delta="-0.5">−</button>
              <span class="stepper-val" id="val-lx">2x</span>
              <button class="stepper-btn" data-step="lx" data-delta="0.5">+</button>
            </div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="lu" data-delta="-0.5">−</button>
              <span class="stepper-val" id="val-lu">+1</span>
              <button class="stepper-btn" data-step="lu" data-delta="0.5">+</button>
            </div>
          </div>
          <div class="stepper-side">
            <div style="font-size:0.74rem; font-weight:800; color:#94a3b8;">PLATILLO DERECHO</div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="rx" data-delta="-0.5">−</button>
              <span class="stepper-val" id="val-rx">0x</span>
              <button class="stepper-btn" data-step="rx" data-delta="0.5">+</button>
            </div>
            <div class="stepper-row">
              <button class="stepper-btn" data-step="ru" data-delta="-0.5">−</button>
              <span class="stepper-val" id="val-ru">+4</span>
              <button class="stepper-btn" data-step="ru" data-delta="0.5">+</button>
            </div>
          </div>
        </div>
      </div>

      <div class="custom-preview-box">
        <div class="custom-preview-eq" id="custom-preview-eq">2x + 1 = 4</div>
        <div class="custom-preview-status" id="custom-preview-status" style="color:#34d399;">✅ Válida · Solución: x = 3/2</div>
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
      <div class="level-badge" id="level-badge">
        <span style="font-size: 0.56rem; color: #c7d2fe;">NIVEL <span id="player-lvl" style="font-size: 0.96rem; color: #ffffff;">1</span></span>
        <span class="level-rank-tag" id="rank-name">🌱 Semilla</span>
      </div>
      <div class="xp-box">
        <div class="xp-labels">
          <span id="rank-label-sub">Puntos</span>
          <span id="xp-text">0/300</span>
        </div>
        <div class="xp-bar-bg">
          <div class="xp-bar-fill" id="xp-bar-fill"></div>
        </div>
      </div>
      <div class="timer-pill" id="timer-pill" title="Tiempo restante (60 pts máx., -1 pt/s, mínimo 10 pts al resolver)">⏱️ <span id="timer-val">60s</span></div>
      <div class="learn-pill" id="learn-pill" title="Modo de aprendizaje guiado sin presión de reloj">🎓 Sin reloj</div>
      <div class="streak-pill" title="Racha">🔥<span id="streak-val">0</span></div>
      <span id="structure-chip-hud" class="structure-chip-hud">Nivel 1 · Primer equilibrio</span>
      <button id="btn-reset-profile" class="btn-reset-profile" title="Reiniciar perfil y empezar desde nivel 1 (0 XP)">↺ 0</button>

      <span id="mode-badge-hud" class="mode-badge-hud">🧩 FRACCIONES</span>
    </div>

    <div class="toolbar">
      <button id="btn-undo" disabled title="Deshacer (Ctrl+Z)">↩️ <span class="btn-text-hide">Deshacer</span></button>
      <button id="btn-mirror" class="btn-mirror" title="Simplificar piezas iguales a ambos lados (S)">⚡ <span class="btn-text-hide">Simplificar</span></button>
      <button id="btn-flip-all" class="btn-flip-all" title="Cambiar el signo de toda la ecuación (I)">🔄 <span class="btn-text-hide">± Signos</span></button>
      <button id="btn-divide" class="btn-divide" title="Dividir ambos lados entre un número (D)">➗ <span class="btn-text-hide">Dividir</span></button>
      <button id="btn-mult" class="btn-mult" title="Multiplicar ambos lados por un número (M)">✖️ <span class="btn-text-hide">Multiplicar</span></button>
      <button id="btn-solve-x" class="btn-continue" style="width:auto; padding:7px 11px; font-size:0.78rem; border-radius:10px;" title="Introducir solución en cualquier momento">🎯 <span id="btn-solve-x-label">x = ?</span></button>
      <button id="btn-hint" class="btn-hint" title="Pista (H)">💡 <span class="btn-text-hide">Pista</span></button>
      <button id="btn-solution" class="btn-solution" title="Rendirse y ver solución paso a paso">🏳️ <span class="btn-text-hide">Solución</span></button>
      <button id="btn-edit-eq" class="btn-edit" title="Escribir ecuación propia">✏️ <span class="btn-text-hide">Crear</span></button>
      <button id="btn-notebook-toggle" title="Cuaderno de pasos">📒</button>
      <button id="btn-reset" title="Reiniciar (R)">🔄</button>
      <button id="btn-next" class="btn-primary" title="Siguiente ecuación">🎲 <span class="btn-text-hide">Nueva</span></button>
      <button id="btn-sound" title="Audio">🔊</button>
    </div>
  </div>

  <div class="sym-ghost-pill" id="sym-ghost-pill">+3 → -3</div>

  <div class="main-arena">
    <div class="stage" id="stage">
      <canvas id="fx-canvas"></canvas>

      <!-- SECCIÓN NUEVA: TALLER SIMBÓLICO SIN BALANZA -->
      <div class="symbolic-arena" id="symbolic-arena">
        <div class="sym-header-bar">
          <div class="sym-badge" id="sym-topic-badge">✍️ Taller Simbólico · Paso a paso sin balanza</div>
          <div class="sym-level-pills">
            <button type="button" class="sym-lvl-btn active" data-symlvl="1">1. Básicas</button>
            <button type="button" class="sym-lvl-btn" data-symlvl="2">2. Dos lados</button>
            <button type="button" class="sym-lvl-btn" data-symlvl="3">3. Fracciones</button>
            <button type="button" class="sym-lvl-btn" data-symlvl="4">4. Trampas</button>
          </div>
        </div>

        <div class="sym-workspace-card">
          <div class="sym-instruction" id="sym-instruction">
            Arrastra o toca un término para cruzar <strong>=</strong> (atajos: <strong>X</strong> mueve x, <strong>U</strong> mueve número, <strong>S</strong> agrupa, <strong>D</strong> divide, <strong>M</strong> multiplica).
          </div>
          <div class="sym-frac-breakdown" id="sym-frac-breakdown">
            <span id="sym-frac-detail">🧩 Denominadores detectados</span>
            <button type="button" class="sym-mcm-tag" id="sym-btn-apply-mcm" title="Multiplicar ambos lados por el MCM">✖️ Aplicar MCM</button>
          </div>

          <div class="sym-equation-stage" id="sym-equation-stage">
            <div class="sym-side-zone" id="sym-left-zone" data-side="left"></div>
            <div class="sym-equals-pillar">
              <div class="sym-equals-sign">=</div>
              <div class="sym-equals-hint">cambia signo</div>
            </div>
            <div class="sym-side-zone" id="sym-right-zone" data-side="right"></div>
          </div>

          <div class="sym-ops-toolbar">
            <button type="button" class="sym-op-btn btn-mirror" id="sym-btn-simplify">➕ Agrupar términos semejantes</button>
            <button type="button" class="sym-op-btn btn-flip-all" id="sym-btn-sign">🔄 Cambiar signo (× -1)</button>
            <button type="button" class="sym-op-btn btn-divide" id="sym-btn-div">➗ Dividir ambos lados</button>
            <button type="button" class="sym-op-btn btn-mult" id="sym-btn-mul">✖️ Multiplicar ambos lados</button>
          </div>

          <div class="sym-inline-op-box" id="sym-inline-op-box">
            <div style="font-size:0.82rem; font-weight:800; color:#bae6fd;" id="sym-inline-op-title">➗ Dividir ambos lados entre:</div>
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; justify-content:center;">
              <span id="sym-inline-op-sym" style="font-family:'JetBrains Mono',monospace; font-size:1.25rem; font-weight:900; color:#38bdf8;">÷</span>
              <input type="text" id="sym-inline-op-input" class="custom-input-text" style="width:120px; font-size:1.1rem; padding:6px 10px;" placeholder="ej: 2" autocomplete="off" spellcheck="false" />
              <button type="button" class="btn-continue" id="sym-inline-op-apply" style="width:auto; padding:7px 14px; font-size:0.82rem; border-radius:10px;">Aplicar ✓</button>
              <button type="button" id="sym-inline-op-cancel" style="padding:7px 10px;">✕</button>
            </div>
            <div class="op-presets" id="sym-inline-presets"></div>
            <div class="op-live-preview" id="sym-inline-preview"></div>
            <div id="sym-inline-feedback" style="font-size:0.76rem; font-weight:700; color:#fb7185;"></div>
          </div>
        </div>
      </div>

      <!-- Ecuación centrada en la pantalla con el '=' sobre la línea divisoria -->
      <div class="eq-board-center">
        <div class="eq-term-left" id="eq-left">2x + 3</div>
        <div class="eq-operator op-eq" id="eq-sign">=</div>
        <div class="eq-term-right" id="eq-right">x + 6</div>
      </div>

      <div class="portal-line" id="portal-line"></div>
      <div class="portal-pill" id="portal-pill">⚡ Cruzar '=' cambia pesa ↔ globo</div>
      <div class="floating-toast" id="floating-toast">Mensaje</div>

      <!-- Barra interactiva permanente para introducir la solución en cualquier momento -->
      <div class="solve-prompt-bar" id="solve-prompt-bar">
        <span style="font-weight:800; font-size:0.83rem; color:#bae6fd;" id="solve-prompt-label">🎯 ¿Cuánto vale x?</span>
        <span id="solve-prompt-prefix" style="font-family:'JetBrains Mono',monospace; font-weight:900; font-size:1.08rem; color:#fff;">x =</span>
        <input type="text" id="solve-x-input" class="solve-prompt-input" placeholder="ej: 4 o 3/2" autocomplete="off" spellcheck="false" />
        <button class="btn-continue" id="btn-submit-x" style="width:auto; padding:7px 13px; font-size:0.83rem; border-radius:10px;">Comprobar ✓</button>
      </div>

      <!-- Modal para que el usuario decida la operación (Dividir o Multiplicar ambos lados) -->
      <div class="op-dialog-overlay" id="op-dialog-overlay">
        <div class="op-dialog-card">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <h3 style="margin:0; font-size:1.08rem;" id="op-dialog-title">➗ Dividir ambos lados</h3>
            <button id="btn-close-op-dialog" style="padding:4px 8px;">✕</button>
          </div>
          <div class="op-dialog-eq" id="op-dialog-eq">2x = 6</div>
          <div style="font-size:0.8rem; color:#94a3b8; margin-bottom:10px;" id="op-dialog-desc">
            Elige el número por el que quieres dividir ambos platillos (admite negativos o fracciones, ej. 2, -1, 3):
          </div>
          <div style="display:flex; align-items:center; justify-content:center; gap:8px;">
            <span id="op-dialog-symbol" style="font-family:'JetBrains Mono',monospace; font-size:1.35rem; font-weight:900; color:#38bdf8;">÷</span>
            <input type="text" id="op-dialog-input" class="custom-input-text" style="width:150px; font-size:1.2rem; padding:8px 12px;" placeholder="ej: 2" autocomplete="off" spellcheck="false" />
          </div>
          <div class="op-presets" id="op-dialog-presets"></div>
          <div class="op-live-preview" id="op-dialog-preview"></div>
          <div id="op-dialog-feedback" style="font-size:0.78rem; font-weight:700; min-height:20px; margin-top:8px; color:#fb7185;"></div>
          <button class="btn-continue" id="btn-confirm-op" style="margin-top:8px;">Aplicar en ambos lados ⚖️</button>
        </div>
      </div>

      <div class="victory-overlay" id="victory-overlay">
        <div class="victory-modal">
          <div class="stars-row" id="victory-stars">⭐⭐⭐</div>
          <div id="victory-kicker" style="font-size: 0.8rem; color: #94a3b8; font-weight: 700; text-transform: uppercase; letter-spacing: 1px;">¡Ecuación Equilibrada!</div>
          <div class="victory-sol" id="victory-sol">x = 4</div>
          <div class="victory-dec" id="victory-dec" style="display:none;"></div>
          <div class="ineq-number-line" id="ineq-number-line" style="display:none;"></div>
          <div class="victory-stats">
            <div><span id="vic-stat1-lbl">Tiempo:</span><br><strong id="vic-time">12s</strong></div>
            <div><span id="vic-stat2-lbl">Movimientos:</span><br><strong id="vic-moves">3</strong></div>
            <div><span id="vic-stat3-lbl">Puntuación:</span><br><strong id="vic-xp">48 pts</strong></div>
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
      </div>

      <div class="pan-zone" id="pan-right" data-side="right">
        <div class="pan-balloons" id="pan-right-balloons"></div>
        <div class="pan-weights" id="pan-right-weights"></div>
        <div class="pan-plate"></div>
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
    <div class="tray-spawners" id="tray-spawners">
      <div class="tray-info"><strong>Pesas (+) y Globos (-):</strong><br>Arrastra al platillo</div>
      <div class="tray-slot"><div class="box box-x" data-kind="x" data-num="1" data-den="1" data-source="dock">x</div><span>Pesa +x</span></div>
      <div class="tray-slot"><div class="box box-nx" data-kind="x" data-num="-1" data-den="1" data-source="dock">-x</div><span>Globo -x</span></div>
      <div class="tray-slot"><div class="box box-pos" data-kind="u" data-num="1" data-den="1" data-source="dock">+1</div><span>Pesa +1</span></div>
      <div class="tray-slot"><div class="box box-neg" data-kind="u" data-num="-1" data-den="1" data-source="dock">-1</div><span>Globo -1</span></div>
      <div class="tray-divider frac-dock-item" style="display:none;"></div>
      <div class="tray-slot frac-dock-item" style="display:none;"><div class="box box-frac-x" data-kind="x" data-num="1" data-den="2" data-source="dock">x/2</div><span>Media x</span></div>
      <div class="tray-slot frac-dock-item" style="display:none;"><div class="box box-frac-pos" data-kind="u" data-num="1" data-den="2" data-source="dock">+1/2</div><span>+1/2</span></div>
      <div class="tray-slot frac-dock-item" style="display:none;"><div class="box box-frac-neg" data-kind="u" data-num="-1" data-den="2" data-source="dock">-1/2</div><span>-1/2</span></div>
    </div>
    <div class="trash-bin" id="trash-zone">
      <span style="font-size: 1.35rem;">🗑️</span>
      <span class="trash-text-desktop">Suelta aquí para quitar</span>
      <span class="trash-text-mobile" style="display:none;">Quitar</span>
    </div>
  </div>

<script>
(function() {
  /* =========================================================
     ARITMÉTICA RACIONAL EXACTA (Fracciones p/q irreducibles)
     ========================================================= */
  function gcd(a, b) {
    a = Math.abs(Math.round(a));
    b = Math.abs(Math.round(b));
    while (b !== 0) { const t = b; b = a % b; a = t; }
    return a || 1;
  }
  function lcm(a, b) {
    if (a === 0 || b === 0) return 1;
    return Math.abs(a * b) / gcd(a, b);
  }
  function makeFrac(num, den = 1) {
    if (den === 0) den = 1;
    if (num === 0) return { num: 0, den: 1 };
    if (den < 0) { num = -num; den = -den; }
    const g = gcd(num, den);
    return { num: num / g, den: den / g };
  }
  function addFrac(a, b) {
    return makeFrac(a.num * b.den + b.num * a.den, a.den * b.den);
  }
  function subFrac(a, b) {
    return makeFrac(a.num * b.den - b.num * a.den, a.den * b.den);
  }
  function mulFrac(a, b) {
    return makeFrac(a.num * b.num, a.den * b.den);
  }
  function divFrac(a, b) {
    return makeFrac(a.num * b.den, a.den * b.num);
  }
  function negFrac(a) {
    return makeFrac(-a.num, a.den);
  }
  function eqFrac(a, b) {
    return a.num === b.num && a.den === b.den;
  }
  function fracToFloat(a) {
    return a.num / a.den;
  }
  function formatFrac(a, showPlus = false) {
    const f = makeFrac(a.num, a.den);
    const sign = f.num < 0 ? "-" : (showPlus && f.num > 0 ? "+" : "");
    const absN = Math.abs(f.num);
    if (f.den === 1) return sign + absN;
    return sign + absN + "/" + f.den;
  }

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
    threshold: () => { playTone(392, 'sine', 0.09, 0.11, 0); playTone(587.33, 'sine', 0.14, 0.12, 0.06); },
    win: () => [523.25, 659.25, 783.99, 1046.50].forEach((f, i) => playTone(f, 'triangle', 0.28, 0.14, i * 0.08))
  };

  let currentMode = 'campaign';
  let academyIndex = 0;
  let fractionIndex = 0;
  let customEqData = {
    x_val: makeFrac(3, 2),
    lx: makeFrac(2, 1),
    lu: makeFrac(1, 1),
    rx: makeFrac(0, 1),
    ru: makeFrac(4, 1)
  };

  const seenEquations = new Set();
  const seenSolutions = new Set();

  function fracKey(f) {
    const nf = makeFrac(f.num, f.den);
    return nf.num + "/" + nf.den;
  }

  function markEquationUsed(eq) {
    const lxs = fracKey(eq.lx), lus = fracKey(eq.lu), rxs = fracKey(eq.rx), rus = fracKey(eq.ru);
    seenEquations.add(lxs + "|" + lus + "|" + rxs + "|" + rus);
    seenEquations.add(rxs + "|" + rus + "|" + lxs + "|" + lus);
    if (eq.x_val) {
      seenSolutions.add(fracKey(eq.x_val));
    }
  }

  function isEquationOrSolutionRepeated(eq, strictSolution = true) {
    const lxs = fracKey(eq.lx), lus = fracKey(eq.lu), rxs = fracKey(eq.rx), rus = fracKey(eq.ru);
    const k1 = lxs + "|" + lus + "|" + rxs + "|" + rus;
    const k2 = rxs + "|" + rus + "|" + lxs + "|" + lus;
    if (seenEquations.has(k1) || seenEquations.has(k2)) return true;
    if (strictSolution && eq.x_val && seenSolutions.has(fracKey(eq.x_val))) return true;
    return false;
  }

  const ACADEMY_LEVELS = [
    { title: "Nivel 1/10: Primer Equilibrio", skill: "Aislar x pasando pesas +1", x_val: makeFrac(4), lx: makeFrac(1), lu: makeFrac(3), rx: makeFrac(0), ru: makeFrac(7) },
    { title: "Nivel 2/10: Globos Negativos (-1)", skill: "Neutralizar globos negativos", x_val: makeFrac(5), lx: makeFrac(1), lu: makeFrac(-2), rx: makeFrac(0), ru: makeFrac(3) },
    { title: "Nivel 3/10: Doble Incógnita (División)", skill: "Dividir ambos platillos entre a", x_val: makeFrac(3), lx: makeFrac(2), lu: makeFrac(1), rx: makeFrac(0), ru: makeFrac(7) },
    { title: "Nivel 4/10: Incógnitas a Ambos Lados", skill: "Agrupar las x en un mismo lado", x_val: makeFrac(6), lx: makeFrac(2), lu: makeFrac(2), rx: makeFrac(1), ru: makeFrac(8) },
    { title: "Nivel 5/10: Simplificación Espejo", skill: "Cancelar términos idénticos", x_val: makeFrac(2), lx: makeFrac(3), lu: makeFrac(2), rx: makeFrac(1), ru: makeFrac(6) },
    { title: "Nivel 6/10: Globos que Tiran Hacia Arriba", skill: "Cruzar signos negativos", x_val: makeFrac(7), lx: makeFrac(2), lu: makeFrac(-4), rx: makeFrac(1), ru: makeFrac(3) },
    { title: "Nivel 7/10: Incógnita a la Derecha", skill: "Despejar x en el lado derecho", x_val: makeFrac(1), lx: makeFrac(1), lu: makeFrac(6), rx: makeFrac(3), ru: makeFrac(4) },
    { title: "Nivel 8/10: Solución Negativa", skill: "Trabajar con soluciones x < 0", x_val: makeFrac(-2), lx: makeFrac(2), lu: makeFrac(5), rx: makeFrac(0), ru: makeFrac(1) },
    { title: "Nivel 9/10: Desafío Completo", skill: "Combinar agrupación y signos", x_val: makeFrac(-3), lx: makeFrac(3), lu: makeFrac(4), rx: makeFrac(1), ru: makeFrac(-2) },
    { title: "Nivel 10/10: Maestro del Álgebra", skill: "Síntesis integral entera", x_val: makeFrac(-3), lx: makeFrac(3), lu: makeFrac(-2), rx: makeFrac(1), ru: makeFrac(-8) }
  ];

  let currentIneqOp = null; // null (ecuación '=') o '<' | '>' | '<=' | '>='
  let ineqIndex = 0;
  let lastIneqThresholdState = null;

  function formatIneqOp(op) {
    if (op === '<=') return '≤';
    if (op === '>=') return '≥';
    return op || '=';
  }

  function flipIneqOp(op) {
    if (!op) return null;
    if (op === '<') return '>';
    if (op === '>') return '<';
    if (op === '<=') return '>=';
    if (op === '>=') return '<=';
    return op;
  }

  function evalIneqOp(op, lhsFrac, rhsFrac) {
    const diff = subFrac(lhsFrac, rhsFrac);
    if (op === '<') return diff.num < 0;
    if (op === '>') return diff.num > 0;
    if (op === '<=') return diff.num <= 0;
    if (op === '>=') return diff.num >= 0;
    return diff.num === 0;
  }

  function getInequalityVisualTilt(op, isBalanced) {
    if (isBalanced) return 0;
    // En la balanza: ángulo negativo = platillo izquierdo más bajo (más pesado, L > R);
    // ángulo positivo = platillo derecho más bajo (más pesado, L < R).
    if (op === '>' || op === '>=') return -12;
    if (op === '<' || op === '<=') return 12;
    return 0;
  }

  function triggerBoundaryVibration(announce = true) {
    const stage = document.getElementById('stage');
    if (!stage) return;
    stage.classList.remove('boundary-vibrate');
    void stage.offsetWidth;
    stage.classList.add('boundary-vibrate');
    sfx.threshold();
    if (navigator.vibrate) {
      try { navigator.vibrate([35, 30, 35]); } catch (_) {}
    }
    if (announce && currentIneqOp) {
      showToast("📳 Equilibrio exacto (=): en " + formatIneqOp(currentIneqOp) + " este límite forma parte de la solución", true, 2600);
    }
  }

  const INEQUALITY_CURRICULUM = [
    { title: "Inecuación 1/8: Desigualdad directa (x + 2 > 5)", skill: "Pasar +2 restando sin cambiar >", op: '>', x_val: makeFrac(3), lx: makeFrac(1), lu: makeFrac(2), rx: makeFrac(0), ru: makeFrac(5) },
    { title: "Inecuación 2/8: Cota cerrada (2x - 1 ≤ 7)", skill: "Dividir entre positivo (+2) mantiene ≤", op: '<=', x_val: makeFrac(4), lx: makeFrac(2), lu: makeFrac(-1), rx: makeFrac(0), ru: makeFrac(7) },
    { title: "Inecuación 3/8: Giro por negativo (-2x > 6)", skill: "Dividir entre -2 invierte > en <", op: '>', x_val: makeFrac(-3), lx: makeFrac(-2), lu: makeFrac(0), rx: makeFrac(0), ru: makeFrac(6) },
    { title: "Inecuación 4/8: X a ambos lados (2x + 3 < 5x - 6)", skill: "Agrupar x en el lado que evita negativos", op: '<', x_val: makeFrac(3), lx: makeFrac(2), lu: makeFrac(3), rx: makeFrac(5), ru: makeFrac(-6) },
    { title: "Inecuación 5/8: Cota ≥ con negativos (-x + 4 ≥ 1)", skill: "Cambiar signo (× -1) invierte ≥ en ≤", op: '>=', x_val: makeFrac(3), lx: makeFrac(-1), lu: makeFrac(4), rx: makeFrac(0), ru: makeFrac(1) },
    { title: "Inecuación 6/8: Fracción y desigualdad ((1/2)x - 1 < 2)", skill: "Quitar -1 y multiplicar × 2 mantiene <", op: '<', x_val: makeFrac(6), lx: makeFrac(1, 2), lu: makeFrac(-1), rx: makeFrac(0), ru: makeFrac(2) },
    { title: "Inecuación 7/8: Negativo y fracción (-(1/2)x ≥ 2)", skill: "Multiplicar × -2 invierte ≥ en ≤", op: '>=', x_val: makeFrac(-4), lx: makeFrac(-1, 2), lu: makeFrac(0), rx: makeFrac(0), ru: makeFrac(2) },
    { title: "Inecuación 8/8: Reto mixto (3x - 5 ≤ x + 3)", skill: "Agrupar x y aislar cota ≤", op: '<=', x_val: makeFrac(4), lx: makeFrac(3), lu: makeFrac(-5), rx: makeFrac(1), ru: makeFrac(3) }
  ];

  function buildNumberLineSVG(op, boundFrac) {
    const isClosed = op === '<=' || op === '>=';
    const goesRight = op === '>' || op === '>=';
    const boundStr = formatFrac(boundFrac);
    const cx = 150, cy = 22;
    const rayX1 = goesRight ? cx : 18;
    const rayX2 = goesRight ? 282 : cx;
    const markerCircle = isClosed
      ? '<circle cx="' + cx + '" cy="' + cy + '" r="6.5" fill="#34d399" stroke="#ecfdf5" stroke-width="2" />'
      : '<circle cx="' + cx + '" cy="' + cy + '" r="6.5" fill="#060913" stroke="#38bdf8" stroke-width="2.5" />';
    const arrowTip = goesRight
      ? '<polygon points="282,' + (cy - 5) + ' 292,' + cy + ' 282,' + (cy + 5) + '" fill="#34d399" />'
      : '<polygon points="18,' + (cy - 5) + ' 8,' + cy + ' 18,' + (cy + 5) + '" fill="#34d399" />';
    return (
      '<div style="font-size:0.7rem;color:#94a3b8;font-weight:700;margin-bottom:2px;">Recta real (' +
      (isClosed ? '● punto cerrado: incluye ' + boundStr : '○ punto abierto: excluye ' + boundStr) +
      ')</div>' +
      '<svg viewBox="0 0 300 44" aria-label="Recta numérica">' +
      '<line x1="12" y1="' + cy + '" x2="288" y2="' + cy + '" stroke="rgba(148,163,184,0.45)" stroke-width="2" />' +
      '<line x1="' + rayX1 + '" y1="' + cy + '" x2="' + rayX2 + '" y2="' + cy + '" stroke="#34d399" stroke-width="4" stroke-linecap="round" />' +
      arrowTip +
      markerCircle +
      '<text x="' + cx + '" y="40" text-anchor="middle" fill="#e2e8f0" font-family="JetBrains Mono, monospace" font-size="11" font-weight="800">' + boundStr + '</text>' +
      '</svg>'
    );
  }

  const TRAP_EQUATIONS = [
    { title: "Trampa 1/8: Coeficiente negativo (-2x = 8)", skill: "Dividir entre negativo (-2)", x_val: makeFrac(-4), lx: makeFrac(-2), lu: makeFrac(0), rx: makeFrac(0), ru: makeFrac(8) },
    { title: "Trampa 2/8: Incógnita a la derecha (7 = 2x + 1)", skill: "Despejar x en el lado derecho", x_val: makeFrac(3), lx: makeFrac(0), lu: makeFrac(7), rx: makeFrac(2), ru: makeFrac(1) },
    { title: "Trampa 3/8: Restar un término negativo (x - 4 = -7)", skill: "Signos al pasar -4 al otro lado", x_val: makeFrac(-3), lx: makeFrac(1), lu: makeFrac(-4), rx: makeFrac(0), ru: makeFrac(-7) },
    { title: "Trampa 4/8: X negativa a ambos lados (2x + 3 = 5x - 6)", skill: "Agrupar x sin perder el signo", x_val: makeFrac(3), lx: makeFrac(2), lu: makeFrac(3), rx: makeFrac(5), ru: makeFrac(-6) },
    { title: "Trampa 5/8: Coeficiente -1 (-x + 5 = 2)", skill: "Cambiar signo cuando queda -x", x_val: makeFrac(3), lx: makeFrac(-1), lu: makeFrac(5), rx: makeFrac(0), ru: makeFrac(2) },
    { title: "Trampa 6/8: Fracción con resta ((1/2)x - 3 = 1)", skill: "Quitar -3 antes de multiplicar × 2", x_val: makeFrac(8), lx: makeFrac(1, 2), lu: makeFrac(-3), rx: makeFrac(0), ru: makeFrac(1) },
    { title: "Trampa 7/8: Ambos lados con x y signo opuesto", skill: "Cruzar términos con signo contrario", x_val: makeFrac(-2), lx: makeFrac(-3), lu: makeFrac(4), rx: makeFrac(1), ru: makeFrac(12) },
    { title: "Trampa 8/8: División con resultado negativo (-3x = 15)", skill: "15 ÷ (-3) = -5", x_val: makeFrac(-5), lx: makeFrac(-3), lu: makeFrac(0), rx: makeFrac(0), ru: makeFrac(15) }
  ];
  let trapIndex = 0;

  const FRACTION_CURRICULUM = [
    { title: "Fracciones 1/10: Resultado Fraccionario (2x = 3)", skill: "División no exacta → fracción", x_val: makeFrac(3, 2), lx: makeFrac(2), lu: makeFrac(1), rx: makeFrac(0), ru: makeFrac(4) },
    { title: "Fracciones 2/10: Media Incógnita (1/2x = 3)", skill: "Multiplicar para completar x", x_val: makeFrac(6, 1), lx: makeFrac(1, 2), lu: makeFrac(1), rx: makeFrac(0), ru: makeFrac(4) },
    { title: "Fracciones 3/10: Medias Pesas (+1/2)", skill: "Operar con mitades (+1/2)", x_val: makeFrac(3, 1), lx: makeFrac(1), lu: makeFrac(1, 2), rx: makeFrac(0), ru: makeFrac(7, 2) },
    { title: "Fracciones 4/10: Globos Fraccionarios (-1/2)", skill: "Globos fraccionarios negativos", x_val: makeFrac(5, 2), lx: makeFrac(1), lu: makeFrac(-1, 2), rx: makeFrac(0), ru: makeFrac(2) },
    { title: "Fracciones 5/10: Incógnitas en Mitades", skill: "Agrupar términos x/2", x_val: makeFrac(7, 2), lx: makeFrac(3, 2), lu: makeFrac(1), rx: makeFrac(1, 2), ru: makeFrac(9, 2) },
    { title: "Fracciones 6/10: Tercios y Denominador Común", skill: "Denominadores en tercios", x_val: makeFrac(4, 3), lx: makeFrac(3), lu: makeFrac(-1), rx: makeFrac(0), ru: makeFrac(3) },
    { title: "Fracciones 7/10: Solución Negativa Fraccionaria", skill: "Fracciones negativas -a/b", x_val: makeFrac(-3, 2), lx: makeFrac(2), lu: makeFrac(4), rx: makeFrac(0), ru: makeFrac(1) },
    { title: "Fracciones 8/10: Solución Menor que 1/2", skill: "Fracciones propias (1/3)", x_val: makeFrac(1, 3), lx: makeFrac(3), lu: makeFrac(2), rx: makeFrac(0), ru: makeFrac(3) },
    { title: "Fracciones 9/10: Cuarto de Unidad (x = -1/4)", skill: "Cuartos negativos (-1/4)", x_val: makeFrac(-1, 4), lx: makeFrac(4), lu: makeFrac(3), rx: makeFrac(0), ru: makeFrac(2) },
    { title: "Fracciones 10/10: Desafío Racional Mixto", skill: "MCM global y despeje racional", x_val: makeFrac(5, 3), lx: makeFrac(2, 3), lu: makeFrac(2), rx: makeFrac(-1, 3), ru: makeFrac(11, 3) }
  ];

  const POINTS_PER_LEVEL = 300;
  const LEVEL_BADGES = [
    "🌱 Base",
    "🎈 Globos",
    "➗ Coeficientes",
    "⚖️ Dos lados",
    "➖ Negativos",
    "🔄 Signos",
    "🧩 Fracciones ½",
    "👑 Racional"
  ];

  function getLevelBadge(lvl) {
    return LEVEL_BADGES[Math.min(LEVEL_BADGES.length - 1, Math.max(0, lvl - 1))];
  }

  const STORAGE_KEY = 'equilibrax_profile_v1';
  let memoryProfileFallback = { xp: 0, level: 1, solved: 0, streak: 0 };

  function loadSavedProfile() {
    const cleanDefault = { xp: 0, level: 1, solved: 0, streak: 0 };
    try {
      const raw = window.localStorage && window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return { ...cleanDefault };
      const parsed = JSON.parse(raw);
      const lvl = Math.max(1, parseInt(parsed.level, 10) || 1);
      const xp = Math.max(0, Math.min(POINTS_PER_LEVEL - 1, parseInt(parsed.xp, 10) || 0));
      const solved = Math.max(0, parseInt(parsed.solved, 10) || 0);
      const streak = Math.max(0, parseInt(parsed.streak, 10) || 0);
      return { xp, level: lvl, solved, streak };
    } catch (_) {
      return { ...memoryProfileFallback };
    }
  }

  function saveProfileToStorage() {
    memoryProfileFallback = { ...profile };
    try {
      if (window.localStorage) {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(profile));
      }
    } catch (_) {}
  }

  function resetProfileToZero() {
    profile = { xp: 0, level: 1, solved: 0, streak: 0 };
    saveProfileToStorage();
    updateProfileHUD();
    if (currentMode === 'campaign') {
      seenEquations.clear();
      seenSolutions.clear();
      applyEquationToBoard(generateUniqueCampaignEquation());
    }
    showToast("↺ Perfil reiniciado: empiezas desde Nivel 1 con 0 XP", false, 2400);
  }
  document.getElementById('btn-reset-profile').addEventListener('click', resetProfileToZero);

  let profile = loadSavedProfile();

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

  const isUntimedLearningMode = () =>
    currentMode === 'academy' || currentMode === 'fractions' || currentMode === 'traps' || currentMode === 'ineq' || currentMode === 'custom' || currentMode === 'symbolic';

  function addXP(amount) {
    profile.xp += amount;
    let leveledUp = false;
    while (profile.xp >= POINTS_PER_LEVEL) {
      profile.xp -= POINTS_PER_LEVEL;
      profile.level++;
      leveledUp = true;
    }
    saveProfileToStorage();
    if (leveledUp) {
      const skillUnlocked = getCampaignStructureLabel(profile.level).replace(/^Nivel \d+\/8 ·\s*/i, '');
      showToast("🎉 ¡Nivel " + profile.level + " desbloqueado! Nueva habilidad: " + skillUnlocked, true, 3600);
    }
    updateProfileHUD();
  }

  function getCampaignStructureLabel(level) {
    if (level === 1) return "Nivel 1/8 · Primer equilibrio (x + b = c)";
    if (level === 2) return "Nivel 2/8 · Globos negativos (-u)";
    if (level === 3) return "Nivel 3/8 · Coeficientes y división (ax ± b = c)";
    if (level === 4) return "Nivel 4/8 · Incógnitas a ambos lados";
    if (level === 5) return "Nivel 5/8 · Soluciones negativas o globos -x";
    if (level === 6) return "Nivel 6/8 · Coeficiente negativo en x";
    if (level === 7) return "Nivel 7/8 · Unidades fraccionarias";
    return "Nivel " + level + " · Ecuaciones racionales";
  }

  function getActiveChallengeSummary() {
    const isFrac = currentMode === 'fractions' || hasAnyFractionInState();
    if (currentMode === 'academy') {
      const lvObj = ACADEMY_LEVELS[Math.min(academyIndex, ACADEMY_LEVELS.length - 1)];
      const stepNum = (academyIndex % ACADEMY_LEVELS.length) + 1;
      const skillTxt = (currentEquation && currentEquation.skill) || (lvObj && lvObj.skill) || 'Reto guiado';
      return {
        text: "Academia " + stepNum + "/10 · " + skillTxt,
        tone: isFrac ? "frac-tone" : ""
      };
    }
    if (currentMode === 'fractions') {
      if (fractionIndex < FRACTION_CURRICULUM.length) {
        const fObj = FRACTION_CURRICULUM[fractionIndex];
        const skillTxt = (currentEquation && currentEquation.skill) || (fObj && fObj.skill) || 'Fracciones';
        return {
          text: "Fracciones " + (fractionIndex + 1) + "/10 · " + skillTxt,
          tone: "frac-tone"
        };
      }
      return {
        text: "Fracciones · Práctica libre racional",
        tone: "frac-tone"
      };
    }
    if (currentMode === 'ineq') {
      const iObj = INEQUALITY_CURRICULUM[ineqIndex % INEQUALITY_CURRICULUM.length];
      const stepNum = (ineqIndex % INEQUALITY_CURRICULUM.length) + 1;
      return {
        text: "Inecuaciones " + stepNum + "/" + INEQUALITY_CURRICULUM.length + " · " + ((currentEquation && currentEquation.skill) || (iObj && iObj.skill) || "Desigualdades"),
        tone: "frac-tone"
      };
    }
    if (currentMode === 'traps') {
      const tObj = TRAP_EQUATIONS[trapIndex % TRAP_EQUATIONS.length];
      const stepNum = (trapIndex % TRAP_EQUATIONS.length) + 1;
      return {
        text: "Trampas " + stepNum + "/" + TRAP_EQUATIONS.length + " · " + ((currentEquation && currentEquation.skill) || (tObj && tObj.skill) || "Errores frecuentes"),
        tone: "frac-tone"
      };
    }
    if (currentMode === 'symbolic') {
      const lvlNames = { 1: "Básicas", 2: "Dos lados", 3: "Fracciones", 4: "Trampas" };
      return {
        text: "Taller Simbólico · " + (lvlNames[symbolicDifficulty] || "Paso a paso"),
        tone: "custom-tone"
      };
    }
    if (currentMode === 'custom') {
      return {
        text: isFrac ? "Ecuación propia · Racional" : "Ecuación propia · Entera",
        tone: "custom-tone"
      };
    }
    return {
      text: getCampaignStructureLabel(profile.level),
      tone: isFrac ? "frac-tone" : ""
    };
  }

  function updateProfileHUD() {
    document.getElementById('player-lvl').textContent = profile.level;
    document.getElementById('xp-text').textContent = profile.xp + "/" + POINTS_PER_LEVEL;
    document.getElementById('xp-bar-fill').style.width = Math.min(100, (profile.xp / POINTS_PER_LEVEL) * 100) + "%";
    document.getElementById('streak-val').textContent = profile.streak;
    document.getElementById('rank-name').textContent = getLevelBadge(profile.level);

    const untimed = isUntimedLearningMode();
    const timerPill = document.getElementById('timer-pill');
    const learnPill = document.getElementById('learn-pill');
    if (timerPill) timerPill.style.display = untimed ? 'none' : 'inline-flex';
    if (learnPill) learnPill.style.display = untimed ? 'inline-flex' : 'none';

    const chip = document.getElementById('structure-chip-hud');
    if (chip) {
      const info = getActiveChallengeSummary();
      chip.textContent = info.text;
      chip.title = info.text;
      chip.className = "structure-chip-hud" + (info.tone ? " " + info.tone : "");
    }

    const solveBtnLbl = document.getElementById('btn-solve-x-label');
    if (solveBtnLbl) {
      solveBtnLbl.textContent = currentIneqOp ? ("x " + formatIneqOp(currentIneqOp) + " ?") : "x = ?";
    }

    const isFracMode = currentMode === 'fractions' || hasAnyFractionInState();
    document.getElementById('mode-badge-hud').style.display = isFracMode ? 'inline-block' : 'none';
    document.querySelectorAll('.frac-dock-item').forEach(el => {
      el.style.display = isFracMode ? 'flex' : 'none';
    });
  }

  /* =========================================================
     PARSER & BUILDER DE ECUACIONES PROPIAS (Enteras + Fracciones)
     ========================================================= */
  let draftCustom = { lx: makeFrac(2), lu: makeFrac(1), rx: makeFrac(0), ru: makeFrac(4) };
  let parsedValidEq = { x_val: makeFrac(3, 2), lx: makeFrac(2), lu: makeFrac(1), rx: makeFrac(0), ru: makeFrac(4) };

  function parseFracToken(numStr) {
    if (numStr.includes('/')) {
      const parts = numStr.split('/');
      if (parts.length !== 2) return null;
      const n = parseInt(parts[0], 10);
      const d = parseInt(parts[1], 10);
      if (isNaN(n) || isNaN(d) || d === 0) return null;
      return makeFrac(n, d);
    }
    const n = parseInt(numStr, 10);
    if (isNaN(n)) return null;
    return makeFrac(n, 1);
  }

  function parseSidePolynomial(sideStr) {
    const clean = sideStr.replace(/\s+/g, '').toLowerCase();
    if (!clean) return null;
    if (!/^[0-9x+\-\/]+$/.test(clean)) return null;
    const normalized = (clean[0] === '+' || clean[0] === '-') ? clean : '+' + clean;
    const tokens = normalized.match(/[+\-][^+\-]+/g);
    if (!tokens || tokens.join('') !== normalized) return null;

    let xTotal = makeFrac(0, 1);
    let uTotal = makeFrac(0, 1);

    for (const tok of tokens) {
      if (tok.includes('x')) {
        const coefPart = tok.replace('x', '');
        if (tok.indexOf('x') !== tok.length - 1) return null;
        if (coefPart === '+') xTotal = addFrac(xTotal, makeFrac(1, 1));
        else if (coefPart === '-') xTotal = addFrac(xTotal, makeFrac(-1, 1));
        else {
          const f = parseFracToken(coefPart);
          if (!f) return null;
          xTotal = addFrac(xTotal, f);
        }
      } else {
        const f = parseFracToken(tok);
        if (!f) return null;
        uTotal = addFrac(uTotal, f);
      }
    }
    return { xTotal, uTotal };
  }

  function validateAndPreviewCustom(lx, lu, rx, ru) {
    const previewEq = document.getElementById('custom-preview-eq');
    const previewStatus = document.getElementById('custom-preview-status');
    const applyBtn = document.getElementById('btn-apply-custom');

    previewEq.textContent = formatExpression(lx, lu) + " = " + formatExpression(rx, ru);

    if (Math.abs(fracToFloat(lx)) > 8 || Math.abs(fracToFloat(rx)) > 8 || Math.abs(fracToFloat(lu)) > 12 || Math.abs(fracToFloat(ru)) > 12) {
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = '⚠️ Usa valores más pequeños (máx. 8x y 12 unidades) para que quepan en el platillo';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    if (lx.den > 12 || lu.den > 12 || rx.den > 12 || ru.den > 12) {
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = '⚠️ Usa denominadores hasta 12 (ej. /2, /3, /4, /6, /8) para visualizar las fichas';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    const dx = subFrac(lx, rx);
    const du = subFrac(ru, lu);

    if (dx.num === 0) {
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = du.num === 0
        ? '⚠️ Identidad infinita (0 = 0): debe quedar alguna X sin cancelar'
        : '⚠️ Ecuación imposible: las X son iguales en ambos lados';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    const sol = divFrac(du, dx);
    previewStatus.style.color = '#34d399';
    const decHint = sol.den > 1 ? " (≈ " + fracToFloat(sol).toFixed(2) + ")" : "";
    previewStatus.textContent = '✅ Ecuación válida · Solución: x = ' + formatFrac(sol) + decHint;
    applyBtn.disabled = false;
    parsedValidEq = { x_val: sol, lx, lu, rx, ru };
  }

  function syncStepperUI() {
    document.getElementById('val-lx').textContent = formatFrac(draftCustom.lx) + "x";
    document.getElementById('val-lu').textContent = formatFrac(draftCustom.lu, true);
    document.getElementById('val-rx').textContent = formatFrac(draftCustom.rx) + "x";
    document.getElementById('val-ru').textContent = formatFrac(draftCustom.ru, true);
    validateAndPreviewCustom(draftCustom.lx, draftCustom.lu, draftCustom.rx, draftCustom.ru);
  }

  function openCustomBuilder() {
    const input = document.getElementById('custom-eq-input');
    input.value = formatExpression(customEqData.lx, customEqData.lu) + " = " + formatExpression(customEqData.rx, customEqData.ru);
    draftCustom = {
      lx: makeFrac(customEqData.lx.num, customEqData.lx.den),
      lu: makeFrac(customEqData.lu.num, customEqData.lu.den),
      rx: makeFrac(customEqData.rx.num, customEqData.rx.den),
      ru: makeFrac(customEqData.ru.num, customEqData.ru.den)
    };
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
      previewStatus.textContent = '⚠️ Usa términos como 2x, 1/2x, -x, +4, -3/2';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    draftCustom = { lx: leftParsed.xTotal, lu: leftParsed.uTotal, rx: rightParsed.xTotal, ru: rightParsed.uTotal };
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
      const deltaHalf = Math.round(parseFloat(btn.dataset.delta) * 2);
      const curHalves = Math.round(fracToFloat(draftCustom[key]) * 2);
      const limitHalves = (key === 'lx' || key === 'rx') ? 16 : 24;
      const nextHalves = Math.max(-limitHalves, Math.min(limitHalves, curHalves + deltaHalf));
      draftCustom[key] = makeFrac(nextHalves, 2);
      syncStepperUI();
    });
  });

  document.getElementById('btn-close-custom').addEventListener('click', () => {
    document.getElementById('custom-modal').style.display = 'none';
  });

  document.getElementById('btn-apply-custom').addEventListener('click', () => {
    if (!parsedValidEq) return;
    customEqData = {
      x_val: parsedValidEq.x_val,
      lx: parsedValidEq.lx,
      lu: parsedValidEq.lu,
      rx: parsedValidEq.rx,
      ru: parsedValidEq.ru
    };
    const isFrac = parsedValidEq.x_val.den > 1 || parsedValidEq.lx.den > 1 || parsedValidEq.lu.den > 1 || parsedValidEq.rx.den > 1 || parsedValidEq.ru.den > 1;
    currentMode = isFrac ? 'fractions' : 'custom';
    document.getElementById('custom-modal').style.display = 'none';
    document.getElementById('splash-screen').classList.add('hidden');
    applyEquationToBoard(customEqData);
    showToast("🛠️ Ecuación cargada: " + formatExpression(customEqData.lx, customEqData.lu) + " = " + formatExpression(customEqData.rx, customEqData.ru));
  });

  function setBoardModeVisibility(isSymbolic) {
    const symArena = document.getElementById('symbolic-arena');
    const dockBar = document.querySelector('.dock-bar');
    const panL = document.getElementById('pan-left');
    const panR = document.getElementById('pan-right');
    const svg = document.getElementById('scale-svg');
    const eqCenter = document.querySelector('.eq-board-center');
    const pLine = document.getElementById('portal-line');
    const pPill = document.getElementById('portal-pill');

    if (isSymbolic) {
      symArena.classList.add('active');
      dockBar.style.display = 'none';
      panL.style.display = 'none';
      panR.style.display = 'none';
      svg.style.display = 'none';
      eqCenter.style.display = 'none';
      pLine.style.display = 'none';
      pPill.style.display = 'none';
    } else {
      symArena.classList.remove('active');
      dockBar.style.display = 'flex';
      panL.style.display = 'flex';
      panR.style.display = 'flex';
      svg.style.display = 'block';
      eqCenter.style.display = 'grid';
      pLine.style.display = 'block';
      pPill.style.display = 'block';
    }
  }

  function resetSectionStreak() {
    profile.streak = 0;
    saveProfileToStorage();
    updateProfileHUD();
  }

  function launchGame(mode) {
    if (mode === 'custom') {
      openCustomBuilder();
      return;
    }
    const sectionChanged = currentMode !== mode;
    currentMode = mode;
    if (sectionChanged) {
      resetSectionStreak();
    }
    document.getElementById('splash-screen').classList.add('hidden');
    setBoardModeVisibility(mode === 'symbolic');
    if (mode === 'symbolic') {
      loadNextSymbolicEquation();
    } else if (mode === 'academy') {
      academyIndex = 0;
      applyEquationToBoard(ACADEMY_LEVELS[0]);
    } else if (mode === 'fractions') {
      fractionIndex = 0;
      applyEquationToBoard(FRACTION_CURRICULUM[0]);
    } else if (mode === 'traps') {
      trapIndex = 0;
      applyEquationToBoard(TRAP_EQUATIONS[0]);
    } else if (mode === 'ineq') {
      ineqIndex = 0;
      applyEquationToBoard(INEQUALITY_CURRICULUM[0]);
    } else {
      loadNextEquation();
    }
  }

  document.getElementById('mode-campaign').addEventListener('click', () => launchGame('campaign'));
  document.getElementById('mode-academy').addEventListener('click', () => launchGame('academy'));
  document.getElementById('mode-fractions').addEventListener('click', () => launchGame('fractions'));
  document.getElementById('mode-symbolic').addEventListener('click', () => launchGame('symbolic'));
  document.getElementById('mode-custom').addEventListener('click', () => launchGame('custom'));
  document.getElementById('mode-traps').addEventListener('click', () => launchGame('traps'));
  document.getElementById('mode-ineq').addEventListener('click', () => launchGame('ineq'));
  document.getElementById('btn-edit-eq').addEventListener('click', openCustomBuilder);
  document.getElementById('btn-lobby').addEventListener('click', () => {
    document.getElementById('splash-screen').classList.remove('hidden');
  });
  document.getElementById('btn-notebook-toggle').addEventListener('click', toggleNotebook);
  document.getElementById('btn-close-notebook').addEventListener('click', toggleNotebook);
  document.getElementById('btn-sound').addEventListener('click', () => {
    soundEnabled = !soundEnabled;
    document.getElementById('btn-sound').textContent = soundEnabled ? '🔊' : '🔇';
  });

  /* =========================================================
     ESTADO DEL TABLERO (FICHAS RACIONALES)
     Item: { id, kind: 'x' | 'u', num: number, den: number }
     ========================================================= */
  let currentEquation = null;
  let state = { xValue: makeFrac(1, 1), left: [], right: [] };
  let undoStack = [];
  let stepHistory = [];
  let movesMade = 0;
  let alreadyScored = false;
  let nextId = 1;
  let currentAngle = 0, targetAngle = 0, angularVelocity = 0;
  let equationStartTime = Date.now();
  let timerIntervalId = null;

  function getElapsedSeconds() {
    return Math.max(0, Math.floor((Date.now() - equationStartTime) / 1000));
  }

  function updateTimerHUD() {
    const elapsed = getElapsedSeconds();
    const remaining = Math.max(0, 60 - elapsed);
    const pill = document.getElementById('timer-pill');
    const val = document.getElementById('timer-val');
    if (!pill || !val) return;
    val.textContent = remaining + "s";
    pill.classList.remove('warn', 'danger');
    if (remaining <= 15) pill.classList.add('danger');
    else if (remaining <= 30) pill.classList.add('warn');
  }

  function startEquationTimer() {
    clearInterval(timerIntervalId);
    equationStartTime = Date.now();
    if (isUntimedLearningMode()) return;
    updateTimerHUD();
    timerIntervalId = setInterval(() => {
      if (!alreadyScored && !isUntimedLearningMode()) updateTimerHUD();
    }, 250);
  }

  const hasAnyFractionInState = () =>
    [...state.left, ...state.right].some(i => i.den > 1) || state.xValue.den > 1;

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
      movesMade,
      ineqOp: currentIneqOp
    });
    document.getElementById('btn-undo').disabled = false;
  }

  function undoLastAction() {
    if (currentMode === 'symbolic') { undoSymbolicAction(); return; }
    if (undoStack.length === 0) return;
    const prev = undoStack.pop();
    state.left = prev.left;
    state.right = prev.right;
    stepHistory = prev.stepHistory;
    movesMade = prev.movesMade;
    if (prev.ineqOp !== undefined) currentIneqOp = prev.ineqOp;
    document.getElementById('btn-undo').disabled = undoStack.length === 0;
    renderHistory(); renderAll(); sfx.pop();
  }

  function buildCampaignCandidateByLevel(level, randInt) {
    let x_val, lx, lu, rx, ru;

    if (level === 1) {
      x_val = randInt(1, 7);
      lx = 1; rx = 0;
      lu = randInt(1, 6);
      ru = lx * x_val + lu;
    } else if (level === 2) {
      x_val = randInt(1, 8);
      lx = 1; rx = 0;
      lu = randInt(-6, -1);
      ru = lx * x_val + lu;
    } else if (level === 3) {
      x_val = randInt(-6, 7); if (x_val === 0) x_val = 3;
      lx = randInt(2, 4); rx = 0;
      lu = randInt(-7, 7);
      ru = lx * x_val + lu;
    } else if (level === 4) {
      x_val = randInt(-6, 7); if (x_val === 0) x_val = 4;
      lx = randInt(2, 5); rx = randInt(1, 4); if (lx === rx) lx++;
      lu = randInt(-7, 7);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 5) {
      x_val = randInt(-8, -1);
      if (Math.random() < 0.5) {
        lx = randInt(2, 4); rx = randInt(-2, 1); if (lx === rx) lx += 2;
      } else {
        lx = randInt(-2, 2); rx = randInt(2, 4); if (lx === rx) rx += 2;
      }
      lu = randInt(-8, 8);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 6) {
      x_val = randInt(-8, 8); if (x_val === 0) x_val = -3;
      const netX = -randInt(1, 3);
      rx = randInt(2, 4);
      lx = rx + netX;
      lu = randInt(-8, 8);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 7) {
      x_val = randInt(-6, 6); if (x_val === 0) x_val = 3;
      const den = [2, 3, 4][randInt(0, 2)];
      lx = makeFrac(randInt(1, 3), 1);
      rx = makeFrac(randInt(0, 1), 1);
      const lNum = randInt(-3, 3);
      lu = makeFrac(lNum, Math.random() < 0.6 ? den : 1);
      const diffX = subFrac(lx, rx);
      ru = addFrac(mulFrac(diffX, makeFrac(x_val, 1)), lu);
      if (Math.abs(fracToFloat(ru)) > 9 || ru.den > 4) return null;
      return { x_val: makeFrac(x_val, 1), lx, lu, rx, ru };
    } else {
      const den = [2, 3, 4, 6][randInt(0, 3)];
      const xNum = randInt(-7, 8) || 1;
      const sol = makeFrac(xNum, den);
      const useFracX = Math.random() < 0.6;
      if (useFracX) {
        const cDen = [2, 3][randInt(0, 1)];
        const ln = randInt(1, 4);
        const rn = Math.random() < 0.5 ? 0 : randInt(-2, 2);
        lx = makeFrac(ln, cDen);
        rx = makeFrac(rn, cDen);
      } else {
        lx = makeFrac(randInt(2, 4), 1);
        rx = makeFrac(randInt(0, 2), 1);
      }
      lu = makeFrac(randInt(-4, 4), Math.random() < 0.45 ? 2 : 1);
      ru = addFrac(mulFrac(subFrac(lx, rx), sol), lu);
      if (Math.abs(fracToFloat(ru)) > 9 || ru.den > 6) return null;
      return { x_val: sol, lx, lu, rx, ru };
    }

    if (Math.abs(lu) > 10 || Math.abs(ru) > 10) return null;
    if (lu === 0 && ru === 0) return null;
    if ((lx === 1 && lu === 0 && rx === 0) || (rx === 1 && ru === 0 && lx === 0)) return null;

    return {
      x_val: makeFrac(x_val, 1),
      lx: makeFrac(lx, 1),
      lu: makeFrac(lu, 1),
      rx: makeFrac(rx, 1),
      ru: makeFrac(ru, 1)
    };
  }

  function generateUniqueCampaignEquation() {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;

    for (const strictSol of [true, false]) {
      let attempts = 0;
      while (attempts < 700) {
        attempts++;
        const candidate = buildCampaignCandidateByLevel(profile.level, randInt);
        if (!candidate) continue;
        if (!isEquationOrSolutionRepeated(candidate, strictSol)) {
          return candidate;
        }
      }
    }

    for (let s = 1; s <= 40; s++) {
      const sign = s % 2 === 0 ? -1 : 1;
      const val = sign * ((s % 5) + 1);
      const lx = makeFrac(2), rx = makeFrac(1);
      const lu = makeFrac(((s * 3) % 7) - 3);
      const ru = addFrac(mulFrac(subFrac(lx, rx), makeFrac(val)), lu);
      if (Math.abs(ru.num) <= 9) {
        const candidate = { x_val: makeFrac(val), lx, lu, rx, ru };
        if (!isEquationOrSolutionRepeated(candidate, false)) return candidate;
      }
    }
    return { x_val: makeFrac(4), lx: makeFrac(2), lu: makeFrac(-1), rx: makeFrac(1), ru: makeFrac(3) };
  }

  function generateRandomFractionEquation() {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    const denPool = [2, 3, 4, 5, 6];

    for (const strictSol of [true, false]) {
      let attempts = 0;
      while (attempts < 700) {
        attempts++;
        const d = denPool[randInt(0, denPool.length - 1)];
        const xNum = randInt(-7, 8) || 1;
        const x_val = makeFrac(xNum, d);

        const useFracCoef = Math.random() < 0.45;
        let lx, rx;
        if (useFracCoef) {
          const cDen = 2;
          let ln = randInt(1, 5);
          let rn = randInt(-2, 3);
          if (ln === rn) ln += 2;
          lx = makeFrac(ln, cDen);
          rx = makeFrac(rn, cDen);
        } else {
          let l = randInt(2, 4);
          let r = randInt(0, 2);
          if (l === r) l++;
          lx = makeFrac(l, 1);
          rx = makeFrac(r, 1);
        }

        const lu = makeFrac(randInt(-4, 4), Math.random() < 0.5 ? 2 : 1);
        const diffX = subFrac(lx, rx);
        const ru = addFrac(mulFrac(diffX, x_val), lu);

        if (Math.abs(fracToFloat(ru)) > 9 || ru.den > 6) continue;
        const candidate = { x_val, lx, lu, rx, ru };
        if (!isEquationOrSolutionRepeated(candidate, strictSol)) {
          return candidate;
        }
      }
    }

    return { x_val: makeFrac(7, 2), lx: makeFrac(2), lu: makeFrac(-1), rx: makeFrac(0), ru: makeFrac(6) };
  }

  function pushFracBoxes(arr, frac, kind) {
    const f = makeFrac(frac.num, frac.den);
    if (f.num === 0) return;
    const sign = f.num > 0 ? 1 : -1;
    const absN = Math.abs(f.num);

    if (f.den === 1) {
      for (let i = 0; i < absN; i++) {
        arr.push({ id: nextId++, kind, num: sign, den: 1 });
      }
    } else {
      const whole = Math.floor(absN / f.den);
      const rem = absN % f.den;
      for (let i = 0; i < whole; i++) {
        arr.push({ id: nextId++, kind, num: sign, den: 1 });
      }
      for (let i = 0; i < rem; i++) {
        arr.push({ id: nextId++, kind, num: sign, den: f.den });
      }
    }
  }

  function applyEquationToBoard(eq) {
    if (currentMode !== 'symbolic') setBoardModeVisibility(false);
    currentEquation = eq;
    currentIneqOp = eq.op || null;
    lastIneqThresholdState = null;
    markEquationUsed(eq);
    alreadyScored = false;
    state.xValue = makeFrac(eq.x_val.num, eq.x_val.den);
    state.left = []; state.right = []; undoStack = []; stepHistory = []; movesMade = 0; nextId = 1;
    document.getElementById('btn-undo').disabled = true;
    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('solve-x-input').value = '';
    syncSolvePromptBar(false, false);
    document.getElementById('op-dialog-overlay').style.display = 'none';

    pushFracBoxes(state.left, eq.lx, 'x');
    pushFracBoxes(state.left, eq.lu, 'u');
    pushFracBoxes(state.right, eq.rx, 'x');
    pushFracBoxes(state.right, eq.ru, 'u');

    startEquationTimer();
    updateProfileHUD();
    if (eq.title) showToast(eq.title);
    recordStep(currentIneqOp ? 'Inecuación inicial' : 'Ecuación inicial');
    renderAll();
  }

  function resetCurrentEquation() {
    if (currentMode === 'symbolic' && currentEquation) { profile.streak = 0; saveProfileToStorage(); updateProfileHUD(); applySymbolicEquation(currentEquation); return; }
    if (currentEquation) { profile.streak = 0; saveProfileToStorage(); updateProfileHUD(); applyEquationToBoard(currentEquation); }
  }

  function loadNextEquation() {
    if (currentMode === 'symbolic') {
      loadNextSymbolicEquation();
      return;
    }
    if (currentMode === 'academy') {
      academyIndex = (academyIndex + 1) % ACADEMY_LEVELS.length;
      applyEquationToBoard(ACADEMY_LEVELS[academyIndex]);
    } else if (currentMode === 'fractions') {
      fractionIndex++;
      if (fractionIndex < FRACTION_CURRICULUM.length) {
        applyEquationToBoard(FRACTION_CURRICULUM[fractionIndex]);
      } else {
        applyEquationToBoard(generateRandomFractionEquation());
      }
    } else if (currentMode === 'traps') {
      trapIndex = (trapIndex + 1) % TRAP_EQUATIONS.length;
      applyEquationToBoard(TRAP_EQUATIONS[trapIndex]);
    } else if (currentMode === 'ineq') {
      ineqIndex = (ineqIndex + 1) % INEQUALITY_CURRICULUM.length;
      applyEquationToBoard(INEQUALITY_CURRICULUM[ineqIndex]);
    } else {
      if (currentMode === 'custom') currentMode = 'campaign';
      applyEquationToBoard(generateUniqueCampaignEquation());
    }
  }

  document.getElementById('btn-undo').addEventListener('click', undoLastAction);
  document.getElementById('btn-reset').addEventListener('click', resetCurrentEquation);
  document.getElementById('btn-next').addEventListener('click', loadNextEquation);
  document.getElementById('btn-continue').addEventListener('click', loadNextEquation);

  function recordStep(description, customEqStr = null, extraLines = [], isCheck = false) {
    const L = getSideStats('left');
    const R = getSideStats('right');
    const isBalanced = isCheck ? true : (Math.abs(fracToFloat(subFrac(R.totalMass, L.totalMass))) < 0.0001);
    const defaultOp = currentIneqOp ? formatIneqOp(currentIneqOp) : (isBalanced ? "=" : "≠");
    const eqStr = customEqStr || (formatExpression(L.xTotal, L.uTotal) + " " + defaultOp + " " + formatExpression(R.xTotal, R.uTotal));
    if (stepHistory.length > 0 && stepHistory[stepHistory.length - 1].eqStr === eqStr && stepHistory[stepHistory.length - 1].description === description) return;
    stepHistory.push({ description, eqStr, extraLines, isBalanced: currentIneqOp ? true : isBalanced, isCheck });
    renderHistory();
  }

  function renderHistory() {
    const list = document.getElementById('notebook-list');
    list.innerHTML = '';
    document.getElementById('move-count-badge').textContent = movesMade + " movs";
    stepHistory.forEach((step, idx) => {
      const card = document.createElement('div');
      const isLatest = idx === stepHistory.length - 1;
      card.className = "log-item " + (step.isCheck ? "check-step " : "") + (isLatest ? "active " : "") + (!step.isBalanced ? "warn" : "");
      const extrasHtml = (step.extraLines || []).map(line => {
        if (typeof line === 'object' && line !== null) {
          return '<div class="log-subline"><span class="log-subline-title">' + line.label + '</span>' + line.expr + '</div>';
        }
        return '<div class="log-subline">' + line + '</div>';
      }).join('');
      if (step.isCheck) {
        card.innerHTML = '<div class="log-meta">' + (idx + 1) + '. ' + step.description + '</div>' + extrasHtml + '<div class="log-subline"><span class="log-subline-title">Resultado:</span><span class="log-math">' + step.eqStr + '</span></div>';
      } else {
        card.innerHTML = '<div class="log-meta">' + (idx + 1) + '. ' + step.description + '</div><div class="log-math">' + step.eqStr + '</div>' + extrasHtml;
      }
      list.appendChild(card);
    });
    list.scrollTop = list.scrollHeight;
  }

  const isBalloon = item => item.num < 0;
  function getItemText(item) {
    if (item.kind === 'x') {
      if (item.den === 1) {
        if (item.num === 1) return 'x';
        if (item.num === -1) return '-x';
        return item.num + 'x';
      }
      const absN = Math.abs(item.num);
      const sign = item.num < 0 ? '-' : '';
      return absN === 1 ? sign + 'x/' + item.den : sign + '(' + absN + '/' + item.den + ')x';
    } else {
      if (item.den === 1) return item.num > 0 ? '+' + item.num : String(item.num);
      return (item.num > 0 ? '+' : '-') + Math.abs(item.num) + '/' + item.den;
    }
  }
  function getItemClass(item) {
    if (item.kind === 'x') {
      if (item.den === 1) return item.num > 0 ? 'box-x' : 'box-nx';
      return item.num > 0 ? 'box-frac-x' : 'box-frac-nx';
    } else {
      if (item.den === 1) return item.num > 0 ? 'box-pos' : 'box-neg';
      return item.num > 0 ? 'box-frac-pos' : 'box-frac-neg';
    }
  }
  function getItemLabel(item) {
    const prefix = item.num < 0 ? 'Globo ' : 'Pesa ';
    return prefix + getItemText(item);
  }
  function getShortItemLabel(item) {
    return (item.num < 0 ? '🎈' : '') + getItemText(item);
  }

  let activeDrag = null;
  let explicitEqTimer = null;

  function scheduleEquationResolve(delayMs = 650) {
    clearTimeout(explicitEqTimer);
    explicitEqTimer = setTimeout(() => {
      explicitEqTimer = null;
      if (!activeDrag) {
        const Lnow = getSideStats('left'), Rnow = getSideStats('right');
        document.getElementById('eq-left').textContent = formatExpression(Lnow.xTotal, Lnow.uTotal);
        document.getElementById('eq-right').textContent = formatExpression(Rnow.xTotal, Rnow.uTotal);
      }
    }, delayMs);
  }
  const dragGhost = document.getElementById('drag-ghost');
  const ghostBox = document.getElementById('ghost-box');
  const ghostLabel = document.getElementById('ghost-label');
  const portalLine = document.getElementById('portal-line');
  const portalPill = document.getElementById('portal-pill');

  function formatAppendedTerm(baseExpr, item) {
    const isNeg = item.num < 0;
    const absItem = { kind: item.kind, num: Math.abs(item.num), den: item.den };
    const termStr = item.kind === 'x' ? formatXTerm(absItem, false) : formatFrac(absItem, false);
    if (baseExpr === '0') {
      return isNeg ? '-' + termStr : termStr;
    }
    return baseExpr + (isNeg ? ' - ' + termStr : ' + ' + termStr);
  }

  function updateProvisionalBoard(cx, cy) {
    const L = getSideStats('left');
    const R = getSideStats('right');
    let lx = L.xTotal, lu = L.uTotal, rx = R.xTotal, ru = R.uTotal;
    let leftMass = L.totalMass, rightMass = R.totalMass;

    const eqLeftEl = document.getElementById('eq-left');
    const eqRightEl = document.getElementById('eq-right');
    const eqSign = document.getElementById('eq-sign');
    const pivotCore = document.getElementById('pivot-core');
    const beamNeedle = document.getElementById('beam-needle');

    if (!activeDrag) return;

    const panL = document.getElementById('pan-left');
    const panR = document.getElementById('pan-right');
    const overLeft = cx !== undefined && isInside(cx, cy, panL);
    const overRight = cx !== undefined && isInside(cx, cy, panR);

    const outsideOrigin = (activeDrag.source === 'left' && !overLeft) ||
                          (activeDrag.source === 'right' && !overRight);

    if (outsideOrigin) {
      const origF = makeFrac(activeDrag.item.num, activeDrag.item.den);
      const origMass = activeDrag.item.kind === 'x' ? mulFrac(origF, state.xValue) : origF;
      if (activeDrag.source === 'left') {
        if (activeDrag.item.kind === 'x') lx = subFrac(lx, origF);
        else lu = subFrac(lu, origF);
        leftMass = subFrac(leftMass, origMass);
      } else {
        if (activeDrag.item.kind === 'x') rx = subFrac(rx, origF);
        else ru = subFrac(ru, origF);
        rightMass = subFrac(rightMass, origMass);
      }
    }

    let leftText = formatExpression(lx, lu);
    let rightText = formatExpression(rx, ru);

    const targetSide = overLeft ? 'left' : (overRight ? 'right' : null);
    if (targetSide && targetSide !== activeDrag.source) {
      const stageRect = document.getElementById('stage').getBoundingClientRect();
      const midX = stageRect.left + stageRect.width / 2;
      let effItem = { ...activeDrag.item };
      if ((activeDrag.source === 'left' && cx > midX) || (activeDrag.source === 'right' && cx < midX)) {
        effItem.num = -effItem.num;
      }
      const effF = makeFrac(effItem.num, effItem.den);
      const effMass = effItem.kind === 'x' ? mulFrac(effF, state.xValue) : effF;

      if (targetSide === 'left') {
        leftText = formatAppendedTerm(leftText, effItem);
        leftMass = addFrac(leftMass, effMass);
      } else {
        rightText = formatAppendedTerm(rightText, effItem);
        rightMass = addFrac(rightMass, effMass);
      }
    }

    eqLeftEl.textContent = leftText;
    eqRightEl.textContent = rightText;

    const diff = fracToFloat(subFrac(rightMass, leftMass));
    const isBalanced = Math.abs(diff) < 0.0001;

    if (currentIneqOp) {
      eqSign.textContent = formatIneqOp(currentIneqOp);
      eqSign.className = 'eq-operator op-ineq';
      targetAngle = isBalanced
        ? getInequalityVisualTilt(currentIneqOp, false)
        : Math.max(-20, Math.min(20, diff * 2.5));
      pivotCore.setAttribute('fill', '#fbbf24');
      beamNeedle.setAttribute('fill', '#fbbf24');
      return;
    }

    targetAngle = isBalanced ? 0 : Math.max(-20, Math.min(20, diff * 2.5));

    if (isBalanced) {
      eqSign.textContent = '=';
      eqSign.className = 'eq-operator op-eq';
      pivotCore.setAttribute('fill', '#38bdf8');
      beamNeedle.setAttribute('fill', '#38bdf8');
    } else {
      eqSign.textContent = diff > 0 ? '<' : '>';
      eqSign.className = 'eq-operator op-neq';
      pivotCore.setAttribute('fill', '#fb7185');
      beamNeedle.setAttribute('fill', '#fb7185');
    }
  }

  function startPointerDrag(e, item, source) {
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    e.preventDefault();
    clearTimeout(explicitEqTimer);
    explicitEqTimer = null;
    const offsetY = e.pointerType === 'touch' ? -28 : 0;
    activeDrag = {
      id: item.id,
      item: { kind: item.kind, num: item.num, den: item.den },
      source,
      crossedPortal: false,
      sourceEl: e.currentTarget,
      offsetY
    };
    if (source !== 'dock') {
      e.currentTarget.style.opacity = '0.2';
      sfx.pop();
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
    let effItem = { ...activeDrag.item }, crossed = false;
    if ((activeDrag.source === 'left' && cx > midX) || (activeDrag.source === 'right' && cx < midX)) {
      effItem.num = -effItem.num;
      crossed = true;
    }

    const distToMid = Math.abs(cx - midX);
    const defaultPortalText = getDefaultPortalText();
    if (crossed !== activeDrag.crossedPortal) {
      activeDrag.crossedPortal = crossed;
      if (crossed) {
        sfx.flip(); portalLine.classList.add('active'); portalPill.classList.add('flipping');
        portalPill.textContent = "⚡ ¡Signo invertido! (" + getShortItemLabel(activeDrag.item) + " → " + getShortItemLabel(effItem) + ")";
      } else {
        portalLine.classList.remove('active'); portalLine.style.boxShadow = ''; portalLine.style.width = ''; portalPill.classList.remove('flipping');
        portalPill.textContent = defaultPortalText;
      }
    } else if (!crossed && activeDrag.source !== 'dock' && distToMid < 42) {
      portalLine.style.boxShadow = '0 0 18px rgba(56, 189, 248, 0.95)';
      portalLine.style.width = '4px';
    } else if (!crossed) {
      portalLine.style.boxShadow = '';
      portalLine.style.width = '';
    }
    ghostBox.className = "box " + getItemClass(effItem);
    ghostBox.style.width = '';
    ghostBox.style.height = '';
    ghostBox.style.fontSize = '';
    applyProportionalDimensions(ghostBox, effItem);
    ghostBox.textContent = getItemText(effItem);
    ghostLabel.style.display = crossed ? 'block' : 'none';
    if (crossed) ghostLabel.textContent = "Cruza '" + (currentIneqOp ? formatIneqOp(currentIneqOp) : "=") + "' → " + getItemLabel(effItem);

    document.querySelectorAll('.box.merge-target').forEach(b => b.classList.remove('merge-target'));
    const hoveredTarget = findHoveredMergeBox(cx, cy, activeDrag.id, effItem);
    if (hoveredTarget) {
      hoveredTarget.el.classList.add('merge-target');
      ghostLabel.style.display = 'block';
      const combined = addFrac(makeFrac(effItem.num, effItem.den), makeFrac(hoveredTarget.item.num, hoveredTarget.item.den));
      const resTxt = combined.num === 0
        ? '0 (se anulan)'
        : (effItem.kind === 'x' ? formatXTerm(combined, true) : formatFrac(combined, true));
      ghostLabel.textContent = "✨ Soltar encima → " + resTxt;
    }

    const panL = document.getElementById('pan-left'), panR = document.getElementById('pan-right'), trash = document.getElementById('trash-zone');
    panL.classList.toggle('drag-over', isInside(cx, cy, panL));
    panR.classList.toggle('drag-over', isInside(cx, cy, panR));
    trash.classList.toggle('drag-over', isInside(cx, cy, trash));

    updateProvisionalBoard(cx, cy);
  }

  function getDefaultPortalText() {
    if (!currentIneqOp) return "⚡ Cruzar '=' cambia pesa ↔ globo";
    const sym = formatIneqOp(currentIneqOp);
    if (currentIneqOp === '>') return "⚖️ Platillo izq. más pesado (L > R) · Cruzar '" + sym + "' cambia signo";
    if (currentIneqOp === '<') return "⚖️ Platillo der. más pesado (L < R) · Cruzar '" + sym + "' cambia signo";
    if (currentIneqOp === '>=') return "📳 L ≥ R · Vibración al tocar el límite exacto (=)";
    return "📳 L ≤ R · Vibración al tocar el límite exacto (=)";
  }

  function canDirectMergeItems(a, b) {
    if (a.kind !== b.kind) return false;
    if (a.den === b.den && a.num === -b.num) return true;
    if (a.den > 1 && a.den === b.den && Math.sign(a.num) === Math.sign(b.num)) return true;
    if (a.den === 1 && b.den === 1 && Math.sign(a.num) === Math.sign(b.num)) return true;
    return false;
  }

  function findHoveredMergeBox(cx, cy, draggedId, effItem) {
    for (const side of ['left', 'right']) {
      for (const it of state[side]) {
        if (it.id === draggedId) continue;
        if (!canDirectMergeItems(it, effItem)) continue;
        const el = document.querySelector('.box[data-id="' + it.id + '"]');
        if (!el) continue;
        const r = el.getBoundingClientRect();
        if (cx >= r.left - 6 && cx <= r.right + 6 && cy >= r.top - 6 && cy <= r.bottom + 6) {
          return { side, item: it, el };
        }
      }
    }
    return null;
  }

  function isInside(x, y, el) {
    const r = el.getBoundingClientRect();
    const extraTop = el.classList && el.classList.contains('pan-zone') ? 75 : 24;
    return x >= r.left - 28 && x <= r.right + 28 && y >= r.top - extraTop && y <= r.bottom + 28;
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
    portalPill.textContent = getDefaultPortalText();
    dragGhost.style.display = 'none';
    if (activeDrag.sourceEl && activeDrag.source !== 'dock') activeDrag.sourceEl.style.opacity = '1';

    document.querySelectorAll('.box.merge-target').forEach(b => b.classList.remove('merge-target'));
    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const midX = stageRect.left + stageRect.width / 2;
    let effDropItem = { ...activeDrag.item };
    if ((activeDrag.source === 'left' && e.clientX > midX) || (activeDrag.source === 'right' && e.clientX < midX)) {
      effDropItem.num = -effDropItem.num;
    }

    const directMerge = findHoveredMergeBox(e.clientX, dropY, activeDrag.id, effDropItem);
    if (directMerge) {
      saveUndoSnapshot(); movesMade++;
      if (activeDrag.source !== 'dock' && activeDrag.source !== directMerge.side) {
        state[activeDrag.source] = state[activeDrag.source].filter(i => i.id !== activeDrag.id);
      } else if (activeDrag.source === directMerge.side) {
        state[directMerge.side] = state[directMerge.side].filter(i => i.id !== activeDrag.id);
      }

      const targetIt = directMerge.item;
      const sumF = addFrac(makeFrac(targetIt.num, targetIt.den), makeFrac(effDropItem.num, effDropItem.den));
      const r = directMerge.el.getBoundingClientRect();
      spawnParticles(r.left - stageRect.left + r.width / 2, r.top - stageRect.top + r.height / 2, ['#34d399', '#fde047', '#38bdf8', '#fff'], 22, 6);

      state[directMerge.side] = state[directMerge.side].filter(i => i.id !== targetIt.id);
      if (sumF.num !== 0 && sumF.den === 1 && Math.abs(sumF.num) > 1) {
        state[directMerge.side].push({ id: nextId++, kind: effDropItem.kind, num: sumF.num, den: 1 });
      } else {
        pushFracBoxes(state[directMerge.side], sumF, effDropItem.kind);
      }

      const mergedLabel = sumF.num === 0
        ? '0'
        : (effDropItem.kind === 'x' ? formatXTerm(sumF, true) : formatFrac(sumF, true));
      sfx.flip();
      showToast("✨ " + getItemText(effDropItem) + " + " + getItemText(targetIt) + " → " + mergedLabel, false, 2200);
      const desc = "Combinado " + getItemText(effDropItem) + " con " + getItemText(targetIt) + " → " + mergedLabel;
      activeDrag = null;
      renderAll();
      recordStep(desc);
      return;
    }

    const targetSide = isInside(e.clientX, dropY, panL) ? 'left' : (isInside(e.clientX, dropY, panR) ? 'right' : null);
    const relSym = currentIneqOp ? formatIneqOp(currentIneqOp) : "=";
    if (targetSide) {
      if (activeDrag.source === 'dock') {
        saveUndoSnapshot(); movesMade++;
        const Lpre = getSideStats('left'), Rpre = getSideStats('right');
        const explicitLeft = targetSide === 'left' ? formatAppendedTerm(formatExpression(Lpre.xTotal, Lpre.uTotal), activeDrag.item) : formatExpression(Lpre.xTotal, Lpre.uTotal);
        const explicitRight = targetSide === 'right' ? formatAppendedTerm(formatExpression(Rpre.xTotal, Rpre.uTotal), activeDrag.item) : formatExpression(Rpre.xTotal, Rpre.uTotal);

        state[targetSide].push({ id: nextId++, kind: activeDrag.item.kind, num: activeDrag.item.num, den: activeDrag.item.den });
        sfx.pop();
        const explicitEq = explicitLeft + " " + relSym + " " + explicitRight;
        const desc = "Añadido " + getItemLabel(activeDrag.item) + " (" + explicitEq + ")";
        activeDrag = null;
        renderAll();
        document.getElementById('eq-left').textContent = explicitLeft;
        document.getElementById('eq-right').textContent = explicitRight;
        scheduleEquationResolve(700);
        if (!checkZeroPairsAndCombine(targetSide, desc)) recordStep(desc);
        return;
      } else if (activeDrag.source !== targetSide) {
        saveUndoSnapshot(); movesMade++;
        const oldSide = activeDrag.source;
        const flippedItem = { id: activeDrag.id, kind: activeDrag.item.kind, num: -activeDrag.item.num, den: activeDrag.item.den };
        state[oldSide] = state[oldSide].filter(i => i.id !== activeDrag.id);

        const Lpre = getSideStats('left'), Rpre = getSideStats('right');
        const explicitLeft = targetSide === 'left' ? formatAppendedTerm(formatExpression(Lpre.xTotal, Lpre.uTotal), flippedItem) : formatExpression(Lpre.xTotal, Lpre.uTotal);
        const explicitRight = targetSide === 'right' ? formatAppendedTerm(formatExpression(Rpre.xTotal, Rpre.uTotal), flippedItem) : formatExpression(Rpre.xTotal, Rpre.uTotal);

        state[targetSide].push(flippedItem);
        const explicitEq = explicitLeft + " " + relSym + " " + explicitRight;
        const desc = "Cruza '" + relSym + "': " + getShortItemLabel(activeDrag.item) + " → " + getShortItemLabel(flippedItem) + " (" + explicitEq + ")";
        activeDrag = null;
        renderAll();
        document.getElementById('eq-left').textContent = explicitLeft;
        document.getElementById('eq-right').textContent = explicitRight;
        scheduleEquationResolve(700);
        if (!checkZeroPairsAndCombine(targetSide, desc)) recordStep(desc);
        return;
      }
    } else if (isInside(e.clientX, dropY, trash) && activeDrag.source !== 'dock') {
      saveUndoSnapshot(); movesMade++;
      const oldSide = activeDrag.source;
      const origItem = activeDrag.item;
      state[oldSide] = state[oldSide].filter(i => i.id !== activeDrag.id);
      activeDrag = null;
      sfx.pop(); renderAll();
      recordStep("Quitado " + getItemLabel(origItem) + " de " + (oldSide === 'left' ? 'izq' : 'der'));
      return;
    }

    activeDrag = null;
    renderAll();
  });

  document.querySelectorAll('.dock-bar .box').forEach(sp => {
    sp.addEventListener('pointerdown', e => {
      const item = {
        id: null,
        kind: sp.dataset.kind,
        num: parseInt(sp.dataset.num, 10),
        den: parseInt(sp.dataset.den, 10)
      };
      startPointerDrag(e, item, 'dock');
    });
  });

  function checkZeroPairsAndCombine(side, desc) {
    const arr = state[side];
    for (let i = 0; i < arr.length; i++) {
      for (let j = i + 1; j < arr.length; j++) {
        if (arr[i].kind === arr[j].kind && arr[i].den === arr[j].den && arr[i].num === -arr[j].num) {
          const id1 = arr[i].id, id2 = arr[j].id;
          const el1 = document.querySelector('.box[data-id="' + id1 + '"]'), el2 = document.querySelector('.box[data-id="' + id2 + '"]');
          if (el1 && el2) {
            const r = el1.getBoundingClientRect(), sr = document.getElementById('stage').getBoundingClientRect();
            spawnParticles(r.left - sr.left + 18, r.top - sr.top + 18, ['#fbbf24', '#60a5fa', '#fb7185', '#fff'], 24, 6);
            el1.classList.add('annihilating'); el2.classList.add('annihilating'); sfx.boom();
          }
          showToast("💥 ¡Pesa + Globo = 0! Se neutralizan", false, 1800);
          setTimeout(() => {
            state[side] = state[side].filter(it => it.id !== id1 && it.id !== id2);
            if (!checkZeroPairsAndCombine(side, desc)) { renderAll(); recordStep(desc + " (= 0)"); }
          }, 340);
          return true;
        }
      }
    }

    for (const kind of ['x', 'u']) {
      for (const sign of [1, -1]) {
        const fracs = arr.filter(it => it.kind === kind && it.den > 1 && Math.sign(it.num) === sign);
        const byDen = {};
        fracs.forEach(f => {
          byDen[f.den] = byDen[f.den] || [];
          byDen[f.den].push(f);
        });
        for (const denStr of Object.keys(byDen)) {
          const den = parseInt(denStr, 10);
          const group = byDen[den];
          if (group.length >= den) {
            const toMerge = group.slice(0, den);
            const mergeIds = new Set(toMerge.map(m => m.id));
            state[side] = state[side].filter(it => !mergeIds.has(it.id));
            state[side].push({ id: nextId++, kind, num: sign, den: 1 });
            sfx.flip();
            const unitLabel = kind === 'x'
              ? (sign < 0 ? '-x/' + den : 'x/' + den)
              : ((sign < 0 ? '-' : '+') + '1/' + den);
            const wholeLabel = kind === 'x' ? (sign < 0 ? '-x' : 'x') : (sign < 0 ? '-1' : '+1');
            showToast("✨ " + den + " fichas de " + unitLabel + " forman " + wholeLabel, false, 2000);
            renderAll();
            recordStep(desc + " (agrupado entero)");
            return true;
          }
        }
      }
    }
    return false;
  }

  const sameItemSignature = (a, b) => a.kind === b.kind && a.num === b.num && a.den === b.den;
  const hasMirrorPairs = () => state.left.some(l => state.right.some(r => sameItemSignature(l, r)));

  function formatSimplifyLabel(item) {
    if (item.kind === 'x' && item.den === 1) {
      if (item.num === 1) return 'x';
      if (item.num === -1) return '-x';
      return item.num + 'x';
    }
    if (item.kind === 'u' && item.den === 1) {
      if (item.num === 1) return '+1';
      if (item.num === -1) return '-1';
      return item.num > 0 ? '+' + item.num : String(item.num);
    }
    return getItemText(item);
  }

  function cancelMirrorPairs() {
    if (currentMode === 'symbolic') { simplifySymbolicBothSides(); return; }
    for (const lItem of state.left) {
      const rItem = state.right.find(r => sameItemSignature(lItem, r));
      if (rItem) {
        saveUndoSnapshot();
        movesMade++;

        const sr = document.getElementById('stage').getBoundingClientRect();
        [lItem.id, rItem.id].forEach(id => {
          const el = document.querySelector('.box[data-id="' + id + '"]');
          if (el) {
            const r = el.getBoundingClientRect();
            spawnParticles(r.left - sr.left + r.width / 2, r.top - sr.top + r.height / 2, ['#c084fc', '#38bdf8', '#fff'], 18, 5);
          }
        });
        sfx.boom();

        const symLabel = formatSimplifyLabel(lItem);
        state.left = state.left.filter(i => i.id !== lItem.id);
        state.right = state.right.filter(i => i.id !== rItem.id);
        renderAll();

        const msg = "Simplificado " + symLabel + " en ambos lados";
        showToast("⚡ " + msg, true, 2400);
        recordStep(msg);
        return;
      }
    }
    showToast("ℹ️ No hay ninguna ficha igual en ambos lados para simplificar", false, 2200);
  }

  function animateScalePulse(color) {
    const sr = document.getElementById('stage').getBoundingClientRect();
    ['pan-left', 'pan-right'].forEach(pid => {
      const pEl = document.getElementById(pid);
      const r = pEl.getBoundingClientRect();
      spawnParticles(r.left - sr.left + r.width / 2, r.top - sr.top + r.height / 2, [color, '#ffffff', '#fde047'], 26, 6);
      pEl.style.transition = 'transform 0.22s ease, box-shadow 0.22s ease';
      pEl.style.boxShadow = '0 0 28px ' + color;
      setTimeout(() => { pEl.style.boxShadow = ''; }, 420);
    });
  }

  /* =========================================================
     DIÁLOGO DE OPERACIÓN MANUAL (Dividir / Multiplicar libre)
     ========================================================= */
  let currentOpMode = 'div';

  function parseUserScalar(rawStr) {
    const clean = (rawStr || '').trim().replace(',', '.');
    if (!clean) return null;
    if (clean.includes('/')) {
      return parseFracToken(clean);
    }
    if (/^[+\-]?\d+(\.\d+)?$/.test(clean)) {
      const val = parseFloat(clean);
      if (isNaN(val) || val === 0) return null;
      if (Number.isInteger(val)) return makeFrac(val, 1);
      const decimals = clean.split('.')[1].length;
      const scale = Math.pow(10, Math.min(4, decimals));
      return makeFrac(Math.round(val * scale), scale);
    }
    return null;
  }

  function applyScalarToSideVisually(side, opMode, scalarFrac) {
    const stats = getSideStats(side);
    const newX = opMode === 'div' ? divFrac(stats.xTotal, scalarFrac) : mulFrac(stats.xTotal, scalarFrac);
    const newU = opMode === 'div' ? divFrac(stats.uTotal, scalarFrac) : mulFrac(stats.uTotal, scalarFrac);
    state[side] = [];
    pushFracBoxes(state[side], newX, 'x');
    pushFracBoxes(state[side], newU, 'u');
  }

  function openOperationDialog(mode) {
    const L = getSideStats('left'), R = getSideStats('right');
    const isBalanced = Math.abs(fracToFloat(subFrac(R.totalMass, L.totalMass))) < 0.0001;
    if (!isBalanced && !currentIneqOp) {
      showToast("⚠️ Equilibra primero ambos platillos antes de dividir o multiplicar");
      return;
    }
    currentOpMode = mode;
    const overlay = document.getElementById('op-dialog-overlay');
    const titleEl = document.getElementById('op-dialog-title');
    const eqEl = document.getElementById('op-dialog-eq');
    const descEl = document.getElementById('op-dialog-desc');
    const symEl = document.getElementById('op-dialog-symbol');
    const inputEl = document.getElementById('op-dialog-input');
    const presetsEl = document.getElementById('op-dialog-presets');
    const fbEl = document.getElementById('op-dialog-feedback');
    const relSym = currentIneqOp ? formatIneqOp(currentIneqOp) : "=";

    eqEl.textContent = formatExpression(L.xTotal, L.uTotal) + " " + relSym + " " + formatExpression(R.xTotal, R.uTotal);
    inputEl.value = '';
    fbEl.textContent = '';
    const prevEl = document.getElementById('op-dialog-preview');
    if (prevEl) { prevEl.style.display = 'none'; prevEl.textContent = ''; }

    if (mode === 'div') {
      titleEl.textContent = "➗ Dividir ambos lados";
      descEl.textContent = currentIneqOp
        ? "Elige entre qué número dividir ambos lados (si divides entre un negativo, se invierte " + relSym + "):"
        : "Tú decides entre qué número dividir ambos platillos (ej. 2, 3, -1, -2):";
      symEl.textContent = "÷";
      inputEl.placeholder = "ej: 2";
    } else {
      titleEl.textContent = "✖️ Multiplicar ambos lados";
      descEl.textContent = currentIneqOp
        ? "Elige por qué número multiplicar ambos lados (si multiplicas por un negativo, se invierte " + relSym + "):"
        : "Tú decides por qué número multiplicar ambos platillos (ej. 2, 3, -1):";
      symEl.textContent = "×";
      inputEl.placeholder = "ej: 2";
    }

    presetsEl.innerHTML = '';
    [-1, 2, 3, 4, 5].forEach(num => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'op-preset-btn';
      b.textContent = (mode === 'div' ? '÷ ' : '× ') + num;
      b.addEventListener('click', () => {
        inputEl.value = String(num);
        fbEl.textContent = '';
        updateBalanceOpLivePreview();
        inputEl.focus();
      });
      presetsEl.appendChild(b);
    });

    overlay.style.display = 'flex';
    setTimeout(() => inputEl.focus(), 60);
  }

  function getSmartOpSuggestion(L, R, mode) {
    const activeX = L.xTotal.num !== 0 ? L.xTotal : R.xTotal;
    if (mode === 'div') {
      if (activeX.num !== 0 && activeX.den === 1 && Math.abs(activeX.num) > 1) {
        return "Prueba dividir entre " + activeX.num + " para dejar la x sola.";
      }
      if (activeX.num < 0 && activeX.den === 1) {
        return "Prueba dividir entre -1 para cambiar el signo.";
      }
      return "Prueba con un divisor pequeño como 2, 3, 4 o -1.";
    } else {
      const dens = [L.xTotal.den, L.uTotal.den, R.xTotal.den, R.uTotal.den].filter(d => d > 1);
      if (dens.length > 0) {
        const mcm = dens.reduce((acc, d) => lcm(acc, d), 1);
        return "Prueba multiplicar por " + mcm + " para eliminar denominadores.";
      }
      if (activeX.num < 0) {
        return "Prueba multiplicar por -1 para volver positiva la x.";
      }
      return "Prueba con un factor pequeño como 2, 3 o -1.";
    }
  }

  function updateBalanceOpLivePreview() {
    const inputEl = document.getElementById('op-dialog-input');
    const prevEl = document.getElementById('op-dialog-preview');
    const fbEl = document.getElementById('op-dialog-feedback');
    if (!inputEl || !prevEl) return;
    const scalar = parseUserScalar(inputEl.value);
    if (!scalar || scalar.num === 0) {
      prevEl.style.display = 'none';
      return;
    }
    const L = getSideStats('left'), R = getSideStats('right');
    const nxL = currentOpMode === 'div' ? divFrac(L.xTotal, scalar) : mulFrac(L.xTotal, scalar);
    const nuL = currentOpMode === 'div' ? divFrac(L.uTotal, scalar) : mulFrac(L.uTotal, scalar);
    const nxR = currentOpMode === 'div' ? divFrac(R.xTotal, scalar) : mulFrac(R.xTotal, scalar);
    const nuR = currentOpMode === 'div' ? divFrac(R.uTotal, scalar) : mulFrac(R.uTotal, scalar);
    const sym = currentOpMode === 'div' ? '÷' : '×';
    const nextRel = currentIneqOp ? formatIneqOp(scalar.num < 0 ? flipIneqOp(currentIneqOp) : currentIneqOp) : "=";
    const flipTag = (currentIneqOp && scalar.num < 0) ? "  [invierte a " + nextRel + "]" : "";
    prevEl.textContent = "Vista previa (" + sym + " " + formatFrac(scalar) + "):  " + formatExpression(nxL, nuL) + " " + nextRel + " " + formatExpression(nxR, nuR) + flipTag;
    prevEl.style.display = 'block';
    fbEl.textContent = '';
  }
  document.getElementById('op-dialog-input').addEventListener('input', updateBalanceOpLivePreview);

  function confirmOperationDialog() {
    const inputEl = document.getElementById('op-dialog-input');
    const fbEl = document.getElementById('op-dialog-feedback');
    const L = getSideStats('left'), R = getSideStats('right');
    const scalar = parseUserScalar(inputEl.value);
    if (!scalar || scalar.num === 0) {
      fbEl.textContent = "⚠️ Escribe un número distinto de cero (ej. 2, -1, 3 o 1/2).";
      return;
    }
    const absScalar = Math.abs(fracToFloat(scalar));
    if (absScalar > 15) {
      fbEl.textContent = "⚠️ " + formatFrac(scalar) + " es demasiado grande: no cabrían tantas fichas en los platillos. " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }
    if (absScalar < 0.08 || scalar.den > 12) {
      fbEl.textContent = "⚠️ " + formatFrac(scalar) + " es demasiado pequeño: crearía fracciones diminutas. " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }

    const testLX = currentOpMode === 'div' ? divFrac(L.xTotal, scalar) : mulFrac(L.xTotal, scalar);
    const testLU = currentOpMode === 'div' ? divFrac(L.uTotal, scalar) : mulFrac(L.uTotal, scalar);
    const testRX = currentOpMode === 'div' ? divFrac(R.xTotal, scalar) : mulFrac(R.xTotal, scalar);
    const testRU = currentOpMode === 'div' ? divFrac(R.uTotal, scalar) : mulFrac(R.uTotal, scalar);

    if ([testLX, testLU, testRX, testRU].some(f => Math.abs(fracToFloat(f)) > 20)) {
      fbEl.textContent = "⚠️ El resultado tendría más de 20 piezas en un platillo y no cabría. " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }
    if ([testLX, testLU, testRX, testRU].some(f => f.den > 12)) {
      fbEl.textContent = "⚠️ Esa operación genera fracciones con denominador mayor que 12 (demasiado pequeñas). " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }

    saveUndoSnapshot();
    movesMade++;
    applyScalarToSideVisually('left', currentOpMode, scalar);
    applyScalarToSideVisually('right', currentOpMode, scalar);
    const turnedNeg = scalar.num < 0 && currentIneqOp;
    if (turnedNeg) currentIneqOp = flipIneqOp(currentIneqOp);
    document.getElementById('op-dialog-overlay').style.display = 'none';

    sfx.flip();
    animateScalePulse(currentOpMode === 'div' ? '#34d399' : '#c084fc');
    renderAll();

    const opSym = currentOpMode === 'div' ? '÷' : '×';
    const opWord = currentOpMode === 'div' ? 'Dividimos' : 'Multiplicamos';
    const negNote = turnedNeg ? " · invierte signo a " + formatIneqOp(currentIneqOp) : "";
    const stepMsg = opWord + " ambos lados (" + opSym + " " + formatFrac(scalar) + ")" + negNote;
    showToast((currentOpMode === 'div' ? "➗ " : "✖️ ") + stepMsg, true, 3200);
    recordStep(stepMsg);
  }

  function flipAllSigns() {
    if (currentMode === 'symbolic') { flipSymbolicAllSigns(); return; }
    if (state.left.length === 0 && state.right.length === 0) return;
    saveUndoSnapshot();
    movesMade++;
    const stage = document.getElementById('stage');
    stage.classList.remove('flipping-scale');
    void stage.offsetWidth;
    stage.classList.add('flipping-scale');
    sfx.flip();

    setTimeout(() => {
      state.left = state.left.map(it => ({ ...it, num: -it.num }));
      state.right = state.right.map(it => ({ ...it, num: -it.num }));
      if (currentIneqOp) currentIneqOp = flipIneqOp(currentIneqOp);
      animateScalePulse('#fb7185');
      renderAll();
      const L = getSideStats('left'), R = getSideStats('right');
      const signSym = currentIneqOp ? formatIneqOp(currentIneqOp) : '=';
      const eqNow = formatExpression(L.xTotal, L.uTotal) + " " + signSym + " " + formatExpression(R.xTotal, R.uTotal);
      const flipNote = currentIneqOp ? " · Desigualdad invertida a " + signSym : "";
      showToast("🔄 ¡Signos invertidos! (" + eqNow + ")" + flipNote, true, 2800);
      recordStep("Cambio de signo global (× -1)" + (currentIneqOp ? " · gira a " + signSym : ""));
    }, 280);
  }

  function divideBothSides() { if (currentMode === 'symbolic') { openSymbolicInlineOp('div'); return; } openOperationDialog('div'); }
  function clearDenominators() { if (currentMode === 'symbolic') { openSymbolicInlineOp('mul'); return; } openOperationDialog('mul'); }

  /* =========================================================
     VERIFICACIÓN MANUAL DEL VALOR DE X POR PANTALLA
     ========================================================= */
  function syncSolvePromptBar(isIsolated = false, focusInput = false) {
    const bar = document.getElementById('solve-prompt-bar');
    const label = document.getElementById('solve-prompt-label');
    const prefix = document.getElementById('solve-prompt-prefix');
    const input = document.getElementById('solve-x-input');
    bar.style.display = 'flex';

    if (currentIneqOp) {
      if (prefix) prefix.style.display = 'none';
      input.style.width = '132px';
      input.placeholder = 'ej: x > 3, x <= -2';
      if (isIsolated) {
        bar.classList.add('isolated');
        label.style.color = '#a7f3d0';
        label.textContent = "🎯 ¡X aislada! Escribe la inecuación:";
      } else {
        bar.classList.remove('isolated');
        label.style.color = '#fde047';
        label.textContent = "🎯 Solución (ej. x > 3, x <= -2):";
      }
    } else {
      if (prefix) {
        prefix.style.display = 'inline';
        prefix.textContent = 'x =';
      }
      input.style.width = '105px';
      input.placeholder = 'ej: 4 o 3/2';
      if (isIsolated) {
        bar.classList.add('isolated');
        label.style.color = '#a7f3d0';
        label.textContent = "🎯 ¡X aislada! Escribe su valor:";
      } else {
        bar.classList.remove('isolated');
        label.style.color = '#bae6fd';
        label.textContent = "🎯 ¿Cuánto vale x?";
      }
    }

    if (focusInput && document.activeElement !== input) {
      setTimeout(() => input.focus(), 50);
    }
  }

  function triggerVictoryCelebration(solFrac, ineqOp = null) {
    if (alreadyScored) return;
    alreadyScored = true;
    clearInterval(timerIntervalId);
    const untimed = isUntimedLearningMode();
    const elapsedSec = getElapsedSeconds();
    const earnedXP = untimed ? 60 : Math.max(10, 60 - elapsedSec);

    document.getElementById('solve-prompt-bar').style.display = 'none';
    profile.solved++; profile.streak++;

    const activeOp = ineqOp || currentIneqOp;
    document.getElementById('victory-kicker').textContent = activeOp
      ? "¡Inecuación Resuelta!"
      : (untimed ? "¡Concepto Dominado!" : "¡Ecuación Equilibrada!");
    const stars = untimed ? '⭐⭐⭐' : (earnedXP >= 40 ? '⭐⭐⭐' : (earnedXP >= 20 ? '⭐⭐' : '⭐'));
    document.getElementById('victory-stars').textContent = stars;
    document.getElementById('victory-sol').textContent = activeOp
      ? "x " + formatIneqOp(activeOp) + " " + formatFrac(solFrac)
      : "x = " + formatFrac(solFrac);
    const nlEl = document.getElementById('ineq-number-line');
    if (nlEl) {
      if (activeOp) {
        nlEl.style.display = 'block';
        nlEl.innerHTML = buildNumberLineSVG(activeOp, solFrac);
      } else {
        nlEl.style.display = 'none';
        nlEl.innerHTML = '';
      }
    }

    const decEl = document.getElementById('victory-dec');
    if (solFrac.den > 1) {
      decEl.style.display = 'block';
      decEl.textContent = "Decimal equivalente: " + fracToFloat(solFrac).toFixed(3).replace(/\.?0+$/, '');
    } else {
      decEl.style.display = 'none';
    }

    if (untimed) {
      document.getElementById('vic-stat1-lbl').textContent = "Ritmo:";
      document.getElementById('vic-time').textContent = "Sin reloj";
      document.getElementById('vic-stat2-lbl').textContent = "Movimientos:";
      document.getElementById('vic-moves').textContent = String(movesMade);
      document.getElementById('vic-stat3-lbl').textContent = "Aprendizaje:";
      document.getElementById('vic-xp').textContent = "+" + earnedXP + " XP";
    } else {
      document.getElementById('vic-stat1-lbl').textContent = "Tiempo:";
      document.getElementById('vic-time').textContent = elapsedSec + "s";
      document.getElementById('vic-stat2-lbl').textContent = "Movimientos:";
      document.getElementById('vic-moves').textContent = String(movesMade);
      document.getElementById('vic-stat3-lbl').textContent = "Puntuación:";
      document.getElementById('vic-xp').textContent = earnedXP + " pts";
    }
    addXP(earnedXP); sfx.win();
    const w = fxCanvas.width, h = fxCanvas.height, pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a78bfa'];
    spawnParticles(w * 0.3, h * 0.35, pal, 45, 9); spawnParticles(w * 0.7, h * 0.35, pal, 45, 9);
    setTimeout(() => { document.getElementById('victory-overlay').style.display = 'flex'; }, 350);
  }

  function formatSubstitutedSide(xCoef, uTerm, solFrac) {
    const xf = makeFrac(xCoef.num, xCoef.den);
    const uf = makeFrac(uTerm.num, uTerm.den);
    const solStr = solFrac.num < 0 ? "(" + formatFrac(solFrac) + ")" : formatFrac(solFrac);
    const parts = [];

    if (xf.num !== 0) {
      if (xf.num === 1 && xf.den === 1) {
        parts.push(solStr);
      } else if (xf.num === -1 && xf.den === 1) {
        parts.push("-" + solStr);
      } else {
        const coefStr = xf.den === 1 ? String(xf.num) : "(" + formatFrac(xf) + ")";
        parts.push(coefStr + "·" + solStr);
      }
    }
    if (uf.num !== 0) {
      if (parts.length === 0) {
        parts.push(formatFrac(uf, false));
      } else {
        parts.push(uf.num > 0 ? "+ " + formatFrac(uf, false) : "- " + formatFrac(negFrac(uf), false));
      }
    }
    return parts.length === 0 ? "0" : parts.join(" ");
  }

  function recordVerificationSteps(solFrac) {
    const eq = currentEquation;
    const solText = formatFrac(solFrac);
    const origEq = formatExpression(eq.lx, eq.lu) + " = " + formatExpression(eq.rx, eq.ru);
    const subEq = formatSubstitutedSide(eq.lx, eq.lu, solFrac) + " = " + formatSubstitutedSide(eq.rx, eq.ru, solFrac);

    const leftProd = mulFrac(eq.lx, solFrac);
    const rightProd = mulFrac(eq.rx, solFrac);
    const leftVal = addFrac(leftProd, eq.lu);
    const rightVal = addFrac(rightProd, eq.ru);

    const lines = [
      { label: "Ecuación inicial:", expr: origEq },
      { label: "Sustituimos x = " + solText + ":", expr: subEq }
    ];

    const hasInterLeft = eq.lx.num !== 0 && eq.lu.num !== 0;
    const hasInterRight = eq.rx.num !== 0 && eq.ru.num !== 0;
    if (hasInterLeft || hasInterRight) {
      const midL = hasInterLeft
        ? formatFrac(leftProd, false) + (eq.lu.num > 0 ? " + " + formatFrac(eq.lu, false) : " - " + formatFrac(negFrac(eq.lu), false))
        : formatFrac(leftVal, false);
      const midR = hasInterRight
        ? formatFrac(rightProd, false) + (eq.ru.num > 0 ? " + " + formatFrac(eq.ru, false) : " - " + formatFrac(negFrac(eq.ru), false))
        : formatFrac(rightVal, false);
      lines.push({ label: "Operamos:", expr: midL + " = " + midR });
    }

    const finalEq = formatFrac(leftVal, false) + " = " + formatFrac(rightVal, false) + " ✔";
    recordStep("Comprobación (x = " + solText + ")", finalEq, lines, true);
  }

  function parseInequalityAnswer(rawStr) {
    let s = (rawStr || '').trim().replace(',', '.').replace(/\s+/g, '');
    s = s.replace('≤', '<=').replace('≥', '>=');
    // Admite tanto formato "x > 3" como "3 < x"
    const mLeft = s.match(/^x(<=|>=|<|>|=)(.+)$/i);
    if (mLeft) {
      const opRaw = mLeft[1];
      const valStr = mLeft[2];
      const valFrac = (valStr === '0' || valStr === '-0' || valStr === '+0') ? makeFrac(0, 1) : parseUserScalar(valStr);
      if (!valFrac) return { error: "⚠️ Número o fracción no válida en '" + valStr + "'" };
      return { op: opRaw === '=' ? null : opRaw, val: valFrac };
    }
    const mRight = s.match(/^(.+?)(<=|>=|<|>|=)x$/i);
    if (mRight) {
      const valStr = mRight[1];
      const opRaw = mRight[2];
      const valFrac = (valStr === '0' || valStr === '-0' || valStr === '+0') ? makeFrac(0, 1) : parseUserScalar(valStr);
      if (!valFrac) return { error: "⚠️ Número o fracción no válida en '" + valStr + "'" };
      return { op: opRaw === '=' ? null : flipIneqOp(opRaw), val: valFrac };
    }
    return { error: "⚠️ Escribe la desigualdad completa con x (ej: x > 3, x <= -2 o x >= 1/2)" };
  }

  function recordInequalityTestSteps(op, boundFrac) {
    const eq = currentEquation;
    const sym = formatIneqOp(op);
    const stepUp = (op === '>' || op === '>=') ? makeFrac(1, 1) : makeFrac(-1, 1);
    const insideX = addFrac(boundFrac, stepUp);
    const outsideX = subFrac(boundFrac, stepUp);

    const evalSide = (xc, uc, xVal) => addFrac(mulFrac(xc, xVal), uc);
    const inL = evalSide(eq.lx, eq.lu, insideX);
    const inR = evalSide(eq.rx, eq.ru, insideX);
    const inOk = evalIneqOp(op, inL, inR);

    const outL = evalSide(eq.lx, eq.lu, outsideX);
    const outR = evalSide(eq.rx, eq.ru, outsideX);
    const outOk = evalIneqOp(op, outL, outR);

    const lines = [
      {
        label: "Dentro (x = " + formatFrac(insideX) + "):",
        expr: formatFrac(inL) + " " + sym + " " + formatFrac(inR) + (inOk ? " ✔" : " ✘")
      },
      {
        label: "Fuera (x = " + formatFrac(outsideX) + "):",
        expr: formatFrac(outL) + " " + sym + " " + formatFrac(outR) + (outOk ? " ✘ (no cumple)" : " ✘")
      }
    ];
    recordStep("Comprobación con valores de prueba", "x " + sym + " " + formatFrac(boundFrac), lines, true);
  }

  function checkUserSubmittedX() {
    const raw = (document.getElementById('solve-x-input').value || '').trim().replace(',', '.');
    if (!raw) {
      showToast(currentIneqOp ? "⚠️ Escribe una desigualdad (ej: x > 3 o x <= -2)" : "⚠️ Escribe un número o fracción (ej: 4, -2 o 3/2)");
      return;
    }

    if (currentIneqOp) {
      const parsed = parseInequalityAnswer(raw);
      if (parsed.error) { showToast(parsed.error); return; }
      const expected = state.xValue;
      if (!parsed.op) {
        showToast("⚠️ Es una inecuación: usa <, >, ≤ o ≥ (ej: x " + formatIneqOp(currentIneqOp) + " " + formatFrac(expected) + ")");
        return;
      }
      if (parsed.op === currentIneqOp && eqFrac(parsed.val, expected)) {
        recordInequalityTestSteps(currentIneqOp, expected);
        triggerVictoryCelebration(expected, currentIneqOp);
        return;
      }
      sfx.boom();
      profile.streak = 0;
      saveProfileToStorage();
      updateProfileHUD();
      showToast("❌ Revisa el sentido (" + formatIneqOp(currentIneqOp) + ") o el valor (" + formatFrac(expected) + ")", false, 3000);
      return;
    }

    let userFrac = null;
    if (raw === '0' || raw === '-0' || raw === '+0') {
      userFrac = makeFrac(0, 1);
    } else {
      userFrac = parseUserScalar(raw);
    }
    if (!userFrac) {
      showToast("⚠️ Formato no válido. Usa un entero (3), negativo (-2) o fracción (3/2)");
      return;
    }

    const expected = state.xValue;
    if (eqFrac(userFrac, expected)) {
      recordVerificationSteps(expected);
      triggerVictoryCelebration(expected);
    } else {
      sfx.boom();
      profile.streak = 0;
      saveProfileToStorage();
      updateProfileHUD();
      const L = currentMode === 'symbolic' ? getSymbolicSideTotals('left') : getSideStats('left');
      const R = currentMode === 'symbolic' ? getSymbolicSideTotals('right') : getSideStats('right');
      const oneX = makeFrac(1, 1), zero = makeFrac(0, 1);
      const isIsolated = (eqFrac(L.xTotal, oneX) && eqFrac(L.uTotal, zero) && eqFrac(R.xTotal, zero)) ||
                         (eqFrac(R.xTotal, oneX) && eqFrac(R.uTotal, zero) && eqFrac(L.xTotal, zero));
      let nextStepHint = "";
      if (!isIsolated) {
        if (L.xTotal.num !== 0 && R.xTotal.num !== 0) {
          nextStepHint = " (Sugerencia: agrupa primero todas las x en un mismo lado)";
        } else if ((L.xTotal.num !== 0 && L.uTotal.num !== 0) || (R.xTotal.num !== 0 && R.uTotal.num !== 0)) {
          nextStepHint = " (Sugerencia: pasa primero las unidades al otro lado para dejar la x sola)";
        } else if (!eqFrac(L.xTotal, oneX) && !eqFrac(R.xTotal, oneX)) {
          const coef = L.xTotal.num !== 0 ? L.xTotal : R.xTotal;
          nextStepHint = coef.den > 1
            ? " (Sugerencia: multiplica ambos lados para quitar el denominador)"
            : " (Sugerencia: divide ambos lados entre " + formatFrac(coef) + ")";
        }
      }
      showToast("❌ x = " + formatFrac(userFrac) + " no equilibra la ecuación" + nextStepHint, false, 3400);
      const inp = document.getElementById('solve-x-input');
      inp.style.borderColor = '#fb7185';
      setTimeout(() => { inp.style.borderColor = '#34d399'; }, 900);
    }
  }

  function revealFullSolutionStepByStep() {
    if (!currentEquation || alreadyScored) return;
    alreadyScored = true;
    clearInterval(timerIntervalId);
    const elapsedSec = getElapsedSeconds();

    profile.streak = 0;
    saveProfileToStorage();
    updateProfileHUD();
    document.getElementById('solve-prompt-bar').style.display = 'none';

    const eq = currentEquation;
    const sol = makeFrac(eq.x_val.num, eq.x_val.den);
    let lx = makeFrac(eq.lx.num, eq.lx.den);
    let lu = makeFrac(eq.lu.num, eq.lu.den);
    let rx = makeFrac(eq.rx.num, eq.rx.den);
    let ru = makeFrac(eq.ru.num, eq.ru.den);
    let opNow = eq.op || null;

    const rel = () => (opNow ? formatIneqOp(opNow) : "=");

    stepHistory = [];
    recordStep(opNow ? "Inecuación original" : "Ecuación original", formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru));

    const dens = [lx.den, lu.den, rx.den, ru.den].filter(d => d > 1);
    if (dens.length > 0) {
      const mcm = dens.reduce((acc, d) => lcm(acc, d), 1);
      const mcmFrac = makeFrac(mcm, 1);
      lx = mulFrac(lx, mcmFrac);
      lu = mulFrac(lu, mcmFrac);
      rx = mulFrac(rx, mcmFrac);
      ru = mulFrac(ru, mcmFrac);
      recordStep(
        "Paso: Multiplicar ambos lados × " + mcm + " (quitar denominadores)",
        formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru)
      );
    }

    const keepLeft = fracToFloat(lx) >= fracToFloat(rx);

    if (keepLeft) {
      if (rx.num !== 0) {
        const movedTerm = formatXTerm(negFrac(rx), true);
        lx = subFrac(lx, rx);
        rx = makeFrac(0, 1);
        recordStep(
          "Paso: Pasar " + formatXTerm(makeFrac(eq.rx.num, eq.rx.den), true) + " al otro lado (" + movedTerm + ")",
          formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru)
        );
      }
      if (lu.num !== 0) {
        const movedUnit = formatFrac(negFrac(lu), true);
        ru = subFrac(ru, lu);
        lu = makeFrac(0, 1);
        recordStep(
          "Paso: Pasar las unidades al otro platillo (" + movedUnit + ")",
          formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru)
        );
      }
      if (lx.num < 0) {
        lx = negFrac(lx);
        ru = negFrac(ru);
        if (opNow) opNow = flipIneqOp(opNow);
        recordStep(
          "Paso: Cambiar signos en ambos lados (× -1)" + (opNow ? " · invierte a " + rel() : ""),
          formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru)
        );
      }
      if (!eqFrac(lx, makeFrac(1, 1))) {
        const coefStr = formatFrac(lx);
        ru = divFrac(ru, lx);
        lx = makeFrac(1, 1);
        recordStep(
          "Paso: Dividir ambos lados entre " + coefStr,
          "x " + rel() + " " + formatFrac(ru)
        );
      }
    } else {
      if (lx.num !== 0) {
        const movedTerm = formatXTerm(negFrac(lx), true);
        rx = subFrac(rx, lx);
        lx = makeFrac(0, 1);
        recordStep(
          "Paso: Pasar las x a la derecha (" + movedTerm + ")",
          formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru)
        );
      }
      if (ru.num !== 0) {
        const movedUnit = formatFrac(negFrac(ru), true);
        lu = subFrac(lu, ru);
        ru = makeFrac(0, 1);
        recordStep(
          "Paso: Pasar las unidades a la izquierda (" + movedUnit + ")",
          formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru)
        );
      }
      if (rx.num < 0) {
        rx = negFrac(rx);
        lu = negFrac(lu);
        if (opNow) opNow = flipIneqOp(opNow);
        recordStep(
          "Paso: Cambiar signos en ambos lados (× -1)" + (opNow ? " · invierte a " + rel() : ""),
          formatExpression(lx, lu) + " " + rel() + " " + formatExpression(rx, ru)
        );
      }
      if (!eqFrac(rx, makeFrac(1, 1))) {
        const coefStr = formatFrac(rx);
        lu = divFrac(lu, rx);
        rx = makeFrac(1, 1);
        recordStep(
          "Paso: Dividir ambos lados entre " + coefStr,
          formatFrac(lu) + " " + rel() + " x"
        );
      }
      if (opNow) opNow = flipIneqOp(opNow);
    }

    currentIneqOp = opNow;
    state.left = [];
    state.right = [];
    if (keepLeft) {
      pushFracBoxes(state.left, makeFrac(1, 1), 'x');
      pushFracBoxes(state.right, sol, 'u');
    } else {
      pushFracBoxes(state.left, sol, 'u');
      pushFracBoxes(state.right, makeFrac(1, 1), 'x');
    }
    renderAll();

    if (opNow) {
      recordInequalityTestSteps(opNow, sol);
    } else {
      recordVerificationSteps(sol);
    }
    if (window.innerWidth <= 900) {
      document.getElementById('notebook-panel').classList.add('open');
    }

    sfx.flip();
    showToast("🏳️ Solución revelada paso a paso en el cuaderno", true, 3200);

    document.getElementById('victory-stars').textContent = '🏳️';
    document.getElementById('victory-kicker').textContent = "Solución Paso a Paso (Revisa el Cuaderno)";
    document.getElementById('victory-sol').textContent = opNow
      ? "x " + formatIneqOp(opNow) + " " + formatFrac(sol)
      : "x = " + formatFrac(sol);

    const nlEl = document.getElementById('ineq-number-line');
    if (nlEl) {
      if (opNow) {
        nlEl.style.display = 'block';
        nlEl.innerHTML = buildNumberLineSVG(opNow, sol);
      } else {
        nlEl.style.display = 'none';
        nlEl.innerHTML = '';
      }
    }

    const decEl = document.getElementById('victory-dec');
    if (sol.den > 1) {
      decEl.style.display = 'block';
      decEl.textContent = "Decimal equivalente: " + fracToFloat(sol).toFixed(3).replace(/\.?0+$/, '');
    } else {
      decEl.style.display = 'none';
    }

    document.getElementById('vic-stat1-lbl').textContent = isUntimedLearningMode() ? "Ritmo:" : "Tiempo:";
    document.getElementById('vic-time').textContent = isUntimedLearningMode() ? "Sin reloj" : (elapsedSec + "s");
    document.getElementById('vic-stat2-lbl').textContent = "Movimientos:";
    document.getElementById('vic-moves').textContent = String(movesMade);
    document.getElementById('vic-stat3-lbl').textContent = "Puntuación:";
    document.getElementById('vic-xp').textContent = "0 pts";
    setTimeout(() => { document.getElementById('victory-overlay').style.display = 'flex'; }, 550);
  }

  function showSmartHint() {
    if (currentMode === 'symbolic') { showSymbolicHint(); return; }
    document.querySelectorAll('.box').forEach(b => b.classList.remove('hint-glow'));
    for (const l of state.left) {
      const r = state.right.find(it => sameItemSignature(l, it));
      if (r) {
        document.querySelector('.box[data-id="' + l.id + '"]')?.classList.add('hint-glow');
        document.querySelector('.box[data-id="' + r.id + '"]')?.classList.add('hint-glow');
        showToast('💡 Hay piezas iguales a ambos lados: pulsa ⚡ Simplificar'); return;
      }
    }
    const L = getSideStats('left'), R = getSideStats('right');
    const relSym = currentIneqOp ? formatIneqOp(currentIneqOp) : "=";
    if ((eqFrac(L.xTotal, makeFrac(1, 1)) && L.uTotal.num === 0 && R.xTotal.num === 0) ||
        (eqFrac(R.xTotal, makeFrac(1, 1)) && R.uTotal.num === 0 && L.xTotal.num === 0)) {
      syncSolvePromptBar(true, true);
      showToast(currentIneqOp
        ? "💡 ¡Ya has aislado la X! Escribe la inecuación abajo (ej: x " + relSym + " " + formatFrac(state.xValue) + ")"
        : "💡 ¡Ya has aislado la X! Escribe su valor abajo y pulsa Comprobar ✓");
      return;
    }
    if (L.xTotal.num !== 0 && L.uTotal.num === 0 && R.xTotal.num === 0 && !eqFrac(L.xTotal, makeFrac(1, 1))) {
      const hintMsg = L.xTotal.den > 1
        ? "💡 Tienes " + formatExpression(L.xTotal, makeFrac(0)) + " " + relSym + " " + formatFrac(R.uTotal) + ". Pulsa ✖️ Multiplicar y elige por qué número multiplicar!"
        : "💡 Tienes " + formatExpression(L.xTotal, makeFrac(0)) + " " + relSym + " " + formatFrac(R.uTotal) + ". Pulsa ➗ Dividir y elige el divisor!";
      showToast(hintMsg);
      return;
    }
    if (R.xTotal.num !== 0 && R.uTotal.num === 0 && L.xTotal.num === 0 && !eqFrac(R.xTotal, makeFrac(1, 1))) {
      const hintMsg = R.xTotal.den > 1
        ? "💡 Tienes " + formatFrac(L.uTotal) + " " + relSym + " " + formatExpression(R.xTotal, makeFrac(0)) + ". Pulsa ✖️ Multiplicar y elige por qué número multiplicar!"
        : "💡 Tienes " + formatFrac(L.uTotal) + " " + relSym + " " + formatExpression(R.xTotal, makeFrac(0)) + ". Pulsa ➗ Dividir y elige el divisor!";
      showToast(hintMsg);
      return;
    }
    const b = (L.xTotal.num !== 0 && L.uTotal.num !== 0)
      ? state.left.find(i => i.kind === 'u')
      : ((R.xTotal.num !== 0 && R.uTotal.num !== 0) ? state.right.find(i => i.kind === 'u') : null);
    if (b) {
      document.querySelector('.box[data-id="' + b.id + '"]')?.classList.add('hint-glow');
      showToast('💡 Arrastra las pesas o globos de unidades al otro platillo para aislar la X');
    }
  }

  document.getElementById('btn-mirror').addEventListener('click', cancelMirrorPairs);
  document.getElementById('btn-flip-all').addEventListener('click', flipAllSigns);
  document.getElementById('btn-divide').addEventListener('click', divideBothSides);
  document.getElementById('btn-mult').addEventListener('click', clearDenominators);
  document.getElementById('btn-hint').addEventListener('click', showSmartHint);
  document.getElementById('btn-solution').addEventListener('click', revealFullSolutionStepByStep);

  function getSideStats(side) {
    let xTotal = makeFrac(0, 1);
    let uTotal = makeFrac(0, 1);
    state[side].forEach(i => {
      const f = makeFrac(i.num, i.den);
      if (i.kind === 'x') xTotal = addFrac(xTotal, f);
      else uTotal = addFrac(uTotal, f);
    });
    const totalMass = addFrac(mulFrac(xTotal, state.xValue), uTotal);
    return { xTotal, uTotal, totalMass };
  }

  function formatXTerm(xf, includeSignForLead = true) {
    const f = makeFrac(xf.num, xf.den);
    if (f.num === 0) return '';
    const isNeg = f.num < 0;
    const absN = Math.abs(f.num);
    let core;
    if (f.den === 1) {
      core = absN === 1 ? 'x' : absN + 'x';
    } else if (absN === 1) {
      core = 'x/' + f.den;
    } else {
      core = '(' + absN + '/' + f.den + ')x';
    }
    if (!includeSignForLead) return core;
    return isNeg ? '-' + core : core;
  }

  function formatExpression(xFrac, uFrac) {
    const xf = makeFrac(xFrac.num, xFrac.den);
    const uf = makeFrac(uFrac.num, uFrac.den);
    const parts = [];

    if (xf.num !== 0) {
      parts.push(formatXTerm(xf, true));
    }
    if (uf.num !== 0) {
      if (parts.length === 0) {
        parts.push(formatFrac(uf, false));
      } else {
        parts.push(uf.num > 0 ? "+ " + formatFrac(uf, false) : "- " + formatFrac(negFrac(uf), false));
      }
    }
    return parts.length === 0 ? '0' : parts.join(' ');
  }

  function applyProportionalDimensions(el, item) {
    if (item.den === 1 && Math.abs(item.num) > 1) {
      const stageW = document.getElementById('stage')?.clientWidth || window.innerWidth;
      const isMob = stageW <= 900;
      const panW = stageW < 620 ? Math.min(188, stageW * 0.44) : 320;
      const maxInnerW = Math.max(120, panW - 24);
      const absN = Math.abs(item.num);

      if (item.kind === 'x' && item.num > 0) {
        const baseW = isMob ? 56 : 76;
        const baseH = isMob ? 38 : 48;
        const totalArea = baseW * baseH * absN;
        const w = Math.min(maxInnerW, Math.round(baseW * Math.min(absN, Math.sqrt(absN * 1.6))));
        const h = Math.max(baseH, Math.round(totalArea / w));
        el.style.width = w + "px";
        el.style.height = h + "px";
        el.style.fontSize = (isMob ? 1.15 : 1.48) * Math.min(1.55, 1 + (absN - 1) * 0.14) + "rem";
      } else if (item.kind === 'u' && item.num > 0) {
        const base = isMob ? 34 : 44;
        const totalArea = base * base * absN;
        const w = Math.min(maxInnerW, Math.round(base * Math.sqrt(absN)));
        const h = Math.max(base, Math.round(totalArea / w));
        el.style.width = w + "px";
        el.style.height = h + "px";
        el.style.fontSize = (isMob ? 0.86 : 1.05) * Math.min(1.6, 1 + (absN - 1) * 0.16) + "rem";
      } else if (item.kind === 'u' && item.num < 0) {
        const baseW = isMob ? 34 : 44;
        const baseH = isMob ? 37 : 48;
        const scale = Math.min(maxInnerW / baseW, Math.sqrt(absN));
        el.style.width = Math.round(baseW * scale) + "px";
        el.style.height = Math.round(baseH * scale) + "px";
        el.style.fontSize = (isMob ? 0.86 : 1.05) * Math.min(1.6, 1 + (absN - 1) * 0.16) + "rem";
      } else if (item.kind === 'x' && item.num < 0) {
        const baseW = isMob ? 48 : 66;
        const baseH = isMob ? 50 : 68;
        const scale = Math.min(maxInnerW / baseW, Math.sqrt(absN));
        el.style.width = Math.round(baseW * scale) + "px";
        el.style.height = Math.round(baseH * scale) + "px";
        el.style.fontSize = (isMob ? 1.1 : 1.42) * Math.min(1.55, 1 + (absN - 1) * 0.14) + "rem";
      }
      return;
    }
    if (item.den <= 1) return;
    const isMob = window.innerWidth <= 900;
    const ratio = Math.min(1, Math.abs(item.num) / item.den);
    if (item.kind === 'x' && item.num > 0) {
      const baseW = isMob ? 56 : 76;
      el.style.width = Math.max(30, Math.round(baseW * Math.max(0.38, ratio))) + "px";
      if (item.den >= 3) el.style.fontSize = isMob ? "0.62rem" : "0.74rem";
    } else if (item.kind === 'u' && item.num > 0) {
      const baseH = isMob ? 34 : 44;
      el.style.height = Math.max(18, Math.round(baseH * Math.max(0.4, ratio))) + "px";
      if (Math.abs(item.num) > 1) el.style.width = (isMob ? 40 : 50) + "px";
      if (item.den >= 3) el.style.fontSize = isMob ? "0.56rem" : "0.68rem";
    } else if (item.num < 0) {
      const scale = Math.max(0.55, Math.sqrt(ratio));
      if (item.kind === 'x') {
        const bw = isMob ? 48 : 66, bh = isMob ? 50 : 68;
        el.style.width = Math.max(32, Math.round(bw * scale)) + "px";
        el.style.height = Math.max(34, Math.round(bh * scale)) + "px";
        if (item.den >= 3) el.style.fontSize = isMob ? "0.58rem" : "0.7rem";
      } else {
        const bw = isMob ? 34 : 44, bh = isMob ? 37 : 48;
        el.style.width = Math.max(25, Math.round(bw * scale)) + "px";
        el.style.height = Math.max(27, Math.round(bh * scale)) + "px";
        if (item.den >= 3) el.style.fontSize = isMob ? "0.52rem" : "0.62rem";
      }
    }
  }

  function createBoxElement(item, side) {
    const el = document.createElement('div');
    el.className = "box " + getItemClass(item);
    el.textContent = getItemText(item);
    el.dataset.id = item.id;
    applyProportionalDimensions(el, item);
    el.title = isBalloon(item)
      ? "Globo (" + getItemText(item) + "): tira del platillo hacia arriba"
      : "Pesa (" + getItemText(item) + "): empuja el platillo hacia abajo";
    el.addEventListener('pointerdown', e => startPointerDrag(e, item, side));
    return el;
  }

  function renderSideItems(side) {
    const balloonsContainer = document.getElementById('pan-' + side + '-balloons');
    const weightsContainer = document.getElementById('pan-' + side + '-weights');
    balloonsContainer.innerHTML = '';
    weightsContainer.innerHTML = '';

    const balloons = state[side].filter(i => isBalloon(i));
    const weights = state[side].filter(i => !isBalloon(i));

    balloonsContainer.style.display = balloons.length > 0 ? 'flex' : 'none';
    balloons.forEach(item => balloonsContainer.appendChild(createBoxElement(item, side)));

    weights.sort((a, b) => (a.kind === b.kind ? 0 : (a.kind === 'x' ? -1 : 1)));
    weights.forEach(item => weightsContainer.appendChild(createBoxElement(item, side)));
  }

  function renderAll() {
    renderSideItems('left');
    renderSideItems('right');
    updateProfileHUD();

    const L = getSideStats('left'), R = getSideStats('right');
    const diff = fracToFloat(subFrac(R.totalMass, L.totalMass));
    const isBalanced = Math.abs(diff) < 0.0001;
    const eqSign = document.getElementById('eq-sign');
    const pivotCore = document.getElementById('pivot-core');
    const beamNeedle = document.getElementById('beam-needle');

    if (!explicitEqTimer) {
      document.getElementById('eq-left').textContent = formatExpression(L.xTotal, L.uTotal);
      document.getElementById('eq-right').textContent = formatExpression(R.xTotal, R.uTotal);
    }

    if (currentIneqOp) {
      const sym = formatIneqOp(currentIneqOp);
      eqSign.textContent = sym;
      eqSign.className = 'eq-operator op-ineq';
      const isWeakIneq = currentIneqOp === '<=' || currentIneqOp === '>=';
      // En inecuaciones mostramos inclinación real entre platillos (el más pesado baja, el más ligero sube)
      targetAngle = isBalanced
        ? getInequalityVisualTilt(currentIneqOp, false)
        : Math.max(-20, Math.min(20, diff * 2.5));

      if (isWeakIneq && isBalanced) {
        pivotCore.setAttribute('fill', '#fbbf24');
        beamNeedle.setAttribute('fill', '#fbbf24');
        portalPill.classList.add('threshold-hit');
        portalPill.textContent = "📳 Límite exacto (=) alcanzado · En " + sym + " este borde SÍ cuenta";
        if (lastIneqThresholdState !== 'hit') {
          lastIneqThresholdState = 'hit';
          triggerBoundaryVibration(true);
        }
      } else {
        lastIneqThresholdState = 'away';
        portalPill.classList.remove('threshold-hit');
        portalPill.textContent = getDefaultPortalText();
        pivotCore.setAttribute('fill', '#fbbf24');
        beamNeedle.setAttribute('fill', '#fbbf24');
      }
    } else {
      lastIneqThresholdState = null;
      portalPill.classList.remove('threshold-hit');
      portalPill.textContent = getDefaultPortalText();
      targetAngle = isBalanced ? 0 : Math.max(-20, Math.min(20, diff * 2.5));

      if (isBalanced) {
        eqSign.textContent = '=';
        eqSign.className = 'eq-operator op-eq';
        pivotCore.setAttribute('fill', '#38bdf8');
        beamNeedle.setAttribute('fill', '#38bdf8');
      } else {
        eqSign.textContent = diff > 0 ? '<' : '>';
        eqSign.className = 'eq-operator op-neq';
        pivotCore.setAttribute('fill', '#fb7185');
        beamNeedle.setAttribute('fill', '#fb7185');
      }
    }

    document.getElementById('btn-mirror').disabled = !hasMirrorPairs();
    document.getElementById('btn-flip-all').disabled = (state.left.length === 0 && state.right.length === 0);

    const canScaleOp = Boolean(currentIneqOp) || isBalanced;
    document.getElementById('btn-divide').disabled = !canScaleOp;
    document.getElementById('btn-mult').disabled = !canScaleOp;

    const oneX = makeFrac(1, 1);
    const zero = makeFrac(0, 1);
    const hasLeftX = eqFrac(L.xTotal, oneX) && eqFrac(L.uTotal, zero) && eqFrac(R.xTotal, zero);
    const hasRightX = eqFrac(R.xTotal, oneX) && eqFrac(R.uTotal, zero) && eqFrac(L.xTotal, zero);
    const isIsolated = (hasLeftX || hasRightX) && !alreadyScored;
    if (!alreadyScored) {
      syncSolvePromptBar(isIsolated, isIsolated);
    }
  }

  document.getElementById('btn-submit-x').addEventListener('click', checkUserSubmittedX);
  document.getElementById('solve-x-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); checkUserSubmittedX(); }
  });
  document.getElementById('btn-solve-x').addEventListener('click', () => {
    const inp = document.getElementById('solve-x-input');
    inp.focus();
    inp.select();
    showToast(currentIneqOp
      ? "🎯 Escribe la solución con x abajo (ej: x > 3, x <= -2) y pulsa Comprobar ✓"
      : "🎯 Escribe el valor de x abajo y pulsa Comprobar ✓");
  });

  document.getElementById('btn-confirm-op').addEventListener('click', confirmOperationDialog);
  document.getElementById('btn-close-op-dialog').addEventListener('click', () => {
    document.getElementById('op-dialog-overlay').style.display = 'none';
  });
  document.getElementById('op-dialog-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); confirmOperationDialog(); }
    if (e.key === 'Escape') { e.preventDefault(); document.getElementById('op-dialog-overlay').style.display = 'none'; }
  });

  function updatePhysicsFrame() {
    const force = (targetAngle - currentAngle) * 0.085;
    angularVelocity = (angularVelocity + force) * 0.80;
    currentAngle += angularVelocity;
    const stage = document.getElementById('stage');
    const w = stage.clientWidth, h = stage.clientHeight;
    if (fxCanvas.width !== w || fxCanvas.height !== h) { fxCanvas.width = w; fxCanvas.height = h; }
    updateParticles();
    if (w === 0 || h === 0) { requestAnimationFrame(updatePhysicsFrame); return; }

    const cx = w / 2, baseY = h - 92, pivotY = Math.max(150, h * 0.45);
    const beamHalf = Math.min(265, Math.max(105, w * 0.25));
    const panW = w < 620 ? Math.min(188, w * 0.44) : 320;
    const rad = (currentAngle * Math.PI) / 180;
    const lx = cx - beamHalf * Math.cos(rad), ly = pivotY - beamHalf * Math.sin(rad);
    const rx = cx + beamHalf * Math.cos(rad), ry = pivotY + beamHalf * Math.sin(rad);

    document.getElementById('pillar-rod').setAttribute('x', cx - 9);
    document.getElementById('pillar-rod').setAttribute('y', pivotY);
    document.getElementById('pillar-rod').setAttribute('height', Math.max(20, baseY - pivotY - 22));
    document.getElementById('pillar-neck').setAttribute('d', `M ${cx - 24} ${baseY - 22} L ${cx + 24} ${baseY - 22} L ${cx + 34} ${baseY - 12} L ${cx - 34} ${baseY - 12} Z`);
    document.getElementById('pillar-base-top').setAttribute('d', `M ${cx - 90} ${baseY - 12} L ${cx + 90} ${baseY - 12} L ${cx + 105} ${baseY} L ${cx - 105} ${baseY} Z`);
    document.getElementById('pillar-base-bottom').setAttribute('x', cx - 110);
    document.getElementById('pillar-base-bottom').setAttribute('y', baseY);
    document.getElementById('pillar-base-bottom').setAttribute('width', 220);

    document.getElementById('beam-group').setAttribute('transform', `translate(${cx}, ${pivotY}) rotate(${currentAngle})`);
    document.getElementById('beam-bar').setAttribute('x', -beamHalf - 12);
    document.getElementById('beam-bar').setAttribute('y', -7);
    document.getElementById('beam-bar').setAttribute('width', (beamHalf + 12) * 2);
    document.getElementById('beam-needle').setAttribute('points', `0,-26 -6,-8 6,-8`);
    document.getElementById('left-rivet').setAttribute('cx', -beamHalf);
    document.getElementById('right-rivet').setAttribute('cx', beamHalf);

    const stemH = 26;
    document.getElementById('left-stem-outer').setAttribute('x1', lx); document.getElementById('left-stem-outer').setAttribute('y1', ly);
    document.getElementById('left-stem-outer').setAttribute('x2', lx); document.getElementById('left-stem-outer').setAttribute('y2', ly - stemH);
    document.getElementById('left-stem-inner').setAttribute('x1', lx); document.getElementById('left-stem-inner').setAttribute('y1', ly);
    document.getElementById('left-stem-inner').setAttribute('x2', lx); document.getElementById('left-stem-inner').setAttribute('y2', ly - stemH);
    document.getElementById('right-stem-outer').setAttribute('x1', rx); document.getElementById('right-stem-outer').setAttribute('y1', ry);
    document.getElementById('right-stem-outer').setAttribute('x2', rx); document.getElementById('right-stem-outer').setAttribute('y2', ry - stemH);
    document.getElementById('right-stem-inner').setAttribute('x1', rx); document.getElementById('right-stem-inner').setAttribute('y1', ry);
    document.getElementById('right-stem-inner').setAttribute('x2', rx); document.getElementById('right-stem-inner').setAttribute('y2', ry - stemH);

    document.getElementById('pivot-ring').setAttribute('cx', cx); document.getElementById('pivot-ring').setAttribute('cy', pivotY);
    document.getElementById('pivot-core').setAttribute('cx', cx); document.getElementById('pivot-core').setAttribute('cy', pivotY);

    const panL = document.getElementById('pan-left'), panR = document.getElementById('pan-right');
    panL.style.width = panW + "px"; panR.style.width = panW + "px";
    panL.style.left = lx + "px"; panL.style.top = (ly - stemH - 6) + "px";
    panR.style.left = rx + "px"; panR.style.top = (ry - stemH - 6) + "px";
    requestAnimationFrame(updatePhysicsFrame);
  }

  /* =========================================================
     MOTOR DEL TALLER SIMBÓLICO (SIN BALANZA)
     ========================================================= */
  let symbolicDifficulty = 1;
  let symState = { xValue: makeFrac(1), left: [], right: [] };
  let symUndoStack = [];
  let symDrag = null;
  let symOpMode = 'div';
  const symGhost = document.getElementById('sym-ghost-pill');

  function formatSymbolicChipText(term, isFirstOnSide) {
    const f = makeFrac(term.num, term.den);
    if (term.kind === 'x') {
      const core = formatXTerm(f, true);
      if (!isFirstOnSide && f.num > 0) return '+ ' + core;
      if (!isFirstOnSide && f.num < 0) return '- ' + formatXTerm(negFrac(f), false);
      return core;
    } else {
      if (isFirstOnSide) return formatFrac(f, false);
      return f.num > 0 ? '+ ' + formatFrac(f, false) : '- ' + formatFrac(negFrac(f), false);
    }
  }

  function getSymbolicSideTotals(side) {
    let xTotal = makeFrac(0, 1);
    let uTotal = makeFrac(0, 1);
    symState[side].forEach(t => {
      const f = makeFrac(t.num, t.den);
      if (t.kind === 'x') xTotal = addFrac(xTotal, f);
      else uTotal = addFrac(uTotal, f);
    });
    return { xTotal, uTotal };
  }

  function getSymbolicEquationText() {
    const L = getSymbolicSideTotals('left');
    const R = getSymbolicSideTotals('right');
    return formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
  }

  function saveSymbolicUndo() {
    symUndoStack.push({
      left: JSON.parse(JSON.stringify(symState.left)),
      right: JSON.parse(JSON.stringify(symState.right)),
      stepHistory: JSON.parse(JSON.stringify(stepHistory)),
      movesMade
    });
    document.getElementById('btn-undo').disabled = false;
  }

  function undoSymbolicAction() {
    if (symUndoStack.length === 0) return;
    const prev = symUndoStack.pop();
    symState.left = prev.left;
    symState.right = prev.right;
    stepHistory = prev.stepHistory;
    movesMade = prev.movesMade;
    document.getElementById('btn-undo').disabled = symUndoStack.length === 0;
    renderHistory();
    renderSymbolicBoard();
    sfx.pop();
  }

  function buildSymbolicEquation(lvl) {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    let x_val, lx, lu, rx, ru;

    if (lvl === 1) {
      x_val = makeFrac(randInt(-6, 8) || 3, 1);
      lx = makeFrac(randInt(2, 5), 1);
      rx = makeFrac(0, 1);
      lu = makeFrac(randInt(-7, 7) || 2, 1);
      ru = addFrac(mulFrac(lx, x_val), lu);
    } else if (lvl === 2) {
      x_val = makeFrac(randInt(-6, 7) || 4, 1);
      lx = makeFrac(randInt(2, 6), 1);
      rx = makeFrac(randInt(-3, 4) || 1, 1);
      if (eqFrac(lx, rx)) lx = addFrac(lx, makeFrac(1, 1));
      lu = makeFrac(randInt(-8, 8) || -3, 1);
      ru = addFrac(mulFrac(subFrac(lx, rx), x_val), lu);
    } else if (lvl === 3) {
      const den = [2, 3, 4][randInt(0, 2)];
      x_val = makeFrac(randInt(-5, 7) || 3, den);
      const cDen = [2, 3][randInt(0, 1)];
      lx = makeFrac(randInt(1, 4), cDen);
      rx = makeFrac(Math.random() < 0.5 ? 0 : randInt(-2, 2), cDen);
      if (eqFrac(lx, rx)) lx = addFrac(lx, makeFrac(1, cDen));
      lu = makeFrac(randInt(-4, 4), 2);
      ru = addFrac(mulFrac(subFrac(lx, rx), x_val), lu);
    } else {
      const trap = TRAP_EQUATIONS[Math.floor(Math.random() * TRAP_EQUATIONS.length)];
      return {
        title: trap.title,
        skill: trap.skill,
        x_val: makeFrac(trap.x_val.num, trap.x_val.den),
        lx: makeFrac(trap.lx.num, trap.lx.den),
        lu: makeFrac(trap.lu.num, trap.lu.den),
        rx: makeFrac(trap.rx.num, trap.rx.den),
        ru: makeFrac(trap.ru.num, trap.ru.den)
      };
    }

    return {
      title: lvl === 3 ? "Taller Simbólico · Fracciones" : "Taller Simbólico · Nivel " + lvl,
      skill: lvl === 3 ? "Fracciones simbólicas" : ("Nivel simbólico " + lvl),
      x_val, lx, lu, rx, ru
    };
  }

  function applySymbolicEquation(eq) {
    currentEquation = eq;
    currentIneqOp = null;
    markEquationUsed(eq);
    alreadyScored = false;
    symState.xValue = makeFrac(eq.x_val.num, eq.x_val.den);
    symState.left = [];
    symState.right = [];
    symUndoStack = [];
    stepHistory = [];
    movesMade = 0;
    nextId = 1;

    if (eq.lx.num !== 0) symState.left.push({ id: nextId++, kind: 'x', num: eq.lx.num, den: eq.lx.den });
    if (eq.lu.num !== 0) symState.left.push({ id: nextId++, kind: 'u', num: eq.lu.num, den: eq.lu.den });
    if (eq.rx.num !== 0) symState.right.push({ id: nextId++, kind: 'x', num: eq.rx.num, den: eq.rx.den });
    if (eq.ru.num !== 0) symState.right.push({ id: nextId++, kind: 'u', num: eq.ru.num, den: eq.ru.den });

    document.getElementById('btn-undo').disabled = true;
    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('sym-inline-op-box').classList.remove('open');
    document.getElementById('solve-x-input').value = '';
    syncSolvePromptBar(false, false);

    startEquationTimer();
    updateProfileHUD();
    recordStep('Ecuación inicial', getSymbolicEquationText());
    renderSymbolicBoard();
  }

  function loadNextSymbolicEquation() {
    applySymbolicEquation(buildSymbolicEquation(symbolicDifficulty));
  }

  function transposeSymbolicTerm(termId, fromSide, animateVisual = false) {
    const idx = symState[fromSide].findIndex(t => t.id === termId);
    if (idx === -1) return;
    const term = symState[fromSide][idx];
    const toSide = fromSide === 'left' ? 'right' : 'left';
    const flipped = { id: term.id, kind: term.kind, num: -term.num, den: term.den };

    const doApply = () => {
      saveSymbolicUndo();
      movesMade++;
      symState[fromSide].splice(idx, 1);
      symState[toSide].push(flipped);

      const oldStr = term.kind === 'x' ? formatXTerm(term, true) : formatFrac(term, true);
      const newStr = flipped.kind === 'x' ? formatXTerm(flipped, true) : formatFrac(flipped, true);
      const msg = "Cruza '=': " + oldStr + " → " + newStr;

      sfx.flip();
      showToast("⚡ " + msg, false, 2000);
      renderSymbolicBoard();
      recordStep(msg, getSymbolicEquationText());
    };

    if (animateVisual) {
      const chipEl = document.querySelector('.sym-term-chip[data-id="' + termId + '"]');
      const targetZone = document.getElementById(toSide === 'left' ? 'sym-left-zone' : 'sym-right-zone');
      if (chipEl && targetZone) {
        const r1 = chipEl.getBoundingClientRect();
        const r2 = targetZone.getBoundingClientRect();
        const dx = (r2.left + r2.width / 2) - (r1.left + r1.width / 2);
        const dy = (r2.top + r2.height / 2) - (r1.top + r1.height / 2);
        chipEl.style.transition = 'transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.24s ease';
        chipEl.style.transform = 'translate(' + dx + 'px, ' + dy + 'px) scale(1.12)';
        chipEl.style.opacity = '0.35';
        setTimeout(doApply, 220);
        return;
      }
    }
    doApply();
  }

  function simplifySymbolicBothSides() {
    const before = getSymbolicEquationText();
    let changed = false;

    ['left', 'right'].forEach(side => {
      const xTerms = symState[side].filter(t => t.kind === 'x');
      const uTerms = symState[side].filter(t => t.kind === 'u');
      if (xTerms.length > 1 || uTerms.length > 1) changed = true;
    });

    if (!changed) {
      showToast("ℹ️ Cada lado ya tiene sus términos agrupados", false, 2000);
      return;
    }

    document.querySelectorAll('.sym-term-chip').forEach(c => c.classList.add('merging-glow'));
    sfx.boom();

    setTimeout(() => {
      saveSymbolicUndo();
      movesMade++;
      ['left', 'right'].forEach(side => {
        const totals = getSymbolicSideTotals(side);
        symState[side] = [];
        if (totals.xTotal.num !== 0) symState[side].push({ id: nextId++, kind: 'x', num: totals.xTotal.num, den: totals.xTotal.den });
        if (totals.uTotal.num !== 0) symState[side].push({ id: nextId++, kind: 'u', num: totals.uTotal.num, den: totals.uTotal.den });
      });

      const after = getSymbolicEquationText();
      showToast("➕ Agrupado: " + before + "  ⇒  " + after, true, 2400);
      renderSymbolicBoard();
      recordStep("Agrupar términos semejantes", after);
    }, 220);
  }

  function flipSymbolicAllSigns() {
    if (symState.left.length === 0 && symState.right.length === 0) return;
    saveSymbolicUndo();
    movesMade++;
    symState.left = symState.left.map(t => ({ ...t, num: -t.num }));
    symState.right = symState.right.map(t => ({ ...t, num: -t.num }));
    sfx.flip();
    const after = getSymbolicEquationText();
    showToast("🔄 Signos invertidos (× -1): " + after, true, 2400);
    renderSymbolicBoard();
    recordStep("Cambio de signo global (× -1)", after);
  }

  function getSymbolicInlineSuggestion(L, R, mode) {
    const activeX = L.xTotal.num !== 0 ? L.xTotal : R.xTotal;
    if (mode === 'div') {
      if (activeX.num !== 0 && activeX.den === 1 && Math.abs(activeX.num) > 1) {
        return "Prueba dividir entre " + activeX.num + " para aislar la x.";
      }
      if (activeX.num < 0 && activeX.den === 1) {
        return "Prueba dividir entre -1 para cambiar el signo.";
      }
      return "Prueba con un divisor sencillo como 2, 3, -1 o -2.";
    } else {
      const dens = [L.xTotal.den, L.uTotal.den, R.xTotal.den, R.uTotal.den].filter(d => d > 1);
      if (dens.length > 0) {
        const mcm = dens.reduce((acc, d) => lcm(acc, d), 1);
        return "Prueba multiplicar por " + mcm + " (MCM de los denominadores).";
      }
      return "Prueba multiplicar por 2, 3 o -1.";
    }
  }

  function updateSymbolicInlineLivePreview() {
    const input = document.getElementById('sym-inline-op-input');
    const prevEl = document.getElementById('sym-inline-preview');
    const fb = document.getElementById('sym-inline-feedback');
    if (!input || !prevEl) return;
    const scalar = parseUserScalar(input.value);
    if (!scalar || scalar.num === 0) {
      prevEl.style.display = 'none';
      return;
    }
    const L = getSymbolicSideTotals('left');
    const R = getSymbolicSideTotals('right');
    const nxL = symOpMode === 'div' ? divFrac(L.xTotal, scalar) : mulFrac(L.xTotal, scalar);
    const nuL = symOpMode === 'div' ? divFrac(L.uTotal, scalar) : mulFrac(L.uTotal, scalar);
    const nxR = symOpMode === 'div' ? divFrac(R.xTotal, scalar) : mulFrac(R.xTotal, scalar);
    const nuR = symOpMode === 'div' ? divFrac(R.uTotal, scalar) : mulFrac(R.uTotal, scalar);
    const sym = symOpMode === 'div' ? '÷' : '×';
    prevEl.textContent = "Vista previa (" + sym + " " + formatFrac(scalar) + "):  " + formatExpression(nxL, nuL) + " = " + formatExpression(nxR, nuR);
    prevEl.style.display = 'block';
    fb.textContent = '';
  }
  document.getElementById('sym-inline-op-input').addEventListener('input', updateSymbolicInlineLivePreview);

  function openSymbolicInlineOp(mode) {
    symOpMode = mode;
    const box = document.getElementById('sym-inline-op-box');
    const title = document.getElementById('sym-inline-op-title');
    const sym = document.getElementById('sym-inline-op-sym');
    const input = document.getElementById('sym-inline-op-input');
    const presets = document.getElementById('sym-inline-presets');
    const fb = document.getElementById('sym-inline-feedback');
    const prevEl = document.getElementById('sym-inline-preview');

    title.textContent = mode === 'div'
      ? "➗ Dividir ambos lados entre (ej. 2, -1, 3):"
      : "✖️ Multiplicar ambos lados por (ej. 2, 3, -1):";
    sym.textContent = mode === 'div' ? "÷" : "×";
    input.value = '';
    fb.textContent = '';
    if (prevEl) { prevEl.style.display = 'none'; prevEl.textContent = ''; }
    presets.innerHTML = '';

    const L = getSymbolicSideTotals('left'), R = getSymbolicSideTotals('right');
    const dens = [L.xTotal.den, L.uTotal.den, R.xTotal.den, R.uTotal.den].filter(d => d > 1);
    const smartMcm = dens.length > 0 ? dens.reduce((a, b) => lcm(a, b), 1) : null;
    const presetList = mode === 'mul' && smartMcm && ![2, 3, 4].includes(smartMcm)
      ? [-1, 2, 3, smartMcm]
      : [-1, 2, 3, 4];

    presetList.forEach(n => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'op-preset-btn';
      b.textContent = (mode === 'div' ? '÷ ' : '× ') + n;
      b.addEventListener('click', () => {
        input.value = String(n);
        fb.textContent = '';
        updateSymbolicInlineLivePreview();
        input.focus();
      });
      presets.appendChild(b);
    });

    box.classList.add('open');
    setTimeout(() => input.focus(), 50);
  }

  function applySymbolicInlineOp() {
    const input = document.getElementById('sym-inline-op-input');
    const fb = document.getElementById('sym-inline-feedback');
    const L = getSymbolicSideTotals('left');
    const R = getSymbolicSideTotals('right');
    const scalar = parseUserScalar(input.value);
    if (!scalar || scalar.num === 0) {
      fb.textContent = "⚠️ Escribe un número distinto de cero (ej. 2, -1, 3 o 1/2).";
      return;
    }
    if (Math.abs(fracToFloat(scalar)) > 24 || scalar.den > 12) {
      fb.textContent = "⚠️ Ese número crea coeficientes demasiado grandes o fracciones muy pequeñas. " + getSymbolicInlineSuggestion(L, R, symOpMode);
      return;
    }

    saveSymbolicUndo();
    movesMade++;
    ['left', 'right'].forEach(side => {
      symState[side] = symState[side].map(t => {
        const orig = makeFrac(t.num, t.den);
        const res = symOpMode === 'div' ? divFrac(orig, scalar) : mulFrac(orig, scalar);
        return { id: t.id, kind: t.kind, num: res.num, den: res.den };
      });
    });

    document.getElementById('sym-inline-op-box').classList.remove('open');
    sfx.flip();
    const opSym = symOpMode === 'div' ? '÷' : '×';
    const opWord = symOpMode === 'div' ? 'Dividimos' : 'Multiplicamos';
    const after = getSymbolicEquationText();
    showToast((symOpMode === 'div' ? "➗ " : "✖️ ") + opWord + " ambos lados (" + opSym + " " + formatFrac(scalar) + ")", true, 2400);
    renderSymbolicBoard();
    recordStep(opWord + " ambos lados (" + opSym + " " + formatFrac(scalar) + ")", after);
  }

  function renderSymbolicBoard() {
    updateProfileHUD();
    const leftZone = document.getElementById('sym-left-zone');
    const rightZone = document.getElementById('sym-right-zone');
    leftZone.innerHTML = '';
    rightZone.innerHTML = '';

    ['left', 'right'].forEach(side => {
      const zone = side === 'left' ? leftZone : rightZone;
      const terms = symState[side];
      if (terms.length === 0) {
        const zChip = document.createElement('div');
        zChip.className = 'sym-term-chip term-zero';
        zChip.textContent = '0';
        zone.appendChild(zChip);
        return;
      }

      terms.forEach((term, idx) => {
        const chip = document.createElement('div');
        chip.className = 'sym-term-chip ' + (term.kind === 'x' ? 'term-x' : 'term-u');
        chip.dataset.id = term.id;

        const txt = document.createElement('span');
        txt.textContent = formatSymbolicChipText(term, idx === 0);
        chip.appendChild(txt);

        const arrow = document.createElement('span');
        arrow.className = 'sym-move-arrow';
        arrow.textContent = side === 'left' ? '➔ =' : '= ⬅';
        chip.appendChild(arrow);

        chip.title = "Toca o arrastra al otro lado del '=' (cambiará de signo)";

        chip.addEventListener('pointerdown', e => {
          if (e.pointerType === 'mouse' && e.button !== 0) return;
          e.preventDefault();
          symDrag = {
            termId: term.id,
            fromSide: side,
            term: { ...term },
            startX: e.clientX,
            startY: e.clientY,
            moved: false,
            chipEl: chip
          };
        });

        zone.appendChild(chip);
      });
    });

    const L = getSymbolicSideTotals('left');
    const R = getSymbolicSideTotals('right');

    const fracBar = document.getElementById('sym-frac-breakdown');
    const fracDetail = document.getElementById('sym-frac-detail');
    const applyMcmBtn = document.getElementById('sym-btn-apply-mcm');
    const allDens = [...symState.left, ...symState.right].map(t => t.den).filter(d => d > 1);
    if (fracBar && fracDetail && applyMcmBtn) {
      if (allDens.length > 0) {
        const uniqueDens = [...new Set(allDens)];
        const mcmVal = uniqueDens.reduce((acc, d) => lcm(acc, d), 1);
        fracDetail.textContent = "🧩 Denominadores: {" + uniqueDens.join(", ") + "} → MCM = " + mcmVal;
        applyMcmBtn.textContent = "✖️ Multiplicar × " + mcmVal;
        applyMcmBtn.dataset.mcm = String(mcmVal);
        fracBar.classList.add('visible');
      } else {
        fracBar.classList.remove('visible');
      }
    }

    const oneX = makeFrac(1, 1);
    const zero = makeFrac(0, 1);
    const isIsolated = (eqFrac(L.xTotal, oneX) && eqFrac(L.uTotal, zero) && eqFrac(R.xTotal, zero)) ||
                       (eqFrac(R.xTotal, oneX) && eqFrac(R.uTotal, zero) && eqFrac(L.xTotal, zero));

    if (!alreadyScored) {
      syncSolvePromptBar(isIsolated, isIsolated);
    }
  }

  window.addEventListener('pointermove', e => {
    if (!symDrag) return;
    const dx = e.clientX - symDrag.startX;
    const dy = e.clientY - symDrag.startY;
    if (!symDrag.moved && Math.hypot(dx, dy) > 8) {
      symDrag.moved = true;
      symDrag.chipEl.style.opacity = '0.3';
      symGhost.style.display = 'block';
    }
    if (!symDrag.moved) return;

    symGhost.style.left = e.clientX + 'px';
    symGhost.style.top = e.clientY + 'px';

    const eqStage = document.getElementById('sym-equation-stage').getBoundingClientRect();
    const midX = eqStage.left + eqStage.width / 2;
    const crossed = (symDrag.fromSide === 'left' && e.clientX > midX) ||
                    (symDrag.fromSide === 'right' && e.clientX < midX);

    const origStr = symDrag.term.kind === 'x' ? formatXTerm(symDrag.term, true) : formatFrac(symDrag.term, true);
    const flipped = { ...symDrag.term, num: -symDrag.term.num };
    const flipStr = flipped.kind === 'x' ? formatXTerm(flipped, true) : formatFrac(flipped, true);

    if (crossed) {
      symGhost.classList.add('flipped');
      symGhost.textContent = origStr + "  ⚡  " + flipStr;
    } else {
      symGhost.classList.remove('flipped');
      symGhost.textContent = origStr;
    }

    const targetEl = document.getElementById(symDrag.fromSide === 'left' ? 'sym-right-zone' : 'sym-left-zone');
    targetEl.classList.toggle('drop-target', crossed);
  }, { passive: false });

  window.addEventListener('pointerup', e => {
    if (!symDrag) return;
    const { termId, fromSide, moved, chipEl } = symDrag;
    symDrag = null;
    symGhost.style.display = 'none';
    document.getElementById('sym-left-zone').classList.remove('drop-target');
    document.getElementById('sym-right-zone').classList.remove('drop-target');
    if (chipEl) chipEl.style.opacity = '1';

    if (!moved) {
      transposeSymbolicTerm(termId, fromSide, true);
      return;
    }

    const eqStage = document.getElementById('sym-equation-stage').getBoundingClientRect();
    const midX = eqStage.left + eqStage.width / 2;
    const crossed = (fromSide === 'left' && e.clientX > midX) ||
                    (fromSide === 'right' && e.clientX < midX);
    if (crossed) {
      transposeSymbolicTerm(termId, fromSide);
    }
  });

  function showSymbolicHint() {
    const L = getSymbolicSideTotals('left');
    const R = getSymbolicSideTotals('right');
    const oneX = makeFrac(1, 1);
    const zero = makeFrac(0, 1);

    if ((eqFrac(L.xTotal, oneX) && eqFrac(L.uTotal, zero) && eqFrac(R.xTotal, zero)) ||
        (eqFrac(R.xTotal, oneX) && eqFrac(R.uTotal, zero) && eqFrac(L.xTotal, zero))) {
      syncSolvePromptBar(true, true);
      showToast("💡 ¡Ya tienes la x despejada! Escribe su valor abajo y pulsa Comprobar ✓");
      return;
    }
    if (symState.left.length > 2 || symState.right.length > 2 ||
        symState.left.filter(t => t.kind === 'x').length > 1 ||
        symState.left.filter(t => t.kind === 'u').length > 1 ||
        symState.right.filter(t => t.kind === 'x').length > 1 ||
        symState.right.filter(t => t.kind === 'u').length > 1) {
      showToast("💡 Pulsa ➕ Agrupar términos semejantes para reducir cada lado");
      return;
    }
    if (L.xTotal.num !== 0 && R.xTotal.num !== 0) {
      showToast("💡 Toca o arrastra el término con 'x' de un lado para pasarlo al otro cambiando su signo");
      return;
    }
    if ((L.xTotal.num !== 0 && L.uTotal.num !== 0) || (R.xTotal.num !== 0 && R.uTotal.num !== 0)) {
      showToast("💡 Toca el número independiente (azul) que acompaña a la x para pasarlo al otro lado cambiando su signo");
      return;
    }
    const activeX = L.xTotal.num !== 0 ? L.xTotal : R.xTotal;
    if (activeX.den > 1) {
      showToast("💡 Pulsa ✖️ Multiplicar ambos lados por " + activeX.den + " para quitar el denominador");
    } else {
      showToast("💡 Pulsa ➗ Dividir ambos lados entre " + formatFrac(activeX) + " para dejar la x sola");
    }
  }

  document.querySelectorAll('.sym-lvl-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.sym-lvl-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      symbolicDifficulty = parseInt(btn.dataset.symlvl, 10) || 1;
      loadNextSymbolicEquation();
    });
  });

  document.getElementById('sym-btn-apply-mcm').addEventListener('click', e => {
    const mcmVal = parseInt(e.currentTarget.dataset.mcm || '1', 10);
    if (mcmVal <= 1) return;
    saveSymbolicUndo();
    movesMade++;
    const scalar = makeFrac(mcmVal, 1);
    ['left', 'right'].forEach(side => {
      symState[side] = symState[side].map(t => {
        const res = mulFrac(makeFrac(t.num, t.den), scalar);
        return { id: t.id, kind: t.kind, num: res.num, den: res.den };
      });
    });
    sfx.flip();
    const after = getSymbolicEquationText();
    showToast("✖️ Multiplicamos ambos lados × " + mcmVal + " (denominadores eliminados)", true, 2500);
    renderSymbolicBoard();
    recordStep("Multiplicar ambos lados por MCM (" + mcmVal + ")", after);
  });

  document.getElementById('sym-btn-simplify').addEventListener('click', simplifySymbolicBothSides);
  document.getElementById('sym-btn-sign').addEventListener('click', flipSymbolicAllSigns);
  document.getElementById('sym-btn-div').addEventListener('click', () => openSymbolicInlineOp('div'));
  document.getElementById('sym-btn-mul').addEventListener('click', () => openSymbolicInlineOp('mul'));
  document.getElementById('sym-inline-op-apply').addEventListener('click', applySymbolicInlineOp);
  document.getElementById('sym-inline-op-cancel').addEventListener('click', () => {
    document.getElementById('sym-inline-op-box').classList.remove('open');
  });
  document.getElementById('sym-inline-op-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); applySymbolicInlineOp(); }
    if (e.key === 'Escape') { e.preventDefault(); document.getElementById('sym-inline-op-box').classList.remove('open'); }
  });

  /* =========================================================
     ATAJOS DE TECLADO RÁPIDOS (Escritorio / Teclado Físico)
     ========================================================= */
  window.addEventListener('keydown', e => {
    const tag = (e.target && e.target.tagName) ? e.target.tagName.toUpperCase() : '';
    const isTyping = tag === 'INPUT' || tag === 'TEXTAREA';

    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') {
      e.preventDefault();
      undoLastAction();
      return;
    }

    if (isTyping) return;
    if (!document.getElementById('splash-screen').classList.contains('hidden')) return;
    if (document.getElementById('custom-modal').style.display === 'flex') return;
    if (document.getElementById('op-dialog-overlay').style.display === 'flex') return;

    const k = e.key.toLowerCase();
    if (k === 's') { e.preventDefault(); cancelMirrorPairs(); }
    else if (k === 'i') { e.preventDefault(); flipAllSigns(); }
    else if (k === 'd') { e.preventDefault(); divideBothSides(); }
    else if (k === 'm') { e.preventDefault(); clearDenominators(); }
    else if (k === 'h') { e.preventDefault(); showSmartHint(); }
    else if (k === 'r') { e.preventDefault(); resetCurrentEquation(); }
    else if (k === 'n') { e.preventDefault(); loadNextEquation(); }
    else if (currentMode === 'symbolic' && (k === 'x' || k === 'u')) {
      const targetKind = k;
      const rightTerm = symState.right.find(t => t.kind === targetKind);
      const leftTerm = symState.left.find(t => t.kind === targetKind);
      if (targetKind === 'x' && rightTerm) {
        e.preventDefault();
        transposeSymbolicTerm(rightTerm.id, 'right', true);
      } else if (targetKind === 'u' && leftTerm) {
        e.preventDefault();
        transposeSymbolicTerm(leftTerm.id, 'left', true);
      } else if (rightTerm) {
        e.preventDefault();
        transposeSymbolicTerm(rightTerm.id, 'right', true);
      } else if (leftTerm) {
        e.preventDefault();
        transposeSymbolicTerm(leftTerm.id, 'left', true);
      }
    }
  });

  updateProfileHUD();
  applyEquationToBoard(generateUniqueCampaignEquation());
  requestAnimationFrame(updatePhysicsFrame);
})();
</script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=False)
