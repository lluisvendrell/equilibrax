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
    transition: background 0.55s ease;
  }

  /* (2) Fondo especial y vibrante para Ronda Sorpresa */
  body.surprise-theme {
    background: radial-gradient(circle at 50% 22%, #581c1c 0%, #3b0d2a 46%, #140510 92%);
  }
  body.surprise-theme .bg-grid {
    background-image:
      linear-gradient(to right, rgba(251, 191, 36, 0.085) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(244, 63, 94, 0.085) 1px, transparent 1px);
  }
  body.surprise-theme .hud-top,
  body.surprise-theme .dock-bar {
    background: rgba(34, 9, 20, 0.94);
    border-color: rgba(251, 191, 36, 0.36);
  }
  body.surprise-theme .eq-board-center {
    border-color: rgba(251, 191, 36, 0.72);
    box-shadow: 0 10px 32px rgba(225, 29, 72, 0.35), 0 0 22px rgba(251, 191, 36, 0.25);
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
    transition: background-image 0.5s ease;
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
    width: 82px;
    height: 72px;
    border-radius: 18px;
    background: linear-gradient(145deg, #fde047 0%, #eab308 55%, #ca8a04 100%);
    border: 2.5px solid #fef08a;
    color: #1e1b04;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2.85rem;
    line-height: 1;
    box-shadow: 0 18px 40px rgba(234, 179, 8, 0.38), inset 0 2px 4px rgba(255,255,255,0.55);
    margin-bottom: 12px;
    flex-shrink: 0;
    user-select: none;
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

  .mode-cards-layout {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 14px;
    width: 100%;
    max-width: 940px;
  }
  .mode-row {
    display: grid;
    gap: 14px;
    width: 100%;
    justify-content: center;
  }
  .mode-row-top {
    grid-template-columns: repeat(3, minmax(210px, 260px));
  }
  .mode-row-bottom {
    grid-template-columns: repeat(3, minmax(210px, 260px));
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
  .mode-progress-badge {
    display: inline-block;
    margin-top: 8px;
    padding: 3px 10px;
    border-radius: 999px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 800;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.42);
    color: #7dd3fc;
  }
  .mode-progress-badge.completed {
    background: rgba(16, 185, 129, 0.18);
    border-color: rgba(52, 211, 153, 0.55);
    color: #6ee7b7;
  }
  .mode-progress-badge.traps-badge {
    background: rgba(244, 63, 94, 0.16);
    border-color: rgba(251, 113, 133, 0.45);
    color: #fda4af;
  }
  .mode-progress-badge.traps-badge.completed {
    background: rgba(16, 185, 129, 0.18);
    border-color: rgba(52, 211, 153, 0.55);
    color: #6ee7b7;
  }
  .mode-completed-actions {
    display: flex;
    flex-direction: column;
    gap: 9px;
    margin-top: 14px;
  }
  .btn-secondary-modal {
    width: 100%;
    justify-content: center;
    padding: 10px 16px;
    font-size: 0.9rem;
    border-radius: 13px;
    background: rgba(30, 41, 59, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.35);
    color: #e2e8f0;
  }
  .btn-secondary-modal:hover {
    border-color: var(--accent-cyan);
    color: #ffffff;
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
    transition: background 0.5s ease, border-color 0.5s ease;
  }

  .player-profile { display: flex; align-items: center; gap: 8px; }
  .level-badge {
    position: relative;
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
    cursor: help;
  }
  .level-tooltip-popup {
    position: absolute;
    top: calc(100% + 9px);
    left: 0;
    background: rgba(10, 15, 28, 0.98);
    border: 1.5px solid rgba(56, 189, 248, 0.55);
    color: #e0f2fe;
    padding: 8px 13px;
    border-radius: 11px;
    font-size: 0.76rem;
    font-weight: 700;
    white-space: nowrap;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.72);
    opacity: 0;
    visibility: hidden;
    transform: translateY(-4px);
    transition: opacity 0.16s ease, transform 0.16s ease, visibility 0.16s ease;
    z-index: 220;
    pointer-events: none;
  }
  .level-tooltip-popup::before {
    content: "";
    position: absolute;
    top: -6px;
    left: 18px;
    width: 10px;
    height: 10px;
    background: rgba(10, 15, 28, 0.98);
    border-left: 1.5px solid rgba(56, 189, 248, 0.55);
    border-top: 1.5px solid rgba(56, 189, 248, 0.55);
    transform: rotate(45deg);
  }
  .level-badge:hover .level-tooltip-popup,
  .level-badge:focus-within .level-tooltip-popup,
  .level-badge.show-popup .level-tooltip-popup {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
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
    width: 74px;
    min-width: 74px;
    max-width: 74px;
    flex-shrink: 0;
    box-sizing: border-box;
    justify-content: center;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.42);
    color: #7dd3fc;
    padding: 5px 6px;
    border-radius: 9px;
    font-size: 0.8rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
    font-variant-numeric: tabular-nums;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    transition: background-color 0.25s ease, border-color 0.25s ease, color 0.25s ease;
  }
  .timer-pill #timer-val {
    display: inline-block;
    width: 3ch;
    text-align: right;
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
  .timer-pill.surprise-mode {
    background: linear-gradient(135deg, rgba(217, 119, 6, 0.35), rgba(225, 29, 72, 0.38));
    border-color: #fbbf24;
    color: #fde047;
    box-shadow: 0 0 16px rgba(251, 191, 36, 0.48);
  }
  .surprise-banner-hud {
    background: linear-gradient(135deg, #d97706, #e11d48);
    border: 1px solid #fef08a;
    color: #ffffff;
    padding: 4px 10px;
    border-radius: 9px;
    font-size: 0.72rem;
    font-weight: 900;
    letter-spacing: 0.3px;
    display: none;
    align-items: center;
    gap: 4px;
    white-space: nowrap;
    box-shadow: 0 4px 14px rgba(225, 29, 72, 0.45);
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
    align-items: flex-start;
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

  /* (3) Globos siempre redondos/ovalados con !important en border-radius */
  .box-neg {
    width: 44px;
    height: 48px;
    border-radius: 50% 50% 46% 46% !important;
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
    border-radius: 50% 50% 46% 46% !important;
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
    border-radius: 50% 50% 46% 46% !important;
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
    border-radius: 50% 50% 46% 46% !important;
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
    width: 285px;
    flex-shrink: 0;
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
  .log-math { font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; font-weight: 800; color: #fff; line-height: 1.4; word-break: break-word; overflow-wrap: anywhere; }
  .log-subline { font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; font-weight: 700; color: #6ee7b7; margin-top: 6px; line-height: 1.35; word-break: break-word; overflow-wrap: anywhere; }
  .log-subline-title { font-family: 'Outfit', sans-serif; font-size: 0.72rem; font-weight: 700; color: #94a3b8; display: block; margin-bottom: 1px; }

  .dock-bar {
    position: relative; z-index: 30; min-height: 96px; padding: 8px 16px;
    padding-bottom: max(8px, env(safe-area-inset-bottom));
    background: var(--bg-panel); border-top: 1px solid var(--border-subtle);
    display: flex; justify-content: center; align-items: center; gap: 14px; flex-shrink: 0;
    transition: background 0.5s ease, border-color 0.5s ease;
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

  /* (6) Anuncio espectacular de Subida de Nivel */
  .levelup-overlay {
    position: fixed;
    inset: 0;
    background: rgba(4, 7, 16, 0.84);
    backdrop-filter: blur(8px);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 260;
    padding: 18px;
  }
  .levelup-overlay.show {
    display: flex;
    animation: fadeInBg 0.25s ease-out;
  }
  @keyframes fadeInBg {
    from { opacity: 0; }
    to { opacity: 1; }
  }
  @keyframes popLevelBanner {
    0% { transform: scale(0.76) translateY(22px); opacity: 0; }
    65% { transform: scale(1.04) translateY(-4px); opacity: 1; }
    100% { transform: scale(1) translateY(0); opacity: 1; }
  }
  .levelup-card {
    position: relative;
    background: radial-gradient(circle at 50% 0%, rgba(251, 191, 36, 0.24) 0%, rgba(30, 27, 75, 0.96) 52%, #090e1c 100%);
    border: 2px solid #fbbf24;
    border-radius: 26px;
    padding: 28px 26px 24px 26px;
    text-align: center;
    max-width: 420px;
    width: 100%;
    box-shadow: 0 26px 70px rgba(0, 0, 0, 0.82), 0 0 42px rgba(251, 191, 36, 0.35);
    animation: popLevelBanner 0.45s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }
  .levelup-ribbon {
    display: inline-block;
    background: linear-gradient(135deg, #f59e0b, #eab308);
    color: #1e1b04;
    font-size: 0.72rem;
    font-weight: 900;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 999px;
    box-shadow: 0 4px 14px rgba(245, 158, 11, 0.45);
    margin-bottom: 12px;
  }
  .levelup-number {
    font-size: 2.7rem;
    font-weight: 900;
    line-height: 1.05;
    margin: 2px 0 6px 0;
    background: linear-gradient(90deg, #ffffff 0%, #fde047 50%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  .levelup-rank-pill {
    display: inline-block;
    background: rgba(56, 189, 248, 0.16);
    border: 1px solid rgba(56, 189, 248, 0.48);
    color: #bae6fd;
    font-size: 0.96rem;
    font-weight: 800;
    padding: 5px 16px;
    border-radius: 12px;
    margin-bottom: 14px;
  }
  .levelup-skill-box {
    background: rgba(6, 9, 19, 0.85);
    border: 1px solid rgba(52, 211, 153, 0.45);
    border-radius: 14px;
    padding: 12px 14px;
    margin-bottom: 18px;
  }
  .levelup-skill-title {
    font-size: 0.7rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: #34d399;
    margin-bottom: 4px;
  }
  .levelup-skill-desc {
    font-size: 0.95rem;
    font-weight: 700;
    color: #f8fafc;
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


  /* Cuenta atrás visual últimos 10 segundos */
  @keyframes countdownPulse {
    0% { transform: translate(-50%, -50%) scale(0.72); opacity: 0.92; }
    65% { transform: translate(-50%, -50%) scale(1.06); opacity: 0.42; }
    100% { transform: translate(-50%, -50%) scale(1.18); opacity: 0; }
  }
  .final-countdown-overlay {
    position: absolute;
    top: 42%;
    left: 50%;
    transform: translate(-50%, -50%);
    pointer-events: none;
    z-index: 19;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }
  .final-countdown-overlay.active {
    display: flex;
  }
  .final-countdown-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: clamp(4.8rem, 15vw, 8.2rem);
    font-weight: 900;
    line-height: 1;
    color: rgba(251, 113, 133, 0.28);
    text-shadow: 0 0 28px rgba(244, 63, 94, 0.35);
    user-select: none;
  }
  .final-countdown-num.tick-anim {
    animation: countdownPulse 0.85s cubic-bezier(0.16, 1, 0.3, 1) forwards;
  }
  .final-countdown-sub {
    font-size: 0.72rem;
    font-weight: 900;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    color: rgba(253, 164, 175, 0.8);
    background: rgba(136, 19, 55, 0.35);
    border: 1px solid rgba(251, 113, 133, 0.38);
    padding: 2px 10px;
    border-radius: 999px;
    margin-top: -6px;
  }
  .timer-pill.critical-pulse {
    animation: timerPillShake 0.45s ease-in-out infinite alternate;
    box-shadow: 0 0 16px rgba(244, 63, 94, 0.65);
  }
  @keyframes timerPillShake {
    from { transform: scale(1); }
    to { transform: scale(1.07); }
  }

  #fx-canvas { position: absolute; inset: 0; pointer-events: none; z-index: 45; }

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
    #splash-screen { justify-content: flex-start; padding: 16px 14px 28px 14px; }
    .mode-cards-layout { max-width: 370px; gap: 10px; }
    .mode-row-top, .mode-row-bottom { grid-template-columns: 1fr; gap: 10px; }
    .mode-card { display: flex; align-items: center; text-align: left; gap: 14px; padding: 13px 16px; }
    .mode-card .icon { font-size: 1.8rem; margin-bottom: 0; flex-shrink: 0; }
    .app-logo-badge { width: 68px; height: 58px; border-radius: 15px; font-size: 2.2rem; margin: 4px auto 8px auto; flex-shrink: 0; }
    .app-title { font-size: 1.85rem; line-height: 1.15; text-align: center; max-width: 100%; }
    .app-subtitle { font-size: 0.84rem; margin: 6px auto 14px auto; padding: 0 6px; }

    .hud-top { flex-wrap: wrap; padding: 6px 10px; gap: 6px; }
    .player-profile { order: 1; width: 100%; justify-content: space-between; gap: 6px; }
    .xp-box { flex: 1; min-width: 66px; }
    .level-tooltip-popup { white-space: normal; max-width: 240px; font-size: 0.7rem; }

    .toolbar { order: 2; width: 100%; justify-content: space-between; overflow-x: auto; padding-top: 2px; }
    .toolbar button { padding: 6px 8px; font-size: 0.74rem; flex: 1; }
    .btn-text-hide { display: none; }
    #btn-notebook-toggle { display: flex; }

    .eq-board-center {
      top: 8px;
      padding: 5px 10px;
      min-width: 0;
      width: auto;
      max-width: calc(100vw - 16px);
    }
    .eq-term-left { font-size: 1.08rem; padding-right: 7px; }
    .eq-operator { font-size: 1.32rem; width: 22px; }
    .eq-term-right { font-size: 1.08rem; padding-left: 7px; }
    .portal-pill { top: 52px; font-size: 0.65rem; padding: 3px 10px; }
    .floating-toast { top: 82px; font-size: 0.78rem; }

    .notebook-panel {
      position: fixed;
      inset: 0;
      width: 100%;
      max-width: 100%;
      transform: translateX(100%);
      z-index: 240;
      background: rgba(6, 9, 19, 0.98);
      backdrop-filter: blur(10px);
    }
    .notebook-panel.open { transform: translateX(0); }
    .notebook-header {
      padding: 14px 16px;
      padding-top: max(14px, env(safe-area-inset-top));
      font-size: 0.86rem;
      background: rgba(13, 19, 34, 0.98);
    }
    .notebook-list {
      padding: 12px 14px 28px 14px;
    }

    /* Vista_movil_1.png: barra inferior "¿Cuánto vale x?" compacta para que no corte el placeholder ni se salga */
    .solve-prompt-bar {
      bottom: 8px;
      padding: 6px 8px;
      gap: 5px;
      width: calc(100% - 14px);
      max-width: calc(100% - 14px);
      justify-content: space-between;
      border-radius: 13px;
    }
    .solve-prompt-bar #solve-prompt-label {
      font-size: 0.72rem !important;
      line-height: 1.15;
      white-space: normal;
      max-width: 78px;
      text-align: left;
    }
    .solve-prompt-bar #solve-prompt-prefix {
      font-size: 0.92rem !important;
      white-space: nowrap;
    }
    .solve-prompt-bar .solve-prompt-input {
      width: 86px !important;
      min-width: 74px;
      flex: 1 1 auto;
      max-width: 112px;
      font-size: 0.88rem;
      padding: 5px 6px;
    }
    .solve-prompt-bar #btn-submit-x {
      padding: 6px 9px !important;
      font-size: 0.76rem !important;
      flex-shrink: 0;
    }

    /* taller_simbolos.png: evitar desbordes horizontales y apretar cajas en móvil */
    .symbolic-arena {
      padding: 10px 10px 76px 10px;
    }
    .sym-header-bar {
      gap: 6px;
      margin-bottom: 8px;
    }
    .sym-badge {
      font-size: 0.68rem;
      padding: 4px 9px;
      width: 100%;
      text-align: center;
    }
    .sym-level-pills {
      width: 100%;
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 4px;
    }
    .sym-lvl-btn {
      padding: 5px 3px;
      font-size: 0.65rem;
      text-align: center;
    }
    .sym-workspace-card {
      padding: 12px 10px;
      gap: 10px;
      border-radius: 16px;
    }
    .sym-instruction {
      font-size: 0.74rem;
      line-height: 1.32;
    }
    .sym-frac-breakdown {
      padding: 6px 10px;
      font-size: 0.72rem;
      gap: 6px;
    }
    .sym-equation-stage {
      grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr);
      gap: 6px;
      padding: 10px 6px;
      min-height: 84px;
      border-radius: 14px;
    }
    .sym-side-zone {
      min-width: 0;
      min-height: 54px;
      padding: 6px 5px;
      gap: 6px;
      border-radius: 11px;
    }
    .sym-equals-pillar {
      padding: 0 2px;
    }
    .sym-equals-sign {
      font-size: 1.65rem;
    }
    .sym-equals-hint {
      font-size: 0.52rem;
    }
    .sym-term-chip {
      font-size: 0.96rem;
      padding: 6px 8px;
      gap: 4px;
      border-radius: 9px;
      max-width: 100%;
      white-space: nowrap;
    }
    .sym-move-arrow {
      font-size: 0.62rem;
      padding: 1px 4px;
    }
    .sym-ops-toolbar {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
    }
    .sym-op-btn {
      padding: 8px 6px;
      font-size: 0.72rem;
      white-space: normal;
      line-height: 1.18;
      text-align: center;
    }

    .pan-zone { min-height: 136px; padding: 7px 4px 9px 4px; }
    .pan-plate { left: -6px; right: -6px; height: 10px; bottom: -10px; }
    .box { width: 34px; height: 34px; font-size: 0.86rem; border-radius: 8px; }
    .box-x { width: 56px; height: 38px; font-size: 1.15rem; }
    .box-frac-x { width: 28px; height: 38px; font-size: 0.68rem; }
    .box-pos { width: 34px; height: 34px; }
    .box-frac-pos { width: 34px; height: 17px; font-size: 0.6rem; border-radius: 5px; }
    .box-neg { width: 34px; height: 37px; border-radius: 50% 50% 46% 46% !important; margin-bottom: 8px; }
    .box-frac-neg { width: 24px; height: 26px; border-radius: 50% 50% 46% 46% !important; font-size: 0.54rem; margin-bottom: 8px; }
    .box-nx { width: 48px; height: 50px; border-radius: 50% 50% 46% 46% !important; font-size: 1.1rem; margin-bottom: 8px; }
    .box-frac-nx { width: 34px; height: 36px; border-radius: 50% 50% 46% 46% !important; font-size: 0.64rem; margin-bottom: 8px; }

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

  <div id="splash-screen">
    <div class="app-logo-badge" aria-label="EquilibraX">x</div>
    <h1 class="app-title">EquilibraX</h1>
    <p class="app-subtitle">Aprende ecuaciones de primer grado equilibrando una balanza. Las pesas bajan el platillo, los globos lo suben. ¿Cuánto vale x?</p>
    <div class="mode-cards-layout">
      <!-- Fila superior (3 tarjetas — Progresión principal) -->
      <div class="mode-row mode-row-top">
        <div class="mode-card" id="mode-academy" role="button" tabindex="0">
          <span class="new-pill" style="background:linear-gradient(135deg,#0284c7,#38bdf8);">EMPIEZA AQUÍ</span>
          <div class="icon">🎓</div>
          <div>
            <h3>Academia Guiada</h3>
            <p>10 niveles, de las pesas a los globos negativos</p>
            <div class="mode-progress-badge" id="splash-academy-progress">Nivel 1/10</div>
          </div>
        </div>
        <div class="mode-card" id="mode-campaign" role="button" tabindex="0">
          <div class="icon">🚀</div>
          <div>
            <h3>Campaña Infinita</h3>
            <p>Ecuaciones sin fin y un reto relámpago por nivel</p>
          </div>
        </div>
        <div class="mode-card mode-fractions" id="mode-fractions" role="button" tabindex="0">
          <span class="new-pill">NUEVO</span>
          <div class="icon">🧩</div>
          <div>
            <h3>Laboratorio Fracciones</h3>
            <p>Mitades, tercios y soluciones como 3/2</p>
          </div>
        </div>
      </div>

      <!-- Fila inferior (3 tarjetas — Escritura simbólica, trampas y creación libre) -->
      <div class="mode-row mode-row-bottom">
        <div class="mode-card mode-symbolic" id="mode-symbolic" role="button" tabindex="0">
          <span class="new-pill" style="background:linear-gradient(135deg,#059669,#10b981);">SIN BALANZA</span>
          <div class="icon">✍️</div>
          <div>
            <h3>Taller Simbólico</h3>
            <p>Despeja la x moviendo términos</p>
          </div>
        </div>
        <div class="mode-card mode-traps" id="mode-traps" role="button" tabindex="0">
          <span class="new-pill" style="background:linear-gradient(135deg,#e11d48,#f43f5e);">TRAMPAS</span>
          <div class="icon">🪤</div>
          <div>
            <h3>Errores Frecuentes</h3>
            <p>−2x = 8, x a la derecha, restas negativas</p>
            <div class="mode-progress-badge traps-badge" id="splash-traps-progress">Trampa 1/8</div>
          </div>
        </div>
        <div class="mode-card" id="mode-custom" role="button" tabindex="0">
          <div class="icon">🛠️</div>
          <div>
            <h3>Crear Ecuación</h3>
            <p>Escribe la tuya, con fracciones como (1/2)x + 1 = 5/2</p>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- (6) Modal Anuncio de Subida de Nivel -->
  <div class="levelup-overlay" id="levelup-overlay">
    <div class="levelup-card">
      <div class="levelup-ribbon">🏆 ¡ASCENSO DE NIVEL!</div>
      <div class="levelup-number" id="levelup-num">NIVEL 2</div>
      <div class="levelup-rank-pill" id="levelup-rank">🎈 Globos</div>
      <div class="levelup-skill-box">
        <div class="levelup-skill-title">✨ Nueva habilidad desbloqueada</div>
        <div class="levelup-skill-desc" id="levelup-skill">Globos negativos (-u)</div>
      </div>
      <button class="btn-continue" id="btn-close-levelup">¡A por el siguiente reto! 🚀</button>
    </div>
  </div>

  <!-- Modal Final de Modo Completado (Academia / Trampas) -->
  <div class="levelup-overlay" id="mode-completed-overlay">
    <div class="levelup-card">
      <div class="levelup-ribbon" id="mode-completed-ribbon">🎓 ACADEMIA COMPLETADA</div>
      <div class="levelup-number" id="mode-completed-title">¡Modo completado!</div>
      <div class="levelup-rank-pill" id="mode-completed-badge">10/10 niveles superados</div>
      <div class="levelup-skill-box">
        <div class="levelup-skill-title">🏅 Resumen del recorrido</div>
        <div class="levelup-skill-desc" id="mode-completed-desc">Has dominado todos los retos de este bloque.</div>
      </div>
      <div class="mode-completed-actions">
        <button class="btn-continue" id="btn-restart-completed-mode">🔄 Reiniciar modo desde el nivel 1</button>
        <button class="btn-secondary-modal" id="btn-back-lobby-completed">🏠 Volver al menú principal</button>
      </div>
    </div>
  </div>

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
          Soporta enteros, fracciones y paréntesis (ej. <code>2(x + 1) = 8</code>, <code>x/2 + 1 = 5/2</code> o <code>(1/2)x - 1 = 2</code>):
        </div>
        <input type="text" id="custom-eq-input" class="custom-input-text" value="2x + 1 = 4" placeholder="Ej: 2(x + 1) = 8 o x/2 + 1 = 5/2" autocomplete="off" spellcheck="false" />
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
      <div class="level-badge" id="level-badge" tabindex="0">
        <span style="font-size: 0.56rem; color: #c7d2fe;">NIVEL <span id="player-lvl" style="font-size: 0.96rem; color: #ffffff;">1</span></span>
        <span class="level-rank-tag" id="rank-name">🌱 Semilla</span>
        <div class="level-tooltip-popup" id="structure-chip-hud">Nivel 1/8 · Primer equilibrio (x + b = c)</div>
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
      <div class="timer-pill" id="timer-pill" title="Tiempo restante">⏱️<span id="timer-val">60s</span></div>
      <div class="surprise-banner-hud" id="surprise-banner-hud" title="¡Reto sorpresa de 10 segundos! Resuélvelo antes de que llegue a 0 para ganar 100 pts">⚡ SORPRESA · 100 PTS</div>
      <div class="learn-pill" id="learn-pill" title="Modo de aprendizaje guiado sin presión de reloj">🎓 Sin reloj</div>
      <div class="streak-pill" title="Racha">🔥<span id="streak-val">0</span></div>
      <button id="btn-reset-profile" class="btn-reset-profile" title="Reiniciar perfil y empezar desde nivel 1 (0 XP)">↺ 0</button>

      <span id="mode-badge-hud" class="mode-badge-hud">🧩 FRACCIONES</span>
    </div>

    <div class="toolbar">
      <button id="btn-undo" disabled title="Deshacer (Ctrl+Z)">↩️ <span class="btn-text-hide">Deshacer</span></button>
      <button id="btn-mirror" class="btn-mirror" title="Simplificar piezas iguales a ambos lados (S)">⚡ <span class="btn-text-hide">Simplificar</span></button>
      <button id="btn-flip-all" class="btn-flip-all" title="Cambiar el signo de toda la ecuación (I)">🔄 <span class="btn-text-hide">± Signos</span></button>
      <button id="btn-divide" class="btn-divide" title="Dividir ambos lados entre un número (D)">➗ <span class="btn-text-hide">Dividir</span></button>
      <button id="btn-mult" class="btn-mult" title="Multiplicar ambos lados por un número (M)">✖️ <span class="btn-text-hide">Multiplicar</span></button>
      <button id="btn-hint" class="btn-hint" title="Pista (H)">💡 <span class="btn-text-hide">Pista</span></button>
      <button id="btn-solution" class="btn-solution" title="Rendirse y ver solución paso a paso">🏳️ <span class="btn-text-hide">Solución</span></button>
      <button id="btn-edit-eq" class="btn-edit" style="display:none;" title="Escribir ecuación propia">✏️ <span class="btn-text-hide">Crear</span></button>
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

      <div class="final-countdown-overlay" id="final-countdown-overlay" aria-hidden="true">
        <div class="final-countdown-num" id="final-countdown-num">10</div>
        <div class="final-countdown-sub">¡Últimos segundos!</div>
      </div>
      <div class="eq-board-center">
        <div class="eq-term-left" id="eq-left">2x + 3</div>
        <div class="eq-operator op-eq" id="eq-sign">=</div>
        <div class="eq-term-right" id="eq-right">x + 6</div>
      </div>

      <div class="portal-line" id="portal-line"></div>
      <div class="portal-pill" id="portal-pill">⚡ Cruzar '=' cambia pesa ↔ globo · Clic derecho separa</div>
      <div class="floating-toast" id="floating-toast">Mensaje</div>

      <div class="solve-prompt-bar" id="solve-prompt-bar">
        <span style="font-weight:800; font-size:0.83rem; color:#bae6fd;" id="solve-prompt-label">🎯 ¿Cuánto vale x?</span>
        <span id="solve-prompt-prefix" style="font-family:'JetBrains Mono',monospace; font-weight:900; font-size:1.08rem; color:#fff;">x =</span>
        <input type="text" id="solve-x-input" class="solve-prompt-input" placeholder="ej: 4 o 3/2" autocomplete="off" spellcheck="false" />
        <button class="btn-continue" id="btn-submit-x" style="width:auto; padding:7px 13px; font-size:0.83rem; border-radius:10px;">Comprobar ✓</button>
      </div>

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
  let rushMusicInterval = null;
  let rushStepIdx = 0;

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

  // (2) Música de prisa sintetizada para la ronda sorpresa
  const RUSH_NOTES = [587.33, 698.46, 880.00, 698.46, 659.25, 783.99, 987.77, 1174.66];
  function startSurpriseRushMusic() {
    stopSurpriseRushMusic();
    rushStepIdx = 0;
    const tick = () => {
      if (!isSurpriseChallenge || alreadyScored) {
        stopSurpriseRushMusic();
        return;
      }
      const note = RUSH_NOTES[rushStepIdx % RUSH_NOTES.length];
      playTone(note, 'triangle', 0.13, 0.08, 0);
      if (rushStepIdx % 2 === 0) {
        playTone(146.83, 'sawtooth', 0.11, 0.045, 0);
      }
      rushStepIdx++;
    };
    tick();
    rushMusicInterval = setInterval(tick, 220);
  }

  function stopSurpriseRushMusic() {
    if (rushMusicInterval) {
      clearInterval(rushMusicInterval);
      rushMusicInterval = null;
    }
  }

  const sfx = {
    pop: () => playTone(430, 'sine', 0.08, 0.1, 0),
    flip: () => { playTone(520, 'triangle', 0.11, 0.11, 0); playTone(780, 'triangle', 0.15, 0.11, 0.05); },
    boom: () => { playTone(620, 'sine', 0.13, 0.13, 0); playTone(290, 'sawtooth', 0.18, 0.08, 0.04); },
    split: () => { playTone(660, 'sine', 0.07, 0.1, 0); playTone(880, 'sine', 0.09, 0.1, 0.05); },
    levelUp: () => [523.25, 659.25, 783.99, 1046.50, 1318.51].forEach((f, i) => playTone(f, 'triangle', 0.34, 0.16, i * 0.09)),
    win: () => [523.25, 659.25, 783.99, 1046.50].forEach((f, i) => playTone(f, 'triangle', 0.28, 0.14, i * 0.08))
  };

  let currentMode = 'campaign';
  let academyIndex = 0;
  let fractionIndex = 0;
  let isSurpriseChallenge = false;
  let surpriseLevelDone = 0;
  let surpriseTimeoutHandled = false;
  let levelGamesPlayed = {};
  let surpriseTargetGameByLevel = {};
  let surpriseTriggeredInLevel = {};

  function getSurpriseTargetForLevel(lvl) {
    if (!surpriseTargetGameByLevel[lvl]) {
      surpriseTargetGameByLevel[lvl] = Math.floor(Math.random() * 4) + 3;
    }
    return surpriseTargetGameByLevel[lvl];
  }
  let customEqData = {
    x_val: makeFrac(3, 2),
    lx: makeFrac(2, 1),
    lu: makeFrac(1, 1),
    rx: makeFrac(0, 1),
    ru: makeFrac(4, 1)
  };

  // (1) Registro por nivel/contexto para nunca repetir ni x ni ecuaciones en un mismo nivel
  const seenEquationsByBucket = new Map();
  const seenSolutionsByBucket = new Map();

  function getCurrentBucketKey() {
    if (currentMode === 'campaign') return 'campaign_lvl_' + profile.level;
    if (currentMode === 'symbolic') return 'symbolic_diff_' + symbolicDifficulty;
    return 'mode_' + currentMode;
  }

  function getBucketSets(bucketKey) {
    if (!seenEquationsByBucket.has(bucketKey)) seenEquationsByBucket.set(bucketKey, new Set());
    if (!seenSolutionsByBucket.has(bucketKey)) seenSolutionsByBucket.set(bucketKey, new Set());
    return {
      eqSet: seenEquationsByBucket.get(bucketKey),
      solSet: seenSolutionsByBucket.get(bucketKey)
    };
  }

  function fracKey(f) {
    const nf = makeFrac(f.num, f.den);
    return nf.num + "/" + nf.den;
  }

  function isValidUniqueSolvableEquation(eq) {
    if (!eq || !eq.lx || !eq.lu || !eq.rx || !eq.ru) return false;
    const dx = subFrac(eq.lx, eq.rx);
    if (dx.num === 0) return false; // Nunca sin solución ni infinitas soluciones
    return true;
  }

  function markEquationUsed(eq) {
    const bucketKey = getCurrentBucketKey();
    const { eqSet, solSet } = getBucketSets(bucketKey);
    const lxs = fracKey(eq.lx), lus = fracKey(eq.lu), rxs = fracKey(eq.rx), rus = fracKey(eq.ru);
    eqSet.add(lxs + "|" + lus + "|" + rxs + "|" + rus);
    eqSet.add(rxs + "|" + rus + "|" + lxs + "|" + lus);
    if (eq.x_val) {
      solSet.add(fracKey(eq.x_val));
    }
  }

  function isEquationOrSolutionRepeated(eq, strictSolution = true, bucketKey = getCurrentBucketKey()) {
    const { eqSet, solSet } = getBucketSets(bucketKey);
    const lxs = fracKey(eq.lx), lus = fracKey(eq.lu), rxs = fracKey(eq.rx), rus = fracKey(eq.ru);
    const k1 = lxs + "|" + lus + "|" + rxs + "|" + rus;
    const k2 = rxs + "|" + rus + "|" + lxs + "|" + lus;
    if (eqSet.has(k1) || eqSet.has(k2)) return true;
    if (strictSolution && eq.x_val && solSet.has(fracKey(eq.x_val))) return true;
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
    { title: "Nivel 10/10: Maestro del Álgebra", skill: "Síntesis integral entera", x_val: makeFrac(-4), lx: makeFrac(3), lu: makeFrac(-2), rx: makeFrac(1), ru: makeFrac(-10) }
  ];

  const TRAP_EQUATIONS = [
    { title: "Trampa 1/8: Coeficiente negativo (-2x = 8)", skill: "Dividir entre negativo (-2)", x_val: makeFrac(-4), lx: makeFrac(-2), lu: makeFrac(0), rx: makeFrac(0), ru: makeFrac(8) },
    { title: "Trampa 2/8: Incógnita a la derecha (7 = 2x + 1)", skill: "Despejar x en el lado derecho", x_val: makeFrac(3), lx: makeFrac(0), lu: makeFrac(7), rx: makeFrac(2), ru: makeFrac(1) },
    { title: "Trampa 3/8: Restar un término negativo (x - 4 = -7)", skill: "Signos al pasar -4 al otro lado", x_val: makeFrac(-3), lx: makeFrac(1), lu: makeFrac(-4), rx: makeFrac(0), ru: makeFrac(-7) },
    { title: "Trampa 4/8: X negativa a ambos lados (2x + 3 = 5x - 3)", skill: "Agrupar x sin perder el signo", x_val: makeFrac(2), lx: makeFrac(2), lu: makeFrac(3), rx: makeFrac(5), ru: makeFrac(-3) },
    { title: "Trampa 5/8: Coeficiente -1 (-x + 5 = 4)", skill: "Cambiar signo cuando queda -x", x_val: makeFrac(1), lx: makeFrac(-1), lu: makeFrac(5), rx: makeFrac(0), ru: makeFrac(4) },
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
  let memoryProfileFallback = { xp: 0, level: 1, solved: 0, streak: 0, academyIndex: 0, fractionIndex: 0, trapIndex: 0 };

  function loadSavedProfile() {
    const cleanDefault = { xp: 0, level: 1, solved: 0, streak: 0, academyIndex: 0, fractionIndex: 0, trapIndex: 0 };
    try {
      const raw = window.localStorage && window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return { ...cleanDefault };
      const parsed = JSON.parse(raw);
      const lvl = Math.max(1, parseInt(parsed.level, 10) || 1);
      const xp = Math.max(0, Math.min(POINTS_PER_LEVEL - 1, parseInt(parsed.xp, 10) || 0));
      const solved = Math.max(0, parseInt(parsed.solved, 10) || 0);
      const streak = Math.max(0, parseInt(parsed.streak, 10) || 0);
      const savedAcademy = Math.max(0, Math.min(ACADEMY_LEVELS.length, parseInt(parsed.academyIndex, 10) || 0));
      const savedFraction = Math.max(0, parseInt(parsed.fractionIndex, 10) || 0);
      const savedTrap = Math.max(0, Math.min(TRAP_EQUATIONS.length, parseInt(parsed.trapIndex, 10) || 0));
      return { xp, level: lvl, solved, streak, academyIndex: savedAcademy, fractionIndex: savedFraction, trapIndex: savedTrap };
    } catch (_) {
      return { ...memoryProfileFallback };
    }
  }

  function saveProfileToStorage() {
    profile.academyIndex = academyIndex;
    profile.fractionIndex = fractionIndex;
    profile.trapIndex = trapIndex;
    memoryProfileFallback = { ...profile };
    try {
      if (window.localStorage) {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(profile));
      }
    } catch (_) {}
  }

  function resetProfileToZero() {
    academyIndex = 0;
    fractionIndex = 0;
    trapIndex = 0;
    profile = { xp: 0, level: 1, solved: 0, streak: 0, academyIndex: 0, fractionIndex: 0, trapIndex: 0 };
    surpriseLevelDone = 0;
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();
    document.body.classList.remove('surprise-theme');
    levelGamesPlayed = {};
    surpriseTargetGameByLevel = {};
    surpriseTriggeredInLevel = {};
    seenEquationsByBucket.clear();
    seenSolutionsByBucket.clear();
    saveProfileToStorage();
    updateProfileHUD();
    updateSplashProgressBadges();
    if (currentMode === 'campaign') {
      loadNextEquation();
    }
    showToast("↺ Perfil reiniciado: empiezas desde Nivel 1 con 0 XP", false, 2400);
  }
  document.getElementById('btn-reset-profile').addEventListener('click', resetProfileToZero);

  let profile = loadSavedProfile();
  academyIndex = profile.academyIndex || 0;
  fractionIndex = profile.fractionIndex || 0;
  trapIndex = profile.trapIndex || 0;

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
    currentMode === 'academy' || currentMode === 'fractions' || currentMode === 'traps' || currentMode === 'custom' || currentMode === 'symbolic';

  // (6) Anuncio espectacular por pantalla al pasar de nivel
  function showLevelUpAnnouncement(newLvl, skillText) {
    const overlay = document.getElementById('levelup-overlay');
    const numEl = document.getElementById('levelup-num');
    const rankEl = document.getElementById('levelup-rank');
    const skillEl = document.getElementById('levelup-skill');
    if (!overlay) return;
    numEl.textContent = "NIVEL " + newLvl;
    rankEl.textContent = getLevelBadge(newLvl);
    skillEl.textContent = skillText;
    overlay.classList.add('show');
    sfx.levelUp();
    const w = fxCanvas.width || window.innerWidth;
    const h = fxCanvas.height || window.innerHeight;
    const pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a855f7', '#ffffff'];
    spawnParticles(w * 0.25, h * 0.35, pal, 55, 10);
    spawnParticles(w * 0.5, h * 0.25, pal, 60, 11);
    spawnParticles(w * 0.75, h * 0.35, pal, 55, 10);
  }

  document.getElementById('btn-close-levelup').addEventListener('click', () => {
    document.getElementById('levelup-overlay').classList.remove('show');
  });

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
      const skillUnlocked = getCampaignStructureLabel(profile.level).replace(/^Nivel \d+\/\d+ ·\s*/i, '');
      showLevelUpAnnouncement(profile.level, skillUnlocked);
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
    }

    const surpriseActive = currentMode === 'campaign' && isSurpriseChallenge;
    document.body.classList.toggle('surprise-theme', surpriseActive);
    const surpriseBadge = document.getElementById('surprise-banner-hud');
    if (surpriseBadge) {
      surpriseBadge.style.display = surpriseActive ? 'inline-flex' : 'none';
    }

    const editEqBtn = document.getElementById('btn-edit-eq');
    if (editEqBtn) {
      editEqBtn.style.display = currentMode === 'custom' ? 'inline-flex' : 'none';
    }

    const isFracMode = currentMode === 'fractions' || hasAnyFractionInState();
    document.getElementById('mode-badge-hud').style.display = isFracMode ? 'inline-block' : 'none';
    document.querySelectorAll('.frac-dock-item').forEach(el => {
      el.style.display = isFracMode ? 'flex' : 'none';
    });

    updateSplashProgressBadges();
  }

  function updateSplashProgressBadges() {
    const acadEl = document.getElementById('splash-academy-progress');
    if (acadEl) {
      if (academyIndex >= ACADEMY_LEVELS.length) {
        acadEl.textContent = "✅ Completado (" + ACADEMY_LEVELS.length + "/" + ACADEMY_LEVELS.length + ")";
        acadEl.classList.add('completed');
      } else {
        acadEl.textContent = "Nivel " + (academyIndex + 1) + "/" + ACADEMY_LEVELS.length;
        acadEl.classList.remove('completed');
      }
    }
    const trapsEl = document.getElementById('splash-traps-progress');
    if (trapsEl) {
      if (trapIndex >= TRAP_EQUATIONS.length) {
        trapsEl.textContent = "✅ Completado (" + TRAP_EQUATIONS.length + "/" + TRAP_EQUATIONS.length + ")";
        trapsEl.classList.add('completed');
      } else {
        trapsEl.textContent = "Trampa " + (trapIndex + 1) + "/" + TRAP_EQUATIONS.length;
        trapsEl.classList.remove('completed');
      }
    }
  }

  function showModeCompletedModal(mode) {
    const overlay = document.getElementById('mode-completed-overlay');
    const ribbon = document.getElementById('mode-completed-ribbon');
    const title = document.getElementById('mode-completed-title');
    const badge = document.getElementById('mode-completed-badge');
    const desc = document.getElementById('mode-completed-desc');
    if (!overlay) return;

    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('solve-prompt-bar').style.display = 'none';

    if (mode === 'academy') {
      ribbon.textContent = "🎓 ACADEMIA GUIADA";
      title.textContent = "¡Modo completado!";
      badge.textContent = "Nivel " + ACADEMY_LEVELS.length + "/" + ACADEMY_LEVELS.length + " · 100% superado";
      desc.textContent = "Has completado los 10 niveles progresivos de la Academia Guiada, desde las primeras pesas hasta las ecuaciones con signos negativos.";
    } else {
      ribbon.textContent = "🪤 ERRORES FRECUENTES";
      title.textContent = "¡Modo completado!";
      badge.textContent = "Trampa " + TRAP_EQUATIONS.length + "/" + TRAP_EQUATIONS.length + " · 100% superado";
      desc.textContent = "Has superado las 8 trampas algebraicas clásicas sin caer en los errores típicos de signo y despeje.";
    }

    overlay.classList.add('show');
    sfx.levelUp();
    const w = fxCanvas.width || window.innerWidth;
    const h = fxCanvas.height || window.innerHeight;
    const pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a855f7', '#ffffff'];
    spawnParticles(w * 0.25, h * 0.35, pal, 50, 10);
    spawnParticles(w * 0.5, h * 0.25, pal, 55, 11);
    spawnParticles(w * 0.75, h * 0.35, pal, 50, 10);
  }

  function restartCompletedMode(mode) {
    document.getElementById('mode-completed-overlay').classList.remove('show');
    currentMode = mode;
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();
    document.getElementById('splash-screen').classList.add('hidden');
    setBoardModeVisibility(false);
    if (mode === 'academy') {
      academyIndex = 0;
      saveProfileToStorage();
      updateProfileHUD();
      applyEquationToBoard(ACADEMY_LEVELS[0]);
      showToast("🔄 Academia Guiada reiniciada desde el Nivel 1/10");
    } else if (mode === 'traps') {
      trapIndex = 0;
      saveProfileToStorage();
      updateProfileHUD();
      applyEquationToBoard(TRAP_EQUATIONS[0]);
      showToast("🔄 Errores Frecuentes reiniciado desde la Trampa 1/8");
    }
  }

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

  function parseLinearAtom(tok) {
    // Soporta: x, +x, -x, 2x, -3x, 1/2x, (1/2)x, (-3/4)x, x/2, -x/3, 3x/2, -2x/5, +4, -3/2
    if (!tok) return null;
    if (tok.includes('x')) {
      const mFracX = tok.match(/^([+\-]?)(\d*)x\/(\d+)$/);
      if (mFracX) {
        const sign = mFracX[1] === '-' ? -1 : 1;
        const num = mFracX[2] === '' ? 1 : parseInt(mFracX[2], 10);
        const den = parseInt(mFracX[3], 10);
        if (isNaN(num) || isNaN(den) || den === 0) return null;
        return { x: makeFrac(sign * num, den), u: makeFrac(0, 1) };
      }
      const mParenX = tok.match(/^([+\-]?)\(([+\-]?\d+(?:\/\d+)?)\)x$/);
      if (mParenX) {
        const outerSign = mParenX[1] === '-' ? -1 : 1;
        const innerF = parseFracToken(mParenX[2]);
        if (!innerF) return null;
        return { x: mulFrac(makeFrac(outerSign, 1), innerF), u: makeFrac(0, 1) };
      }
      const coefPart = tok.replace('x', '');
      if (tok.indexOf('x') !== tok.length - 1) return null;
      if (coefPart === '+' || coefPart === '') return { x: makeFrac(1, 1), u: makeFrac(0, 1) };
      if (coefPart === '-') return { x: makeFrac(-1, 1), u: makeFrac(0, 1) };
      const f = parseFracToken(coefPart);
      if (!f) return null;
      return { x: f, u: makeFrac(0, 1) };
    } else {
      const mParenU = tok.match(/^([+\-]?)\(([+\-]?\d+(?:\/\d+)?)\)$/);
      if (mParenU) {
        const outerSign = mParenU[1] === '-' ? -1 : 1;
        const innerF = parseFracToken(mParenU[2]);
        if (!innerF) return null;
        return { x: makeFrac(0, 1), u: mulFrac(makeFrac(outerSign, 1), innerF) };
      }
      const f = parseFracToken(tok);
      if (!f) return null;
      return { x: makeFrac(0, 1), u: f };
    }
  }

  function parseFlatLinearExpr(expr) {
    if (!expr) return null;
    const normalized = (expr[0] === '+' || expr[0] === '-') ? expr : '+' + expr;
    const tokens = [];
    let depth = 0;
    let start = 0;
    for (let i = 0; i < normalized.length; i++) {
      const ch = normalized[i];
      if (ch === '(') depth++;
      else if (ch === ')') {
        depth--;
        if (depth < 0) return null;
      } else if ((ch === '+' || ch === '-') && depth === 0 && i > start) {
        tokens.push(normalized.slice(start, i));
        start = i;
      }
    }
    if (depth !== 0) return null;
    tokens.push(normalized.slice(start));

    let xTotal = makeFrac(0, 1);
    let uTotal = makeFrac(0, 1);
    for (const tok of tokens) {
      const parsed = parseLinearAtom(tok);
      if (!parsed) return null;
      xTotal = addFrac(xTotal, parsed.x);
      uTotal = addFrac(uTotal, parsed.u);
    }
    return { xTotal, uTotal };
  }

  function parseSidePolynomial(sideStr) {
    let clean = sideStr.replace(/\s+/g, '').replace(/\*/g, '').toLowerCase();
    if (!clean) return null;
    if (!/^[0-9x+\-\/()]+$/.test(clean)) return null;

    // Expande paréntesis simples: ej. 2(x+1), -(x-3), +(2x+1), (x+2)/3, (1/2)x
    let guard = 0;
    while (clean.includes('(') && guard < 12) {
      guard++;
      const mCoefParen = clean.match(/([+\-]?)\(([+\-]?\d+\/\d+)\)x/);
      if (mCoefParen) {
        const sign = mCoefParen[1] === '-' ? -1 : 1;
        const f = parseFracToken(mCoefParen[2]);
        if (!f) return null;
        const res = mulFrac(makeFrac(sign, 1), f);
        const rep = (res.num >= 0 ? '+' : '') + formatFrac(res) + 'x';
        clean = clean.replace(mCoefParen[0], rep);
        continue;
      }

      const mGroup = clean.match(/([+\-]?(?:\d+(?:\/\d+)?)?)\(([^()]+)\)(?:\/(\d+))?/);
      if (!mGroup) return null;
      const multStr = mGroup[1];
      const innerStr = mGroup[2];
      const divStr = mGroup[3];

      let factor = makeFrac(1, 1);
      if (multStr === '-') factor = makeFrac(-1, 1);
      else if (multStr === '+' || multStr === '') factor = makeFrac(1, 1);
      else {
        const mf = parseFracToken(multStr);
        if (!mf) return null;
        factor = mf;
      }
      if (divStr) {
        const dv = parseInt(divStr, 10);
        if (isNaN(dv) || dv === 0) return null;
        factor = divFrac(factor, makeFrac(dv, 1));
      }

      const innerParsed = parseFlatLinearExpr(innerStr);
      if (!innerParsed) return null;
      const expandedX = mulFrac(factor, innerParsed.xTotal);
      const expandedU = mulFrac(factor, innerParsed.uTotal);

      let expandedStr = '';
      if (expandedX.num !== 0) {
        expandedStr += (expandedX.num > 0 ? '+' : '') + formatFrac(expandedX) + 'x';
      }
      if (expandedU.num !== 0) {
        expandedStr += (expandedU.num > 0 ? '+' : '') + formatFrac(expandedU);
      }
      if (!expandedStr) expandedStr = '+0';

      clean = clean.slice(0, mGroup.index) + expandedStr + clean.slice(mGroup.index + mGroup[0].length);
    }

    if (clean.includes('(') || clean.includes(')')) return null;
    clean = clean.replace(/\+\-/g, '-').replace(/\-\-/g, '+').replace(/\+\+/g, '+').replace(/\-\+/g, '-');
    return parseFlatLinearExpr(clean);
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
      previewStatus.textContent = '⚠️ Usa términos como 2x, x/2, (1/2)x, 2(x + 1), -x, +4';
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
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();
    customEqData = {
      x_val: parsedValidEq.x_val,
      lx: parsedValidEq.lx,
      lu: parsedValidEq.lu,
      rx: parsedValidEq.rx,
      ru: parsedValidEq.ru
    };
    currentMode = 'custom';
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
      lastStageW = 0;
      wakePhysicsLoop();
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
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();
    if (sectionChanged) {
      resetSectionStreak();
    }
    document.getElementById('splash-screen').classList.add('hidden');
    setBoardModeVisibility(mode === 'symbolic');
    if (mode === 'symbolic') {
      loadNextSymbolicEquation();
    } else if (mode === 'academy') {
      academyIndex = Math.max(0, Math.min(ACADEMY_LEVELS.length, profile.academyIndex || 0));
      if (academyIndex >= ACADEMY_LEVELS.length) {
        updateProfileHUD();
        showModeCompletedModal('academy');
      } else {
        applyEquationToBoard(ACADEMY_LEVELS[academyIndex]);
      }
    } else if (mode === 'fractions') {
      fractionIndex = Math.max(0, profile.fractionIndex || 0);
      if (fractionIndex < FRACTION_CURRICULUM.length) {
        applyEquationToBoard(FRACTION_CURRICULUM[fractionIndex]);
      } else {
        applyEquationToBoard(generateRandomFractionEquation());
      }
    } else if (mode === 'traps') {
      trapIndex = Math.max(0, Math.min(TRAP_EQUATIONS.length, profile.trapIndex || 0));
      if (trapIndex >= TRAP_EQUATIONS.length) {
        updateProfileHUD();
        showModeCompletedModal('traps');
      } else {
        applyEquationToBoard(TRAP_EQUATIONS[trapIndex]);
      }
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
  document.getElementById('btn-edit-eq').addEventListener('click', openCustomBuilder);
  document.getElementById('btn-lobby').addEventListener('click', () => {
    stopSurpriseRushMusic();
    document.getElementById('mode-completed-overlay').classList.remove('show');
    updateSplashProgressBadges();
    document.getElementById('splash-screen').classList.remove('hidden');
  });
  document.getElementById('btn-restart-completed-mode').addEventListener('click', () => {
    restartCompletedMode(currentMode === 'traps' ? 'traps' : 'academy');
  });
  document.getElementById('btn-back-lobby-completed').addEventListener('click', () => {
    document.getElementById('mode-completed-overlay').classList.remove('show');
    updateSplashProgressBadges();
    document.getElementById('splash-screen').classList.remove('hidden');
  });
  document.getElementById('btn-notebook-toggle').addEventListener('click', toggleNotebook);
  document.getElementById('btn-close-notebook').addEventListener('click', toggleNotebook);
  document.getElementById('btn-sound').addEventListener('click', () => {
    soundEnabled = !soundEnabled;
    document.getElementById('btn-sound').textContent = soundEnabled ? '🔊' : '🔇';
    if (!soundEnabled) {
      stopSurpriseRushMusic();
    } else if (isSurpriseChallenge && !alreadyScored) {
      startSurpriseRushMusic();
    }
  });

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
  let lastCountdownSecond = null;

  function getElapsedSeconds() {
    return Math.max(0, Math.floor((Date.now() - equationStartTime) / 1000));
  }

  function hideFinalCountdown() {
    const ov = document.getElementById('final-countdown-overlay');
    const pill = document.getElementById('timer-pill');
    if (ov) ov.classList.remove('active');
    if (pill) pill.classList.remove('critical-pulse');
    lastCountdownSecond = null;
  }

  let autoAdvanceTimeoutId = null;

  function handleTimeExpired() {
    if (alreadyScored || surpriseTimeoutHandled) return;
    surpriseTimeoutHandled = true;
    alreadyScored = true;
    clearInterval(timerIntervalId); clearTimeout(autoAdvanceTimeoutId);
    clearTimeout(autoAdvanceTimeoutId);
    stopSurpriseRushMusic();
    hideFinalCountdown();

    profile.streak = 0;
    saveProfileToStorage();
    updateProfileHUD();
    sfx.boom();

    const solStr = formatFrac(state.xValue);
    document.getElementById('solve-prompt-bar').style.display = 'none';
    document.getElementById('op-dialog-overlay').style.display = 'none';
    document.getElementById('notebook-panel').classList.remove('open');

    // Mostrar la solución directamente en la balanza y en el cuaderno
    state.left = [];
    state.right = [];
    pushFracBoxes(state.left, makeFrac(1, 1), 'x');
    pushFracBoxes(state.right, state.xValue, 'u');
    renderAll();
    recordVerificationSteps(state.xValue);

    document.getElementById('victory-stars').textContent = '⏱️';
    document.getElementById('victory-kicker').textContent = isSurpriseChallenge
      ? "¡Tiempo Agotado en la Partida Sorpresa!"
      : "¡Se acabó el tiempo!";
    document.getElementById('victory-sol').textContent = "Solución: x = " + solStr;
    const decEl = document.getElementById('victory-dec');
    if (decEl) {
      decEl.style.display = 'block';
      decEl.textContent = "Vamos a pasar a otra ecuación...";
    }
    document.getElementById('vic-stat1-lbl').textContent = "Límite:";
    document.getElementById('vic-time').textContent = isSurpriseChallenge ? "10s" : "60s";
    document.getElementById('vic-stat2-lbl').textContent = "Movimientos:";
    document.getElementById('vic-moves').textContent = String(movesMade);
    document.getElementById('vic-stat3-lbl').textContent = "Puntuación:";
    document.getElementById('vic-xp').textContent = "0 pts";

    const continueBtn = document.getElementById('btn-continue');
    if (continueBtn) {
      continueBtn.textContent = "Pasando a otra ecuación... ➔";
    }

    showToast("⏱️ ¡Se acabó el tiempo! La solución es x = " + solStr + ". Vamos a pasar a otra ecuación...", true, 3600);
    document.getElementById('victory-overlay').style.display = 'flex';

    autoAdvanceTimeoutId = setTimeout(() => {
      autoAdvanceTimeoutId = null;
      document.getElementById('victory-overlay').style.display = 'none';
      loadNextEquation();
    }, 3600);
  }

  function updateTimerHUD() {
    const elapsed = getElapsedSeconds();
    const totalLimit = isSurpriseChallenge ? 10 : 60;
    const remaining = Math.max(0, totalLimit - elapsed);
    const pill = document.getElementById('timer-pill');
    const val = document.getElementById('timer-val');
    const cdOverlay = document.getElementById('final-countdown-overlay');
    const cdNum = document.getElementById('final-countdown-num');
    if (!pill || !val) return;
    val.textContent = remaining + "s";
    pill.classList.remove('warn', 'danger', 'surprise-mode', 'critical-pulse');

    if (remaining <= 10 && remaining > 0 && !alreadyScored) {
      pill.classList.add('critical-pulse');
      if (cdOverlay && cdNum) {
        cdOverlay.classList.add('active');
        if (lastCountdownSecond !== remaining) {
          lastCountdownSecond = remaining;
          cdNum.textContent = String(remaining);
          cdNum.classList.remove('tick-anim');
          void cdNum.offsetWidth;
          cdNum.classList.add('tick-anim');
          const pitch = remaining <= 3 ? 987.77 : 740.0;
          playTone(pitch, 'sine', 0.09, remaining <= 3 ? 0.12 : 0.075, 0);
        }
      }
    } else {
      hideFinalCountdown();
    }

    if (isSurpriseChallenge) {
      pill.classList.add('surprise-mode');
      if (remaining <= 4) pill.classList.add('danger');
    } else {
      if (remaining <= 10) pill.classList.add('danger');
      else if (remaining <= 25) pill.classList.add('warn');
    }

    if (remaining === 0 && !alreadyScored && !isUntimedLearningMode()) {
      handleTimeExpired();
    }
  }

  function startEquationTimer() {
    clearInterval(timerIntervalId); clearTimeout(autoAdvanceTimeoutId);
    surpriseTimeoutHandled = false;
    hideFinalCountdown();
    equationStartTime = Date.now();
    if (isUntimedLearningMode()) {
      stopSurpriseRushMusic();
      return;
    }
    updateTimerHUD();
    if (isSurpriseChallenge) {
      startSurpriseRushMusic();
    } else {
      stopSurpriseRushMusic();
    }
    timerIntervalId = setInterval(() => {
      if (!alreadyScored && !isUntimedLearningMode()) updateTimerHUD();
    }, 150);
  }

  const hasAnyFractionInState = () =>
    [...state.left, ...state.right].some(i => i.den > 1) || state.xValue.den > 1;

  const fxCanvas = document.getElementById('fx-canvas');
  const fxCtx = fxCanvas.getContext('2d');
  let particles = [];

  function spawnParticles(x, y, colors, count, spread) {
    wakePhysicsLoop();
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
    if (currentMode === 'symbolic') { undoSymbolicAction(); return; }
    if (undoStack.length === 0) return;
    const prev = undoStack.pop();
    state.left = prev.left;
    state.right = prev.right;
    stepHistory = prev.stepHistory;
    movesMade = prev.movesMade;
    document.getElementById('btn-undo').disabled = undoStack.length === 0;
    renderHistory(); renderAll(); sfx.pop();
  }

  function estimateMinimumAlgebraSteps(eq) {
    if (!eq || !isValidUniqueSolvableEquation(eq)) return 0;
    let steps = 0;
    let lx = makeFrac(eq.lx.num, eq.lx.den);
    let lu = makeFrac(eq.lu.num, eq.lu.den);
    let rx = makeFrac(eq.rx.num, eq.rx.den);
    let ru = makeFrac(eq.ru.num, eq.ru.den);

    // 1. Quitar denominadores si hay fracciones
    if ([lx.den, lu.den, rx.den, ru.den].some(d => d > 1)) {
      steps++;
      const mcm = [lx.den, lu.den, rx.den, ru.den].filter(d => d > 1).reduce((a, b) => lcm(a, b), 1);
      const mf = makeFrac(mcm, 1);
      lx = mulFrac(lx, mf);
      lu = mulFrac(lu, mf);
      rx = mulFrac(rx, mf);
      ru = mulFrac(ru, mf);
    }

    // 2. Agrupar términos con x si están en ambos lados
    if (lx.num !== 0 && rx.num !== 0) {
      steps++;
    }
    const netX = subFrac(lx, rx);

    // 3. Mover el término independiente al lado opuesto
    const keepLeft = fracToFloat(lx) >= fracToFloat(rx);
    if (keepLeft) {
      if (lu.num !== 0) steps++;
    } else {
      if (ru.num !== 0) steps++;
    }

    // 4. Dividir entre coeficiente != 1 o cambiar signo si -1
    if (!eqFrac(netX, makeFrac(1, 1)) && !eqFrac(netX, makeFrac(-1, 1))) {
      steps++;
    } else if ((keepLeft && netX.num < 0) || (!keepLeft && netX.num > 0)) {
      steps++;
    }
    return steps;
  }

  function buildCampaignCandidateByLevel(level, randInt) {
    let x_val, lx, lu, rx, ru;

    if (level === 1) {
      x_val = randInt(1, 9);
      lx = 1; rx = 0;
      lu = randInt(1, 8);
      ru = lx * x_val + lu;
    } else if (level === 2) {
      x_val = randInt(1, 10);
      lx = 1; rx = 0;
      lu = randInt(-8, -1);
      ru = lx * x_val + lu;
    } else if (level === 3) {
      x_val = randInt(-8, 9); if (x_val === 0) x_val = 3;
      lx = randInt(2, 4); rx = 0;
      lu = randInt(-8, 8);
      ru = lx * x_val + lu;
    } else if (level === 4) {
      x_val = randInt(-8, 9); if (x_val === 0) x_val = 4;
      lx = randInt(2, 5); rx = randInt(1, 4); if (lx === rx) lx++;
      lu = randInt(-8, 8);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 5) {
      x_val = randInt(-10, -1);
      if (Math.random() < 0.5) {
        lx = randInt(2, 4); rx = randInt(-2, 1); if (lx === rx) lx += 2;
      } else {
        lx = randInt(-2, 2); rx = randInt(2, 4); if (lx === rx) rx += 2;
      }
      lu = randInt(-8, 8);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 6) {
      x_val = randInt(-9, 9); if (x_val === 0) x_val = -3;
      const netX = -randInt(1, 3);
      rx = randInt(2, 4);
      lx = rx + netX;
      lu = randInt(-8, 8);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 7) {
      x_val = randInt(-8, 8); if (x_val === 0) x_val = 3;
      const den = [2, 3, 4][randInt(0, 2)];
      lx = makeFrac(randInt(1, 3), 1);
      rx = makeFrac(randInt(0, 1), 1);
      const lNum = randInt(-4, 4);
      lu = makeFrac(lNum, Math.random() < 0.65 ? den : 1);
      const diffX = subFrac(lx, rx);
      ru = addFrac(mulFrac(diffX, makeFrac(x_val, 1)), lu);
      if (Math.abs(fracToFloat(ru)) > 11 || ru.den > 4 || diffX.num === 0) return null;
      return { x_val: makeFrac(x_val, 1), lx, lu, rx, ru };
    } else {
      const den = [2, 3, 4, 6][randInt(0, 3)];
      const xNum = randInt(-9, 10) || 1;
      const sol = makeFrac(xNum, den);
      const useFracX = Math.random() < 0.6;
      if (useFracX) {
        const cDen = [2, 3][randInt(0, 1)];
        const ln = randInt(1, 5);
        const rn = Math.random() < 0.5 ? 0 : randInt(-2, 2);
        if (ln === rn) return null;
        lx = makeFrac(ln, cDen);
        rx = makeFrac(rn, cDen);
      } else {
        lx = makeFrac(randInt(2, 4), 1);
        rx = makeFrac(randInt(0, 2), 1);
        if (eqFrac(lx, rx)) return null;
      }
      lu = makeFrac(randInt(-5, 5), Math.random() < 0.5 ? 2 : 1);
      ru = addFrac(mulFrac(subFrac(lx, rx), sol), lu);
      if (Math.abs(fracToFloat(ru)) > 11 || ru.den > 6) return null;
      return { x_val: sol, lx, lu, rx, ru };
    }

    if (lx === rx) return null; // Garantiza solución única siempre
    if (Math.abs(lu) > 12 || Math.abs(ru) > 12) return null;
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
    const bucketKey = 'campaign_lvl_' + profile.level;
    const maxAllowedSteps = profile.level <= 2 ? 2 : (profile.level <= 5 ? 3 : 4);

    // Primero exige ecuación nueva, solución x nueva y complejidad didáctica acotada
    let attempts = 0;
    while (attempts < 950) {
      attempts++;
      const candidate = buildCampaignCandidateByLevel(profile.level, randInt);
      if (!candidate || !isValidUniqueSolvableEquation(candidate)) continue;
      const minSteps = estimateMinimumAlgebraSteps(candidate);
      if (minSteps < 1 || minSteps > maxAllowedSteps) continue;
      if (!isEquationOrSolutionRepeated(candidate, true, bucketKey)) {
        return candidate;
      }
    }

    // Si en ese nivel ya se usaron todas las soluciones x del rango, limpia solo el registro de soluciones del nivel y mantiene ecuaciones únicas
    const { solSet } = getBucketSets(bucketKey);
    solSet.clear();
    attempts = 0;
    while (attempts < 950) {
      attempts++;
      const candidate = buildCampaignCandidateByLevel(profile.level, randInt);
      if (!candidate || !isValidUniqueSolvableEquation(candidate)) continue;
      const minSteps = estimateMinimumAlgebraSteps(candidate);
      if (minSteps < 1 || minSteps > maxAllowedSteps) continue;
      if (!isEquationOrSolutionRepeated(candidate, true, bucketKey)) {
        return candidate;
      }
    }

    // Respaldo determinista garantizado con solución única
    for (let s = 1; s <= 60; s++) {
      const sign = s % 2 === 0 ? -1 : 1;
      const val = sign * ((s % 9) + 1);
      const lx = makeFrac(2), rx = makeFrac(1);
      const lu = makeFrac(((s * 3) % 9) - 4);
      const ru = addFrac(mulFrac(subFrac(lx, rx), makeFrac(val)), lu);
      if (Math.abs(ru.num) <= 11) {
        const candidate = { x_val: makeFrac(val), lx, lu, rx, ru };
        if (isValidUniqueSolvableEquation(candidate) && !isEquationOrSolutionRepeated(candidate, false, bucketKey)) {
          return candidate;
        }
      }
    }
    return { x_val: makeFrac(4), lx: makeFrac(2), lu: makeFrac(-1), rx: makeFrac(1), ru: makeFrac(3) };
  }

  function generateRandomFractionEquation() {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    const denPool = [2, 3, 4, 5, 6];
    const bucketKey = getCurrentBucketKey();

    for (const strictSol of [true, false]) {
      if (!strictSol) getBucketSets(bucketKey).solSet.clear();
      let attempts = 0;
      while (attempts < 850) {
        attempts++;
        const d = denPool[randInt(0, denPool.length - 1)];
        const xNum = randInt(-9, 10) || 1;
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
        if (diffX.num === 0) continue;
        const ru = addFrac(mulFrac(diffX, x_val), lu);

        if (Math.abs(fracToFloat(ru)) > 10 || ru.den > 6) continue;
        const candidate = { x_val, lx, lu, rx, ru };
        const minSteps = estimateMinimumAlgebraSteps(candidate);
        if (minSteps < 2 || minSteps > 4) continue;
        if (isValidUniqueSolvableEquation(candidate) && !isEquationOrSolutionRepeated(candidate, strictSol, bucketKey)) {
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
    if (!isValidUniqueSolvableEquation(eq)) {
      eq = { x_val: makeFrac(3), lx: makeFrac(2), lu: makeFrac(1), rx: makeFrac(0), ru: makeFrac(7) };
    }
    if (currentMode !== 'symbolic') setBoardModeVisibility(false);
    currentEquation = eq;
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
    if (eq.title && !isSurpriseChallenge) showToast(eq.title);
    recordStep(isSurpriseChallenge ? '⚡ Partida sorpresa (10s)' : 'Ecuación inicial');
    renderAll();
  }

  function resetCurrentEquation() {
    if (currentMode === 'symbolic' && currentEquation) { profile.streak = 0; saveProfileToStorage(); updateProfileHUD(); applySymbolicEquation(currentEquation); return; }
    if (currentEquation) { profile.streak = 0; saveProfileToStorage(); updateProfileHUD(); applyEquationToBoard(currentEquation); }
  }

  function loadNextEquation() {
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();
    if (currentMode === 'symbolic') {
      loadNextSymbolicEquation();
      return;
    }
    if (currentMode === 'academy') {
      academyIndex++;
      saveProfileToStorage();
      updateProfileHUD();
      if (academyIndex >= ACADEMY_LEVELS.length) {
        showModeCompletedModal('academy');
      } else {
        applyEquationToBoard(ACADEMY_LEVELS[academyIndex]);
      }
    } else if (currentMode === 'fractions') {
      fractionIndex++;
      saveProfileToStorage();
      if (fractionIndex < FRACTION_CURRICULUM.length) {
        applyEquationToBoard(FRACTION_CURRICULUM[fractionIndex]);
      } else {
        applyEquationToBoard(generateRandomFractionEquation());
      }
    } else if (currentMode === 'traps') {
      trapIndex++;
      saveProfileToStorage();
      updateProfileHUD();
      if (trapIndex >= TRAP_EQUATIONS.length) {
        showModeCompletedModal('traps');
      } else {
        applyEquationToBoard(TRAP_EQUATIONS[trapIndex]);
      }
    } else {
      if (currentMode === 'custom') currentMode = 'campaign';
      const lvl = profile.level;
      levelGamesPlayed[lvl] = (levelGamesPlayed[lvl] || 0) + 1;
      const targetGame = getSurpriseTargetForLevel(lvl);
      const triggerSurprise = !surpriseTriggeredInLevel[lvl] && levelGamesPlayed[lvl] >= targetGame;
      if (triggerSurprise) {
        isSurpriseChallenge = true;
        surpriseTriggeredInLevel[lvl] = true;
        surpriseLevelDone = lvl;
        const surpriseEq = generateUniqueCampaignEquation();
        surpriseEq.title = "⚡ ¡PARTIDA SORPRESA! Tienes 10s para resolverla y ganar 100 PTS";
        applyEquationToBoard(surpriseEq);
        sfx.flip();
        showToast("⚡ ¡PARTIDA SORPRESA! Complétala en ≤ 10s y gana 100 PTS", true, 3200);
      } else {
        applyEquationToBoard(generateUniqueCampaignEquation());
      }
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
    const defaultOp = isBalanced ? "=" : "≠";
    const eqStr = customEqStr || (formatExpression(L.xTotal, L.uTotal) + " " + defaultOp + " " + formatExpression(R.xTotal, R.uTotal));
    if (stepHistory.length > 0 && stepHistory[stepHistory.length - 1].eqStr === eqStr && stepHistory[stepHistory.length - 1].description === description) return;
    stepHistory.push({ description, eqStr, extraLines, isBalanced, isCheck });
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

  // (5) Clic derecho encima de una ficha con valor > 1 entero para separarla en unidades
  function splitCompositeItemIntoUnits(item, side) {
    if (item.den === 1 && Math.abs(item.num) <= 1) {
      showToast("ℹ️ Esta ficha ya es una unidad individual", false, 1800);
      return;
    }
    if (item.den > 1 && Math.abs(item.num) <= item.den) {
      showToast("ℹ️ Esta fracción es menor o igual a 1 unidad", false, 1800);
      return;
    }

    saveUndoSnapshot();
    movesMade++;
    const sign = item.num > 0 ? 1 : -1;
    const origLabel = getItemText(item);
    const el = document.querySelector('.box[data-id="' + item.id + '"]');
    if (el) {
      const r = el.getBoundingClientRect();
      const sr = document.getElementById('stage').getBoundingClientRect();
      spawnParticles(r.left - sr.left + r.width / 2, r.top - sr.top + r.height / 2, ['#38bdf8', '#fde047', '#fb7185', '#fff'], 20, 5);
    }

    state[side] = state[side].filter(it => it.id !== item.id);
    if (item.den === 1) {
      const count = Math.abs(item.num);
      for (let i = 0; i < count; i++) {
        state[side].push({ id: nextId++, kind: item.kind, num: sign, den: 1 });
      }
      const unitTxt = item.kind === 'x' ? (sign > 0 ? 'x' : '-x') : (sign > 0 ? '+1' : '-1');
      sfx.split();
      showToast("✂️ Separado " + origLabel + " en " + count + " unidades de " + unitTxt, false, 2200);
      recordStep("Separado " + origLabel + " en " + count + " × (" + unitTxt + ")");
    } else {
      const whole = Math.floor(Math.abs(item.num) / item.den);
      const rem = Math.abs(item.num) % item.den;
      for (let i = 0; i < whole; i++) {
        state[side].push({ id: nextId++, kind: item.kind, num: sign, den: 1 });
      }
      if (rem > 0) {
        state[side].push({ id: nextId++, kind: item.kind, num: sign * rem, den: item.den });
      }
      sfx.split();
      showToast("✂️ Descompuesto " + origLabel + " en enteros y fracción", false, 2200);
      recordStep("Separado " + origLabel + " en unidades");
    }
    renderAll();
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

    targetAngle = isBalanced ? 0 : Math.max(-20, Math.min(20, diff * 2.5));
    wakePhysicsLoop();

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
    if (crossed) ghostLabel.textContent = "Cruza '=' → " + getItemLabel(effItem);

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
    return "⚡ Cruzar '=' cambia pesa ↔ globo · Clic derecho separa";
  }

  // (4) Permite que una fracción pueda juntarse con un entero (ej. 1/2 + 1 = 3/2)
  function canDirectMergeItems(a, b) {
    if (a.kind !== b.kind) return false;
    if (a.den === b.den && a.num === -b.num) return true;
    if (a.den > 1 && a.den === b.den && Math.sign(a.num) === Math.sign(b.num)) return true;
    if (a.den === 1 && b.den === 1 && Math.sign(a.num) === Math.sign(b.num)) return true;
    if (((a.den > 1 && b.den === 1) || (a.den === 1 && b.den > 1)) && Math.sign(a.num) === Math.sign(b.num)) {
      return true;
    }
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
      if (sumF.num !== 0) {
        state[directMerge.side].push({ id: nextId++, kind: effDropItem.kind, num: sumF.num, den: sumF.den });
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
    if (targetSide) {
      if (activeDrag.source === 'dock') {
        saveUndoSnapshot(); movesMade++;
        const Lpre = getSideStats('left'), Rpre = getSideStats('right');
        const explicitLeft = targetSide === 'left' ? formatAppendedTerm(formatExpression(Lpre.xTotal, Lpre.uTotal), activeDrag.item) : formatExpression(Lpre.xTotal, Lpre.uTotal);
        const explicitRight = targetSide === 'right' ? formatAppendedTerm(formatExpression(Rpre.xTotal, Rpre.uTotal), activeDrag.item) : formatExpression(Rpre.xTotal, Rpre.uTotal);

        state[targetSide].push({ id: nextId++, kind: activeDrag.item.kind, num: activeDrag.item.num, den: activeDrag.item.den });
        sfx.pop();
        const explicitEq = explicitLeft + " = " + explicitRight;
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
        const explicitEq = explicitLeft + " = " + explicitRight;
        const desc = "Cruza '=': " + getShortItemLabel(activeDrag.item) + " → " + getShortItemLabel(flippedItem) + " (" + explicitEq + ")";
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

  function simplifyCurrentEquation() {
    if (currentMode === 'symbolic') {
      let changed = false;
      ['left', 'right'].forEach(side => {
        if (symState[side].length > 1) {
          const totals = getSymbolicSideTotals(side);
          const nextCount = (totals.xTotal.num !== 0 ? 1 : 0) + (totals.uTotal.num !== 0 ? 1 : 0);
          if (nextCount !== symState[side].length) changed = true;
        }
      });
      if (!changed) {
        showToast("ℹ️ Todos los términos semejantes ya están agrupados", false, 2000);
        return;
      }
      saveSymbolicUndo();
      movesMade++;
      ['left', 'right'].forEach(side => {
        const totals = getSymbolicSideTotals(side);
        const nextArr = [];
        if (totals.xTotal.num !== 0) nextArr.push({ id: symNextId++, kind: 'x', num: totals.xTotal.num, den: totals.xTotal.den });
        if (totals.uTotal.num !== 0) nextArr.push({ id: symNextId++, kind: 'u', num: totals.uTotal.num, den: totals.uTotal.den });
        symState[side] = nextArr;
      });
      sfx.boom();
      const eqNow = getSymbolicEquationString();
      showToast("➕ Términos semejantes agrupados", true, 2200);
      renderSymbolicBoard();
      recordStep("Agrupamos términos semejantes", eqNow);
      return;
    }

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
  const cancelMirrorPairs = simplifyCurrentEquation;
  const simplifySymbolicBothSides = simplifyCurrentEquation;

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

  function getOpDialogElements(isSym) {
    return isSym ? {
      container: document.getElementById('sym-inline-op-box'),
      titleEl: document.getElementById('sym-inline-op-title'),
      symEl: document.getElementById('sym-inline-op-sym'),
      inputEl: document.getElementById('sym-inline-op-input'),
      presetsEl: document.getElementById('sym-inline-presets'),
      fbEl: document.getElementById('sym-inline-feedback'),
      prevEl: document.getElementById('sym-inline-preview'),
      show: el => el.classList.add('open'),
      hide: el => el.classList.remove('open')
    } : {
      container: document.getElementById('op-dialog-overlay'),
      titleEl: document.getElementById('op-dialog-title'),
      eqEl: document.getElementById('op-dialog-eq'),
      descEl: document.getElementById('op-dialog-desc'),
      symEl: document.getElementById('op-dialog-symbol'),
      inputEl: document.getElementById('op-dialog-input'),
      presetsEl: document.getElementById('op-dialog-presets'),
      fbEl: document.getElementById('op-dialog-feedback'),
      prevEl: document.getElementById('op-dialog-preview'),
      show: el => { el.style.display = 'flex'; },
      hide: el => { el.style.display = 'none'; }
    };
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

  function updateUnifiedOpLivePreview() {
    const isSym = currentMode === 'symbolic';
    const ui = getOpDialogElements(isSym);
    if (!ui.inputEl || !ui.prevEl) return;
    const scalar = parseUserScalar(ui.inputEl.value);
    if (!scalar || scalar.num === 0) {
      ui.prevEl.style.display = 'none';
      return;
    }
    const opSym = currentOpMode === 'div' ? '÷' : '×';
    if (isSym) {
      const transformPreview = terms => terms.map(t => {
        const cur = makeFrac(t.num, t.den);
        const res = currentOpMode === 'div' ? divFrac(cur, scalar) : mulFrac(cur, scalar);
        return { kind: t.kind, num: res.num, den: res.den };
      });
      const Lprev = formatSymbolicSideString(transformPreview(symState.left));
      const Rprev = formatSymbolicSideString(transformPreview(symState.right));
      ui.prevEl.textContent = "Vista previa (" + opSym + " " + formatFrac(scalar) + "):  " + Lprev + " = " + Rprev;
    } else {
      const L = getSideStats('left'), R = getSideStats('right');
      const nxL = currentOpMode === 'div' ? divFrac(L.xTotal, scalar) : mulFrac(L.xTotal, scalar);
      const nuL = currentOpMode === 'div' ? divFrac(L.uTotal, scalar) : mulFrac(L.uTotal, scalar);
      const nxR = currentOpMode === 'div' ? divFrac(R.xTotal, scalar) : mulFrac(R.xTotal, scalar);
      const nuR = currentOpMode === 'div' ? divFrac(R.uTotal, scalar) : mulFrac(R.uTotal, scalar);
      ui.prevEl.textContent = "Vista previa (" + opSym + " " + formatFrac(scalar) + "):  " + formatExpression(nxL, nuL) + " = " + formatExpression(nxR, nuR);
    }
    ui.prevEl.style.display = 'block';
    ui.fbEl.textContent = '';
  }

  function openUnifiedOperationDialog(mode) {
    const isSym = currentMode === 'symbolic';
    if (!isSym) {
      const L = getSideStats('left'), R = getSideStats('right');
      const isBalanced = Math.abs(fracToFloat(subFrac(R.totalMass, L.totalMass))) < 0.0001;
      if (!isBalanced) {
        showToast("⚠️ Equilibra primero ambos platillos antes de dividir o multiplicar");
        return;
      }
    }
    currentOpMode = mode;
    const ui = getOpDialogElements(isSym);
    if (!isSym && ui.eqEl) {
      const L = getSideStats('left'), R = getSideStats('right');
      ui.eqEl.textContent = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
    }
    ui.inputEl.value = '';
    ui.fbEl.textContent = '';
    if (ui.prevEl) { ui.prevEl.style.display = 'none'; ui.prevEl.textContent = ''; }

    ui.titleEl.textContent = mode === 'div' ? "➗ Dividir ambos lados" : "✖️ Multiplicar ambos lados";
    if (ui.descEl) {
      ui.descEl.textContent = mode === 'div'
        ? "Tú decides entre qué número dividir ambos platillos (ej. 2, 3, -1, -2):"
        : "Tú decides por qué número multiplicar ambos platillos (ej. 2, 3, -1):";
    }
    ui.symEl.textContent = mode === 'div' ? "÷" : "×";
    ui.inputEl.placeholder = "ej: 2";

    ui.presetsEl.innerHTML = '';
    let presetList = [-1, 2, 3, 4, 5];
    if (isSym && mode === 'mul') {
      const dens = [...symState.left, ...symState.right].map(t => t.den).filter(d => d > 1);
      const mcm = dens.length > 0 ? dens.reduce((a, b) => lcm(a, b), 1) : null;
      if (mcm && mcm > 1) presetList = [...new Set([mcm, -1, 2, 3, 4])];
    }
    presetList.forEach(num => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'op-preset-btn';
      b.textContent = (mode === 'div' ? '÷ ' : '× ') + num;
      b.addEventListener('click', () => {
        ui.inputEl.value = String(num);
        ui.fbEl.textContent = '';
        updateUnifiedOpLivePreview();
        ui.inputEl.focus();
      });
      ui.presetsEl.appendChild(b);
    });

    ui.show(ui.container);
    setTimeout(() => ui.inputEl.focus(), 60);
  }
  const openOperationDialog = openUnifiedOperationDialog;
  const openSymbolicInlineOp = openUnifiedOperationDialog;

  document.getElementById('op-dialog-input').addEventListener('input', updateUnifiedOpLivePreview);

  function confirmUnifiedOperation() {
    const isSym = currentMode === 'symbolic';
    const ui = getOpDialogElements(isSym);
    const scalar = parseUserScalar(ui.inputEl.value);
    if (!scalar || scalar.num === 0) {
      ui.fbEl.textContent = "⚠️ Escribe un número distinto de cero (ej. 2, -1, 3 o 1/2).";
      return;
    }

    const opSym = currentOpMode === 'div' ? '÷' : '×';
    const opWord = currentOpMode === 'div' ? 'Dividimos' : 'Multiplicamos';
    const stepMsg = opWord + " ambos lados (" + opSym + " " + formatFrac(scalar) + ")";

    if (isSym) {
      saveSymbolicUndo();
      movesMade++;
      const transformTerm = t => {
        const cur = makeFrac(t.num, t.den);
        const res = currentOpMode === 'div' ? divFrac(cur, scalar) : mulFrac(cur, scalar);
        return { id: t.id, kind: t.kind, num: res.num, den: res.den };
      };
      symState.left = symState.left.map(transformTerm);
      symState.right = symState.right.map(transformTerm);
      ui.hide(ui.container);
      sfx.flip();
      const eqNow = getSymbolicEquationString();
      showToast((currentOpMode === 'div' ? "➗ " : "✖️ ") + stepMsg, true, 2600);
      renderSymbolicBoard();
      recordStep(stepMsg, eqNow);
      return;
    }

    const L = getSideStats('left'), R = getSideStats('right');
    const absScalar = Math.abs(fracToFloat(scalar));
    if (absScalar > 15) {
      ui.fbEl.textContent = "⚠️ " + formatFrac(scalar) + " es demasiado grande: no cabrían tantas fichas en los platillos. " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }
    if (absScalar < 0.08 || scalar.den > 12) {
      ui.fbEl.textContent = "⚠️ " + formatFrac(scalar) + " es demasiado pequeño: crearía fracciones diminutas. " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }

    const testLX = currentOpMode === 'div' ? divFrac(L.xTotal, scalar) : mulFrac(L.xTotal, scalar);
    const testLU = currentOpMode === 'div' ? divFrac(L.uTotal, scalar) : mulFrac(L.uTotal, scalar);
    const testRX = currentOpMode === 'div' ? divFrac(R.xTotal, scalar) : mulFrac(R.xTotal, scalar);
    const testRU = currentOpMode === 'div' ? divFrac(R.uTotal, scalar) : mulFrac(R.uTotal, scalar);

    if ([testLX, testLU, testRX, testRU].some(f => Math.abs(fracToFloat(f)) > 20)) {
      ui.fbEl.textContent = "⚠️ El resultado tendría más de 20 piezas en un platillo y no cabría. " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }
    if ([testLX, testLU, testRX, testRU].some(f => f.den > 12)) {
      ui.fbEl.textContent = "⚠️ Esa operación genera fracciones con denominador mayor que 12 (demasiado pequeñas). " + getSmartOpSuggestion(L, R, currentOpMode);
      return;
    }

    saveUndoSnapshot();
    movesMade++;
    applyScalarToSideVisually('left', currentOpMode, scalar);
    applyScalarToSideVisually('right', currentOpMode, scalar);
    ui.hide(ui.container);

    sfx.flip();
    animateScalePulse(currentOpMode === 'div' ? '#34d399' : '#c084fc');
    renderAll();
    showToast((currentOpMode === 'div' ? "➗ " : "✖️ ") + stepMsg, true, 3200);
    recordStep(stepMsg);
  }
  const confirmOperationDialog = confirmUnifiedOperation;
  const applySymbolicInlineOp = confirmUnifiedOperation;

  function flipAllSigns() {
    const isSym = currentMode === 'symbolic';
    const targetState = isSym ? symState : state;
    if (targetState.left.length === 0 && targetState.right.length === 0) return;

    const applySignFlip = () => {
      targetState.left = targetState.left.map(it => ({ ...it, num: -it.num }));
      targetState.right = targetState.right.map(it => ({ ...it, num: -it.num }));
      if (isSym) {
        const eqNow = getSymbolicEquationString();
        showToast("🔄 Signos invertidos en toda la ecuación (× -1)", true, 2400);
        renderSymbolicBoard();
        recordStep("Cambio de signo global (× -1)", eqNow);
      } else {
        animateScalePulse('#fb7185');
        renderAll();
        const L = getSideStats('left'), R = getSideStats('right');
        const eqNow = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
        showToast("🔄 ¡Signos invertidos! (" + eqNow + ")", true, 2800);
        recordStep("Cambio de signo global (× -1)");
      }
    };

    if (isSym) {
      saveSymbolicUndo();
      movesMade++;
      sfx.flip();
      applySignFlip();
      return;
    }

    saveUndoSnapshot();
    movesMade++;
    const stage = document.getElementById('stage');
    stage.classList.remove('flipping-scale');
    void stage.offsetWidth;
    stage.classList.add('flipping-scale');
    sfx.flip();
    setTimeout(applySignFlip, 280);
  }
  const flipSymbolicAllSigns = flipAllSigns;

  function divideBothSides() { openUnifiedOperationDialog('div'); }
  function clearDenominators() { openUnifiedOperationDialog('mul'); }

  function syncSolvePromptBar(isIsolated = false, focusInput = false) {
    const bar = document.getElementById('solve-prompt-bar');
    const label = document.getElementById('solve-prompt-label');
    const prefix = document.getElementById('solve-prompt-prefix');
    const input = document.getElementById('solve-x-input');
    const submitBtn = document.getElementById('btn-submit-x');
    bar.style.display = 'flex';

    const isMobPrompt = window.innerWidth <= 900;
    if (prefix) {
      prefix.style.display = 'inline';
      prefix.textContent = 'x =';
    }
    input.style.width = isMobPrompt ? '86px' : '105px';
    input.placeholder = isMobPrompt ? '4 o 3/2' : 'ej: 4 o 3/2';
    if (submitBtn) {
      submitBtn.textContent = 'Comprobar ✓';
    }
    if (isIsolated) {
      bar.classList.add('isolated');
      label.style.color = '#a7f3d0';
      label.textContent = currentMode === 'symbolic'
        ? "✨ ¡Despejada! Pulsa Validar o escribe x:"
        : "🎯 ¡X aislada! Escribe su valor:";
    } else {
      bar.classList.remove('isolated');
      label.style.color = '#bae6fd';
      label.textContent = "🎯 ¿Cuánto vale x?";
    }

    if (focusInput && document.activeElement !== input) {
      setTimeout(() => input.focus(), 50);
    }
  }

  function triggerVictoryCelebration(solFrac) {
    if (alreadyScored) return;
    alreadyScored = true;
    clearInterval(timerIntervalId); clearTimeout(autoAdvanceTimeoutId);
    stopSurpriseRushMusic();
    hideFinalCountdown();
    const untimed = isUntimedLearningMode();
    const exactElapsedMs = Date.now() - equationStartTime;
    const elapsedSec = getElapsedSeconds();
    const wonSurprise = isSurpriseChallenge && exactElapsedMs <= 10500;
    const earnedXP = wonSurprise ? 100 : (untimed ? 60 : Math.max(10, 60 - elapsedSec));

    document.getElementById('solve-prompt-bar').style.display = 'none';
    profile.solved++; profile.streak++;

    document.getElementById('victory-kicker').textContent = wonSurprise
      ? "⚡ ¡Partida Sorpresa Superada! (+100 PTS)"
      : (untimed ? "¡Concepto Dominado!" : "¡Ecuación Equilibrada!");
    const stars = (untimed || wonSurprise) ? '⭐⭐⭐' : (earnedXP >= 40 ? '⭐⭐⭐' : (earnedXP >= 20 ? '⭐⭐' : '⭐'));
    document.getElementById('victory-stars').textContent = stars;
    document.getElementById('victory-sol').textContent = "x = " + formatFrac(solFrac);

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
    const isLastAcademy = currentMode === 'academy' && academyIndex === ACADEMY_LEVELS.length - 1;
    const isLastTrap = currentMode === 'traps' && trapIndex === TRAP_EQUATIONS.length - 1;
    const continueBtn = document.getElementById('btn-continue');
    if (continueBtn) {
      continueBtn.textContent = (isLastAcademy || isLastTrap) ? "Completar Modo 🏆" : "Siguiente Reto ➔";
    }
    addXP(earnedXP); sfx.win();
    const w = fxCanvas.width, h = fxCanvas.height, pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a78bfa'];
    spawnParticles(w * 0.3, h * 0.35, pal, 45, 9); spawnParticles(w * 0.7, h * 0.35, pal, 45, 9);
    setTimeout(() => { document.getElementById('notebook-panel').classList.remove('open'); document.getElementById('victory-overlay').style.display = 'flex'; }, 350);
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

  function checkUserSubmittedX() {
    let raw = (document.getElementById('solve-x-input').value || '').trim().replace(',', '.');

    // En Taller Simbólico, si ya está visualmente despejada (x = k o k = x), permite validar directamente aunque el campo esté vacío
    if (!raw && currentMode === 'symbolic') {
      const L = getSymbolicSideTotals('left');
      const R = getSymbolicSideTotals('right');
      const oneX = makeFrac(1, 1), zero = makeFrac(0, 1);
      if (eqFrac(L.xTotal, oneX) && eqFrac(L.uTotal, zero) && eqFrac(R.xTotal, zero) && symState.left.length === 1) {
        raw = formatFrac(R.uTotal);
        document.getElementById('solve-x-input').value = raw;
      } else if (eqFrac(R.xTotal, oneX) && eqFrac(R.uTotal, zero) && eqFrac(L.xTotal, zero) && symState.right.length === 1) {
        raw = formatFrac(L.uTotal);
        document.getElementById('solve-x-input').value = raw;
      }
    }

    if (!raw) {
      showToast("⚠️ Escribe un número o fracción (ej: 4, -2 o 3/2)");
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
      const eq = currentEquation;
      const leftEval = addFrac(mulFrac(eq.lx, userFrac), eq.lu);
      const rightEval = addFrac(mulFrac(eq.rx, userFrac), eq.ru);
      const leftValTxt = formatFrac(leftEval, false);
      const rightValTxt = formatFrac(rightEval, false);

      let sideDiagnosis = "";
      if (eq.rx.num === 0 && eq.lx.num !== 0) {
        sideDiagnosis = "Falla izquierda: da " + leftValTxt + " (debería dar " + rightValTxt + ")";
      } else if (eq.lx.num === 0 && eq.rx.num !== 0) {
        sideDiagnosis = "Falla derecha: da " + rightValTxt + " (debería dar " + leftValTxt + ")";
      } else {
        sideDiagnosis = "Izquierda = " + leftValTxt + " vs Derecha = " + rightValTxt;
      }

      showToast(
        "❌ Con x = " + formatFrac(userFrac) + " → " + sideDiagnosis + " (" + leftValTxt + " ≠ " + rightValTxt + ")",
        false,
        4000
      );
      const inp = document.getElementById('solve-x-input');
      inp.style.borderColor = '#fb7185';
      setTimeout(() => { inp.style.borderColor = '#34d399'; }, 900);
    }
  }

  function revealFullSolutionStepByStep() {
    if (!currentEquation || alreadyScored) return;
    alreadyScored = true;
    clearInterval(timerIntervalId);
    stopSurpriseRushMusic();
    hideFinalCountdown();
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

    stepHistory = [];
    recordStep("Ecuación original", formatExpression(lx, lu) + " = " + formatExpression(rx, ru));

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
        formatExpression(lx, lu) + " = " + formatExpression(rx, ru)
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
          formatExpression(lx, lu) + " = " + formatExpression(rx, ru)
        );
      }
      if (lu.num !== 0) {
        const movedUnit = formatFrac(negFrac(lu), true);
        ru = subFrac(ru, lu);
        lu = makeFrac(0, 1);
        recordStep(
          "Paso: Pasar las unidades al otro platillo (" + movedUnit + ")",
          formatExpression(lx, lu) + " = " + formatExpression(rx, ru)
        );
      }
      if (lx.num < 0) {
        lx = negFrac(lx);
        ru = negFrac(ru);
        recordStep(
          "Paso: Cambiar signos en ambos lados (× -1)",
          formatExpression(lx, lu) + " = " + formatExpression(rx, ru)
        );
      }
      if (!eqFrac(lx, makeFrac(1, 1))) {
        const divCoef = formatFrac(lx);
        ru = divFrac(ru, lx);
        lx = makeFrac(1, 1);
        recordStep(
          "Paso: Dividir ambos lados entre " + divCoef,
          "x = " + formatFrac(ru)
        );
      }
    } else {
      if (lx.num !== 0) {
        const movedTerm = formatXTerm(negFrac(lx), true);
        rx = subFrac(rx, lx);
        lx = makeFrac(0, 1);
        recordStep(
          "Paso: Pasar " + formatXTerm(makeFrac(eq.lx.num, eq.lx.den), true) + " al otro lado (" + movedTerm + ")",
          formatExpression(lx, lu) + " = " + formatExpression(rx, ru)
        );
      }
      if (ru.num !== 0) {
        const movedUnit = formatFrac(negFrac(ru), true);
        lu = subFrac(lu, ru);
        ru = makeFrac(0, 1);
        recordStep(
          "Paso: Pasar las unidades al otro platillo (" + movedUnit + ")",
          formatExpression(lx, lu) + " = " + formatExpression(rx, ru)
        );
      }
      if (rx.num < 0) {
        rx = negFrac(rx);
        lu = negFrac(lu);
        recordStep(
          "Paso: Cambiar signos en ambos lados (× -1)",
          formatExpression(lx, lu) + " = " + formatExpression(rx, ru)
        );
      }
      if (!eqFrac(rx, makeFrac(1, 1))) {
        const divCoef = formatFrac(rx);
        lu = divFrac(lu, rx);
        rx = makeFrac(1, 1);
        recordStep(
          "Paso: Dividir ambos lados entre " + divCoef,
          formatFrac(lu) + " = x"
        );
      }
    }

    if (currentMode === 'symbolic') {
      symState.left = [{ id: symNextId++, kind: 'x', num: 1, den: 1 }];
      symState.right = [{ id: symNextId++, kind: 'u', num: sol.num, den: sol.den }];
      renderSymbolicBoard();
    } else {
      state.left = [];
      state.right = [];
      pushFracBoxes(state.left, makeFrac(1, 1), 'x');
      pushFracBoxes(state.right, sol, 'u');
      renderAll();
    }
    recordVerificationSteps(sol);

    sfx.pop();
    showToast("🏳️ Solución completa revelada en el cuaderno (0 pts)", true, 3600);

    document.getElementById('victory-stars').textContent = '📖';
    document.getElementById('victory-kicker').textContent = "Solución Guiada (0 pts)";
    document.getElementById('victory-sol').textContent = "x = " + formatFrac(sol);
    const decEl = document.getElementById('victory-dec');
    if (sol.den > 1) {
      decEl.style.display = 'block';
      decEl.textContent = "Decimal equivalente: " + fracToFloat(sol).toFixed(3).replace(/\.?0+$/, '');
    } else {
      decEl.style.display = 'none';
    }
    document.getElementById('vic-stat1-lbl').textContent = "Tiempo:";
    document.getElementById('vic-time').textContent = elapsedSec + "s";
    document.getElementById('vic-stat2-lbl').textContent = "Movimientos:";
    document.getElementById('vic-moves').textContent = String(movesMade);
    document.getElementById('vic-stat3-lbl').textContent = "Puntuación:";
    document.getElementById('vic-xp').textContent = "0 pts";

    const isLastAcademy = currentMode === 'academy' && academyIndex === ACADEMY_LEVELS.length - 1;
    const isLastTrap = currentMode === 'traps' && trapIndex === TRAP_EQUATIONS.length - 1;
    const continueBtn = document.getElementById('btn-continue');
    if (continueBtn) {
      continueBtn.textContent = (isLastAcademy || isLastTrap) ? "Completar Modo 🏆" : "Siguiente Reto ➔";
    }
    if (window.innerWidth <= 900) {
      document.getElementById('notebook-panel').classList.add('open');
    }
    setTimeout(() => { document.getElementById('victory-overlay').style.display = 'flex'; }, 500);
  }

  function showSmartHint() {
    if (currentMode === 'symbolic') {
      const L = getSymbolicSideTotals('left');
      const R = getSymbolicSideTotals('right');
      const lHasDup = symState.left.filter(t => t.kind === 'x').length > 1 || symState.left.filter(t => t.kind === 'u').length > 1;
      const rHasDup = symState.right.filter(t => t.kind === 'x').length > 1 || symState.right.filter(t => t.kind === 'u').length > 1;
      if (lHasDup || rHasDup) {
        showToast("💡 Pulsa 'Agrupar términos semejantes' para sumar los términos iguales de cada lado.", true, 3200);
        return;
      }
      const dens = [...symState.left, ...symState.right].map(t => t.den).filter(d => d > 1);
      if (dens.length > 0) {
        const mcm = dens.reduce((a, b) => lcm(a, b), 1);
        showToast("💡 Hay denominadores: multiplica ambos lados por " + mcm + " para trabajar solo con enteros.", true, 3400);
        return;
      }
      if (L.xTotal.num !== 0 && R.xTotal.num !== 0) {
        showToast("💡 Arrastra o toca el término con x de un lado para reunir todas las x juntas.", true, 3200);
        return;
      }
      if (L.xTotal.num !== 0 && L.uTotal.num !== 0) {
        showToast("💡 Arrastra o toca el número " + formatFrac(L.uTotal, true) + " hacia la derecha (cambia de signo).", true, 3200);
        return;
      }
      if (R.xTotal.num !== 0 && R.uTotal.num !== 0) {
        showToast("💡 Arrastra o toca el número " + formatFrac(R.uTotal, true) + " hacia la izquierda (cambia de signo).", true, 3200);
        return;
      }
      const activeX = L.xTotal.num !== 0 ? L.xTotal : R.xTotal;
      if (activeX.num < 0 && activeX.den === 1 && Math.abs(activeX.num) === 1) {
        showToast("💡 Tienes -x: pulsa 'Cambiar signo (× -1)' para obtener x positiva.", true, 3200);
        return;
      }
      if (activeX.num !== 0 && !eqFrac(activeX, makeFrac(1, 1))) {
        showToast("💡 Divide ambos lados entre " + formatFrac(activeX) + " para despejar x.", true, 3200);
        return;
      }
      showToast("💡 ¡La x ya está despejada! Escribe su valor abajo y pulsa Comprobar.", true, 3200);
      syncSolvePromptBar(true, true);
      return;
    }

    document.querySelectorAll('.hint-glow').forEach(el => el.classList.remove('hint-glow'));
    const L = getSideStats('left'), R = getSideStats('right');
    const isBalanced = Math.abs(fracToFloat(subFrac(R.totalMass, L.totalMass))) < 0.0001;

    if (!isBalanced) {
      showToast("💡 La balanza está inclinada: pulsa Deshacer o equilibra ambos platillos.");
      return;
    }

    if (hasMirrorPairs()) {
      showToast("💡 Hay piezas idénticas en ambos lados: pulsa '⚡ Simplificar'");
      return;
    }

    const totalDens = [...state.left, ...state.right].map(i => i.den).filter(d => d > 1);
    if (totalDens.length > 0 && (L.xTotal.den > 1 || R.xTotal.den > 1)) {
      const mcm = totalDens.reduce((acc, d) => lcm(acc, d), 1);
      showToast("💡 Hay fracciones de x: pulsa '✖️ Multiplicar' y usa × " + mcm + " para quitar denominadores");
      return;
    }

    let targetBox = null;
    if (L.xTotal.num !== 0 && R.xTotal.num !== 0) {
      const side = Math.abs(fracToFloat(L.xTotal)) <= Math.abs(fracToFloat(R.xTotal)) ? 'left' : 'right';
      targetBox = state[side].find(i => i.kind === 'x');
      showToast("💡 Arrastra la pieza 'x' iluminada al otro lado para juntar las incógnitas");
    } else if (L.xTotal.num !== 0 && L.uTotal.num !== 0) {
      targetBox = state.left.find(i => i.kind === 'u');
      showToast("💡 Pasa el número iluminado al otro lado (cambiará de pesa ↔ globo)");
    } else if (R.xTotal.num !== 0 && R.uTotal.num !== 0) {
      targetBox = state.right.find(i => i.kind === 'u');
      showToast("💡 Pasa el número iluminado al otro lado (cambiará de pesa ↔ globo)");
    } else if (L.xTotal.num < 0 || R.xTotal.num < 0) {
      const side = L.xTotal.num < 0 ? 'left' : 'right';
      targetBox = state[side].find(i => i.kind === 'x' && i.num < 0);
      showToast("💡 Arrastra el globo '-x' al otro platillo (o pulsa '± Signos' / 'Dividir entre -1')");
    } else {
      const activeX = L.xTotal.num !== 0 ? L.xTotal : R.xTotal;
      if (!eqFrac(activeX, makeFrac(1, 1))) {
        showToast("💡 Pulsa '➗ Dividir' y divide ambos platillos entre " + formatFrac(activeX) + " para dejar una sola x");
        return;
      }
      showToast("💡 ¡Ya tienes la x despejada! Escribe su valor en la barra inferior y pulsa Comprobar");
      syncSolvePromptBar(true, true);
      return;
    }

    if (targetBox) {
      const el = document.querySelector('.box[data-id="' + targetBox.id + '"]');
      if (el) el.classList.add('hint-glow');
    }
  }

  document.getElementById('btn-mirror').addEventListener('click', cancelMirrorPairs);
  document.getElementById('btn-flip-all').addEventListener('click', flipAllSigns);
  document.getElementById('btn-divide').addEventListener('click', divideBothSides);
  document.getElementById('btn-mult').addEventListener('click', clearDenominators);
  document.getElementById('btn-hint').addEventListener('click', showSmartHint);
  document.getElementById('btn-solution').addEventListener('click', revealFullSolutionStepByStep);
  document.getElementById('btn-close-op-dialog').addEventListener('click', () => {
    document.getElementById('op-dialog-overlay').style.display = 'none';
  });
  document.getElementById('btn-confirm-op').addEventListener('click', confirmOperationDialog);
  document.getElementById('op-dialog-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); confirmOperationDialog(); }
  });
  document.getElementById('btn-submit-x').addEventListener('click', checkUserSubmittedX);
  document.getElementById('solve-x-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') {
      e.preventDefault();
      e.stopPropagation();
      if (alreadyScored) {
        const levelUpOverlay = document.getElementById('levelup-overlay');
        const modeCompOverlay = document.getElementById('mode-completed-overlay');
        const vicOverlay = document.getElementById('victory-overlay');
        if (levelUpOverlay && levelUpOverlay.classList.contains('show')) {
          levelUpOverlay.classList.remove('show');
        } else if (modeCompOverlay && modeCompOverlay.classList.contains('show')) {
          restartCompletedMode(currentMode === 'traps' ? 'traps' : 'academy');
        } else if (vicOverlay && vicOverlay.style.display === 'flex') {
          loadNextEquation();
        }
        return;
      }
      checkUserSubmittedX();
    }
  });

  window.addEventListener('keydown', e => {
    if (e.key === 'Enter') {
      const levelUpOverlay = document.getElementById('levelup-overlay');
      const modeCompOverlay = document.getElementById('mode-completed-overlay');
      const vicOverlay = document.getElementById('victory-overlay');
      if (levelUpOverlay && levelUpOverlay.classList.contains('show')) {
        e.preventDefault();
        levelUpOverlay.classList.remove('show');
        return;
      }
      if (modeCompOverlay && modeCompOverlay.classList.contains('show')) {
        e.preventDefault();
        restartCompletedMode(currentMode === 'traps' ? 'traps' : 'academy');
        return;
      }
      if (alreadyScored && vicOverlay && vicOverlay.style.display === 'flex') {
        e.preventDefault();
        loadNextEquation();
        return;
      }
    }
    if (e.target.tagName === 'INPUT') return;
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); undoLastAction(); }
    else if (e.key.toLowerCase() === 's') simplifyCurrentEquation();
    else if (e.key.toLowerCase() === 'i') flipAllSigns();
    else if (e.key.toLowerCase() === 'd') divideBothSides();
    else if (e.key.toLowerCase() === 'm') clearDenominators();
    else if (e.key.toLowerCase() === 'h') showSmartHint();
    else if (e.key.toLowerCase() === 'r') resetCurrentEquation();
    else if (currentMode === 'symbolic') {
      if (e.key.toLowerCase() === 'x') {
        const termX = symState.right.find(t => t.kind === 'x') || symState.left.find(t => t.kind === 'x');
        if (termX) moveSymbolicTermToOtherSide(termX.id);
      } else if (e.key.toLowerCase() === 'u') {
        const termU = symState.left.find(t => t.kind === 'u') || symState.right.find(t => t.kind === 'u');
        if (termU) moveSymbolicTermToOtherSide(termU.id);
      }
    }
  });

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

  function formatXTerm(xFrac, showPlus = false) {
    const f = makeFrac(xFrac.num, xFrac.den);
    if (f.num === 0) return "";
    const sign = f.num < 0 ? "-" : (showPlus ? "+" : "");
    const absN = Math.abs(f.num);
    if (f.den === 1) {
      return sign + (absN === 1 ? "x" : absN + "x");
    }
    return sign + "(" + absN + "/" + f.den + ")x";
  }

  function formatExpression(xTotal, uTotal) {
    const xf = makeFrac(xTotal.num, xTotal.den);
    const uf = makeFrac(uTotal.num, uTotal.den);
    const parts = [];
    if (xf.num !== 0) {
      parts.push(formatXTerm(xf, false));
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

  // =========================================================================
  // MODO TALLER SIMBÓLICO (SIN BALANZA — TRANSPOSICIÓN Y DESPEJE DIRECTO)
  // =========================================================================
  let symState = { left: [], right: [] };
  let symUndoStack = [];
  let symNextId = 1;
  let symbolicDifficulty = 1;
  let symDrag = null;

  function buildSymbolicCandidateByDiff(diff, randInt) {
    let x_val, lx, lu, rx, ru;
    if (diff === 1) {
      x_val = makeFrac(randInt(-8, 9) || 3, 1);
      lx = makeFrac(randInt(2, 5), 1);
      rx = makeFrac(0, 1);
      lu = makeFrac(randInt(-9, 9) || 2, 1);
      ru = addFrac(mulFrac(lx, x_val), lu);
    } else if (diff === 2) {
      x_val = makeFrac(randInt(-7, 8) || 4, 1);
      lx = makeFrac(randInt(2, 6), 1);
      rx = makeFrac(randInt(1, 5), 1);
      if (eqFrac(lx, rx)) lx = addFrac(lx, makeFrac(1, 1));
      lu = makeFrac(randInt(-8, 8) || -3, 1);
      ru = addFrac(mulFrac(subFrac(lx, rx), x_val), lu);
    } else if (diff === 3) {
      const den = [2, 3, 4, 5][randInt(0, 3)];
      x_val = makeFrac(randInt(-9, 10) || 2, den);
      const cDen = [2, 3][randInt(0, 1)];
      lx = makeFrac(randInt(1, 5), cDen);
      rx = makeFrac(randInt(-2, 2), cDen);
      if (eqFrac(lx, rx)) lx = addFrac(lx, makeFrac(1, cDen));
      lu = makeFrac(randInt(-5, 5), Math.random() < 0.6 ? 2 : 1);
      ru = addFrac(mulFrac(subFrac(lx, rx), x_val), lu);
    } else {
      const trapTemplates = [
        () => {
          const xv = makeFrac(randInt(-6, -2), 1);
          const a = makeFrac(-randInt(2, 5), 1);
          const b = makeFrac(randInt(1, 7), 1);
          return { x_val: xv, lx: a, lu: b, rx: makeFrac(0, 1), ru: addFrac(mulFrac(a, xv), b) };
        },
        () => {
          const xv = makeFrac(randInt(2, 7), 1);
          const a = makeFrac(randInt(2, 5), 1);
          const b = makeFrac(randInt(-6, -1), 1);
          return { x_val: xv, lx: makeFrac(0, 1), lu: addFrac(mulFrac(a, xv), b), rx: a, ru: b };
        },
        () => {
          const xv = makeFrac(randInt(-6, 6) || 2, 1);
          const a = makeFrac(-randInt(2, 4), 1);
          const c = makeFrac(randInt(1, 4), 1);
          const b = makeFrac(randInt(-5, 5), 1);
          return { x_val: xv, lx: a, lu: b, rx: c, ru: addFrac(mulFrac(subFrac(a, c), xv), b) };
        },
        () => {
          const xv = makeFrac(randInt(-8, 8) || -3, 1);
          const b = makeFrac(randInt(2, 9), 1);
          return { x_val: xv, lx: makeFrac(-1, 1), lu: b, rx: makeFrac(0, 1), ru: addFrac(mulFrac(makeFrac(-1, 1), xv), b) };
        }
      ];
      const built = trapTemplates[randInt(0, trapTemplates.length - 1)]();
      if (!built || !isValidUniqueSolvableEquation(built)) return null;
      if (Math.abs(fracToFloat(built.lu)) > 16 || Math.abs(fracToFloat(built.ru)) > 16) return null;
      return built;
    }
    if (Math.abs(fracToFloat(ru)) > 15 || ru.den > 6) return null;
    const candidate = { x_val, lx, lu, rx, ru };
    return isValidUniqueSolvableEquation(candidate) ? candidate : null;
  }

  function generateSymbolicEquationByDiff(diff) {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    const bucketKey = 'symbolic_diff_' + diff;
    const minReq = 2;
    const maxReq = diff === 1 ? 2 : (diff === 2 ? 3 : 4);

    for (const strictSol of [true, false]) {
      if (!strictSol) getBucketSets(bucketKey).solSet.clear();
      let attempts = 0;
      while (attempts < 850) {
        attempts++;
        const candidate = buildSymbolicCandidateByDiff(diff, randInt);
        if (candidate && isValidUniqueSolvableEquation(candidate)) {
          const minSteps = estimateMinimumAlgebraSteps(candidate);
          if (minSteps < minReq || minSteps > maxReq) continue;
          if (!isEquationOrSolutionRepeated(candidate, strictSol, bucketKey)) {
            return candidate;
          }
        }
      }
    }
    return { x_val: makeFrac(4), lx: makeFrac(3), lu: makeFrac(-2), rx: makeFrac(1), ru: makeFrac(6) };
  }

  function decomposeFracToSymbolicTerms(frac, kind) {
    const f = makeFrac(frac.num, frac.den);
    if (f.num === 0) return [];
    return [{ id: symNextId++, kind, num: f.num, den: f.den }];
  }

  function formatSymbolicTermChip(term, isFirstOnSide) {
    const f = makeFrac(term.num, term.den);
    const isNeg = f.num < 0;
    const absF = makeFrac(Math.abs(f.num), f.den);
    let body = "";
    if (term.kind === 'x') {
      if (absF.den === 1) body = absF.num === 1 ? "x" : absF.num + "x";
      else body = "(" + absF.num + "/" + absF.den + ")x";
    } else {
      body = formatFrac(absF, false);
    }
    if (isFirstOnSide) {
      return isNeg ? "-" + body : body;
    }
    return isNeg ? "- " + body : "+ " + body;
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

  function formatSymbolicSideString(termsArr) {
    if (!termsArr || termsArr.length === 0) return "0";
    return termsArr.map((t, idx) => formatSymbolicTermChip(t, idx === 0)).join(" ");
  }

  function getSymbolicEquationString() {
    return formatSymbolicSideString(symState.left) + " = " + formatSymbolicSideString(symState.right);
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
    renderSymbolicBoard();
    renderHistory();
    sfx.pop();
  }

  function applySymbolicEquation(eq) {
    if (!isValidUniqueSolvableEquation(eq)) {
      eq = { x_val: makeFrac(3), lx: makeFrac(2), lu: makeFrac(1), rx: makeFrac(0), ru: makeFrac(7) };
    }
    setBoardModeVisibility(true);
    currentEquation = eq;
    markEquationUsed(eq);
    alreadyScored = false;
    state.xValue = makeFrac(eq.x_val.num, eq.x_val.den);
    symState.left = [];
    symState.right = [];
    symUndoStack = [];
    stepHistory = [];
    movesMade = 0;
    symNextId = 1;

    symState.left.push(...decomposeFracToSymbolicTerms(eq.lx, 'x'));
    symState.left.push(...decomposeFracToSymbolicTerms(eq.lu, 'u'));
    symState.right.push(...decomposeFracToSymbolicTerms(eq.rx, 'x'));
    symState.right.push(...decomposeFracToSymbolicTerms(eq.ru, 'u'));

    document.getElementById('btn-undo').disabled = true;
    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('solve-x-input').value = '';
    document.getElementById('sym-inline-op-box').classList.remove('open');
    syncSolvePromptBar(false, false);

    startEquationTimer();
    updateProfileHUD();
    renderSymbolicBoard();
    recordStep("Ecuación simbólica inicial", getSymbolicEquationString());
  }

  function loadNextSymbolicEquation() {
    const eq = generateSymbolicEquationByDiff(symbolicDifficulty);
    applySymbolicEquation(eq);
  }

  function renderSymbolicBoard() {
    ['left', 'right'].forEach(side => {
      const zone = document.getElementById(side === 'left' ? 'sym-left-zone' : 'sym-right-zone');
      zone.innerHTML = '';
      const arr = symState[side];
      if (arr.length === 0) {
        const zChip = document.createElement('div');
        zChip.className = 'sym-term-chip term-zero';
        zChip.textContent = '0';
        zone.appendChild(zChip);
        return;
      }
      arr.forEach((term, idx) => {
        const chip = document.createElement('div');
        chip.className = 'sym-term-chip ' + (term.kind === 'x' ? 'term-x' : 'term-u');
        chip.dataset.termId = String(term.id);
        chip.dataset.side = side;

        const txtSpan = document.createElement('span');
        txtSpan.textContent = formatSymbolicTermChip(term, idx === 0);
        chip.appendChild(txtSpan);

        const arrow = document.createElement('span');
        arrow.className = 'sym-move-arrow';
        arrow.textContent = side === 'left' ? '➔' : '⬅';
        chip.appendChild(arrow);

        attachSymbolicChipDrag(chip, term, side);
        zone.appendChild(chip);
      });
    });

    const L = getSymbolicSideTotals('left');
    const R = getSymbolicSideTotals('right');

    const fracBar = document.getElementById('sym-frac-breakdown');
    const fracDetail = document.getElementById('sym-frac-detail');
    const mcmBtn = document.getElementById('sym-btn-apply-mcm');
    const dens = [...symState.left, ...symState.right].map(t => t.den).filter(d => d > 1);
    if (dens.length > 0 && fracBar && fracDetail && mcmBtn) {
      const uniqueDens = [...new Set(dens)];
      const mcm = uniqueDens.reduce((a, b) => lcm(a, b), 1);
      fracDetail.textContent = "🧩 Denominadores: " + uniqueDens.join(", ") + " · MCM = " + mcm;
      mcmBtn.textContent = "✖️ Multiplicar × " + mcm;
      mcmBtn.dataset.mcm = String(mcm);
      fracBar.classList.add('visible');
    } else if (fracBar) {
      fracBar.classList.remove('visible');
    }

    const oneX = makeFrac(1, 1);
    const zero = makeFrac(0, 1);
    const leftIsX = eqFrac(L.xTotal, oneX) && eqFrac(L.uTotal, zero) && eqFrac(R.xTotal, zero) && symState.left.length === 1;
    const rightIsX = eqFrac(R.xTotal, oneX) && eqFrac(R.uTotal, zero) && eqFrac(L.xTotal, zero) && symState.right.length === 1;
    const isolated = leftIsX || rightIsX;
    if (!alreadyScored) {
      syncSolvePromptBar(isolated, isolated);
      if (isolated) {
        const deducedVal = leftIsX ? R.uTotal : L.uTotal;
        const inp = document.getElementById('solve-x-input');
        if (inp && !inp.value.trim()) {
          inp.placeholder = formatFrac(deducedVal);
        }
        const submitBtn = document.getElementById('btn-submit-x');
        if (submitBtn) {
          submitBtn.textContent = "Validar x = " + formatFrac(deducedVal) + " ✓";
        }
      } else {
        const submitBtn = document.getElementById('btn-submit-x');
        if (submitBtn) {
          submitBtn.textContent = "Comprobar ✓";
        }
      }
    }
  }

  function moveSymbolicTermToOtherSide(termId) {
    let fromSide = null;
    let term = null;
    for (const s of ['left', 'right']) {
      const found = symState[s].find(t => t.id === termId);
      if (found) { fromSide = s; term = found; break; }
    }
    if (!fromSide || !term) return;

    const toSide = fromSide === 'left' ? 'right' : 'left';
    saveSymbolicUndo();
    movesMade++;

    const origLabel = formatSymbolicTermChip(term, true);
    const flippedTerm = { id: term.id, kind: term.kind, num: -term.num, den: term.den };
    const newLabel = formatSymbolicTermChip(flippedTerm, true);

    symState[fromSide] = symState[fromSide].filter(t => t.id !== termId);
    symState[toSide].push(flippedTerm);

    sfx.flip();
    const eqNow = getSymbolicEquationString();
    showToast("⚡ " + origLabel + " cruza '=' y pasa como " + newLabel, false, 2200);
    renderSymbolicBoard();
    recordStep("Cruza '=': " + origLabel + " → " + newLabel, eqNow);
  }

  function attachSymbolicChipDrag(chipEl, term, side) {
    chipEl.addEventListener('pointerdown', e => {
      if (e.pointerType === 'mouse' && e.button !== 0) return;
      e.preventDefault();
      const ghost = document.getElementById('sym-ghost-pill');
      const startX = e.clientX;
      const startY = e.clientY;
      let moved = false;

      symDrag = { term, side, startX, startY, chipEl };
      chipEl.style.opacity = '0.35';
      ghost.textContent = formatSymbolicTermChip(term, true);
      ghost.classList.remove('flipped');
      ghost.style.left = startX + 'px';
      ghost.style.top = startY + 'px';
      ghost.style.display = 'block';

      const onMove = ev => {
        if (!symDrag) return;
        const dx = ev.clientX - startX;
        const dy = ev.clientY - startY;
        if (Math.hypot(dx, dy) > 8) moved = true;
        ghost.style.left = ev.clientX + 'px';
        ghost.style.top = ev.clientY + 'px';

        const stageRect = document.getElementById('sym-equation-stage').getBoundingClientRect();
        const midX = stageRect.left + stageRect.width / 2;
        const crossed = (side === 'left' && ev.clientX > midX) || (side === 'right' && ev.clientX < midX);
        const targetZone = document.getElementById(side === 'left' ? 'sym-right-zone' : 'sym-left-zone');
        targetZone.classList.toggle('drop-target', crossed);

        document.querySelectorAll('.sym-term-chip.merging-glow').forEach(c => c.classList.remove('merging-glow'));
        const sameZone = document.getElementById(side === 'left' ? 'sym-left-zone' : 'sym-right-zone');
        sameZone.querySelectorAll('.sym-term-chip').forEach(otherChip => {
          const oid = parseInt(otherChip.dataset.termId, 10);
          if (!oid || oid === term.id) return;
          const oTerm = symState[side].find(t => t.id === oid);
          if (!oTerm || oTerm.kind !== term.kind) return;
          const r = otherChip.getBoundingClientRect();
          if (ev.clientX >= r.left - 8 && ev.clientX <= r.right + 8 && ev.clientY >= r.top - 8 && ev.clientY <= r.bottom + 8) {
            otherChip.classList.add('merging-glow');
          }
        });

        if (crossed) {
          const flipped = { kind: term.kind, num: -term.num, den: term.den };
          ghost.textContent = formatSymbolicTermChip(term, true) + "  ➔  " + formatSymbolicTermChip(flipped, true);
          ghost.classList.add('flipped');
        } else {
          ghost.textContent = formatSymbolicTermChip(term, true);
          ghost.classList.remove('flipped');
        }
      };

      const onUp = ev => {
        window.removeEventListener('pointermove', onMove);
        window.removeEventListener('pointerup', onUp);
        if (!symDrag) return;
        ghost.style.display = 'none';
        chipEl.style.opacity = '1';
        document.getElementById('sym-left-zone').classList.remove('drop-target');
        document.getElementById('sym-right-zone').classList.remove('drop-target');
        document.querySelectorAll('.sym-term-chip.merging-glow').forEach(c => c.classList.remove('merging-glow'));

        const stageRect = document.getElementById('sym-equation-stage').getBoundingClientRect();
        const midX = stageRect.left + stageRect.width / 2;
        const crossed = (side === 'left' && ev.clientX > midX) || (side === 'right' && ev.clientX < midX);

        let mergedOnSameSide = false;
        if (moved && !crossed) {
          const sameZone = document.getElementById(side === 'left' ? 'sym-left-zone' : 'sym-right-zone');
          sameZone.querySelectorAll('.sym-term-chip').forEach(otherChip => {
            if (mergedOnSameSide) return;
            const oid = parseInt(otherChip.dataset.termId, 10);
            if (!oid || oid === term.id) return;
            const oTerm = symState[side].find(t => t.id === oid);
            if (!oTerm || oTerm.kind !== term.kind) return;
            const r = otherChip.getBoundingClientRect();
            if (ev.clientX >= r.left - 8 && ev.clientX <= r.right + 8 && ev.clientY >= r.top - 8 && ev.clientY <= r.bottom + 8) {
              mergedOnSameSide = true;
              saveSymbolicUndo();
              movesMade++;
              const sumF = addFrac(makeFrac(term.num, term.den), makeFrac(oTerm.num, oTerm.den));
              const t1Txt = formatSymbolicTermChip(term, true);
              const t2Txt = formatSymbolicTermChip(oTerm, true);
              symState[side] = symState[side].filter(t => t.id !== term.id && t.id !== oTerm.id);
              if (sumF.num !== 0) {
                symState[side].push({ id: symNextId++, kind: term.kind, num: sumF.num, den: sumF.den });
              }
              sfx.boom();
              const resTxt = sumF.num === 0 ? "0" : formatSymbolicTermChip({ kind: term.kind, num: sumF.num, den: sumF.den }, true);
              showToast("➕ Agrupado: " + t1Txt + " y " + t2Txt + " → " + resTxt, false, 2000);
              renderSymbolicBoard();
              recordStep("Agrupamos " + t1Txt + " y " + t2Txt + " → " + resTxt, getSymbolicEquationString());
            }
          });
        }

        symDrag = null;
        if (!mergedOnSameSide && (!moved || crossed)) {
          moveSymbolicTermToOtherSide(term.id);
        }
      };

      window.addEventListener('pointermove', onMove, { passive: false });
      window.addEventListener('pointerup', onUp);
    });
  }

  document.querySelectorAll('.sym-lvl-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.sym-lvl-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      symbolicDifficulty = parseInt(btn.dataset.symlvl, 10) || 1;
      loadNextSymbolicEquation();
    });
  });

  document.getElementById('sym-btn-simplify').addEventListener('click', simplifySymbolicBothSides);
  document.getElementById('sym-btn-sign').addEventListener('click', flipSymbolicAllSigns);
  document.getElementById('sym-btn-div').addEventListener('click', () => openSymbolicInlineOp('div'));
  document.getElementById('sym-btn-mul').addEventListener('click', () => openSymbolicInlineOp('mul'));
  document.getElementById('sym-btn-apply-mcm').addEventListener('click', () => {
    const mcmVal = parseInt(document.getElementById('sym-btn-apply-mcm').dataset.mcm, 10);
    if (!mcmVal || mcmVal <= 1) return;
    currentOpMode = 'mul';
    document.getElementById('sym-inline-op-input').value = String(mcmVal);
    applySymbolicInlineOp();
  });
  document.getElementById('sym-inline-op-apply').addEventListener('click', applySymbolicInlineOp);
  document.getElementById('sym-inline-op-cancel').addEventListener('click', () => {
    document.getElementById('sym-inline-op-box').classList.remove('open');
  });
  document.getElementById('sym-inline-op-input').addEventListener('input', updateUnifiedOpLivePreview);
  document.getElementById('sym-inline-op-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); applySymbolicInlineOp(); }
  });

  function applyProportionalDimensions(el, item) {
    const isMobile = window.innerWidth <= 900;
    const fVal = Math.abs(item.num / item.den);
    if (Math.abs(fVal - 1) < 0.0001) return;

    // Proporcionalidad directa para las fichas rectangulares (+x y +u): ej. (3/2)x = 1.5x el ancho de x; +3/2 = 1.5x la altura de +1
    const linRatio = Math.max(0.28, Math.min(3.2, fVal));

    if (item.kind === 'x') {
      if (item.num > 0) {
        const baseW = isMobile ? 56 : 76;
        const baseH = isMobile ? 38 : 48;
        const w = Math.max(isMobile ? 22 : 28, Math.round(baseW * linRatio));
        el.style.width = w + 'px';
        el.style.height = baseH + 'px';
        if (linRatio < 0.65) {
          el.style.fontSize = isMobile ? '0.64rem' : '0.78rem';
        } else if (linRatio > 1.35) {
          el.style.fontSize = isMobile ? '1.15rem' : '1.45rem';
        } else {
          el.style.fontSize = isMobile ? '0.88rem' : '1.08rem';
        }
      } else {
        // Globo -x: área proporcional a su valor (radio ~ sqrt(fVal)), ej. -(3/2)x = 1.5x área que -x
        const areaRatio = Math.max(0.32, Math.min(2.6, fVal));
        const scale = Math.sqrt(areaRatio);
        const baseW = isMobile ? 48 : 66;
        const baseH = isMobile ? 50 : 68;
        const w = Math.max(isMobile ? 28 : 38, Math.round(baseW * scale));
        const h = Math.max(isMobile ? 30 : 40, Math.round(baseH * scale));
        el.style.width = w + 'px';
        el.style.height = h + 'px';
        if (scale < 0.8) {
          el.style.fontSize = isMobile ? '0.66rem' : '0.82rem';
        } else if (scale > 1.15) {
          el.style.fontSize = isMobile ? '1.12rem' : '1.42rem';
        } else {
          el.style.fontSize = isMobile ? '0.86rem' : '1.05rem';
        }
      }
    } else {
      if (item.num > 0) {
        // Pesa +u: altura proporcional a su valor (ej. +3/2 = 1.5x altura de +1; +1/2 = 0.5x altura de +1)
        const baseW = isMobile ? 34 : 44;
        const baseH = isMobile ? 34 : 44;
        const h = Math.max(isMobile ? 14 : 18, Math.round(baseH * linRatio));
        el.style.width = baseW + 'px';
        el.style.height = h + 'px';
        if (linRatio < 0.65) {
          el.style.fontSize = isMobile ? '0.58rem' : '0.72rem';
        } else if (linRatio > 1.35) {
          el.style.fontSize = isMobile ? '0.94rem' : '1.15rem';
        } else {
          el.style.fontSize = isMobile ? '0.74rem' : '0.88rem';
        }
      } else {
        // Globo -u: área proporcional a su valor (ej. -3/2 = 1.5x área de -1; -1/2 = 0.5x área de -1)
        const areaRatio = Math.max(0.32, Math.min(2.6, fVal));
        const scale = Math.sqrt(areaRatio);
        const baseW = isMobile ? 34 : 44;
        const baseH = isMobile ? 37 : 48;
        const w = Math.max(isMobile ? 22 : 26, Math.round(baseW * scale));
        const h = Math.max(isMobile ? 24 : 29, Math.round(baseH * scale));
        el.style.width = w + 'px';
        el.style.height = h + 'px';
        if (scale < 0.8) {
          el.style.fontSize = isMobile ? '0.54rem' : '0.66rem';
        } else if (scale > 1.15) {
          el.style.fontSize = isMobile ? '0.86rem' : '1.05rem';
        } else {
          el.style.fontSize = isMobile ? '0.68rem' : '0.82rem';
        }
      }
    }
  }
  function renderAll() {
    if (currentMode === 'symbolic') {
      renderSymbolicBoard();
      return;
    }
    updateProfileHUD();
    ['left', 'right'].forEach(side => {
      const balloonsContainer = document.getElementById('pan-' + side + '-balloons');
      const weightsContainer = document.getElementById('pan-' + side + '-weights');
      balloonsContainer.innerHTML = '';
      weightsContainer.innerHTML = '';

      const sorted = [...state[side]].sort((a, b) => {
        if (a.kind !== b.kind) return a.kind === 'x' ? -1 : 1;
        return a.den - b.den;
      });

      sorted.forEach(item => {
        const el = document.createElement('div');
        el.className = 'box ' + getItemClass(item);
        el.dataset.id = item.id;
        el.textContent = getItemText(item);
        applyProportionalDimensions(el, item);
        el.addEventListener('pointerdown', e => startPointerDrag(e, item, side));
        el.addEventListener('contextmenu', e => {
          e.preventDefault();
          splitCompositeItemIntoUnits(item, side);
        });
        if (isBalloon(item)) balloonsContainer.appendChild(el);
        else weightsContainer.appendChild(el);
      });
    });

    const L = getSideStats('left'), R = getSideStats('right');
    if (!explicitEqTimer) {
      document.getElementById('eq-left').textContent = formatExpression(L.xTotal, L.uTotal);
      document.getElementById('eq-right').textContent = formatExpression(R.xTotal, R.uTotal);
    }

    const diff = fracToFloat(subFrac(R.totalMass, L.totalMass));
    const isBalanced = Math.abs(diff) < 0.0001;
    const eqSign = document.getElementById('eq-sign'), pivotCore = document.getElementById('pivot-core'), beamNeedle = document.getElementById('beam-needle');
    targetAngle = isBalanced ? 0 : Math.max(-20, Math.min(20, diff * 2.5));
    wakePhysicsLoop();

    if (isBalanced) {
      eqSign.textContent = '='; eqSign.className = 'eq-operator op-eq';
      pivotCore.setAttribute('fill', '#38bdf8'); beamNeedle.setAttribute('fill', '#38bdf8');
    } else {
      eqSign.textContent = diff > 0 ? '<' : '>'; eqSign.className = 'eq-operator op-neq';
      pivotCore.setAttribute('fill', '#fb7185'); beamNeedle.setAttribute('fill', '#fb7185');
    }

    const oneX = makeFrac(1, 1);
    const zero = makeFrac(0, 1);
    const leftSolved = isBalanced && eqFrac(L.xTotal, oneX) && eqFrac(L.uTotal, zero) && eqFrac(R.xTotal, zero) && state.left.length === 1;
    const rightSolved = isBalanced && eqFrac(R.xTotal, oneX) && eqFrac(R.uTotal, zero) && eqFrac(L.xTotal, zero) && state.right.length === 1;

    if (!alreadyScored) {
      const isIsolated = leftSolved || rightSolved;
      syncSolvePromptBar(isIsolated, isIsolated);
    }
  }

  let physicsLoopRunning = false;
  let lastStageW = 0, lastStageH = 0;

  function wakePhysicsLoop() {
    if (!physicsLoopRunning) {
      physicsLoopRunning = true;
      requestAnimationFrame(updatePhysics);
    }
  }

  function updatePhysics() {
    if (currentMode === 'symbolic') {
      physicsLoopRunning = false;
      return;
    }

    const stage = document.getElementById('stage');
    const w = stage.clientWidth;
    const h = stage.clientHeight;
    if (w <= 0 || h <= 0) {
      physicsLoopRunning = false;
      return;
    }

    if (fxCanvas.width !== w || fxCanvas.height !== h) {
      fxCanvas.width = w;
      fxCanvas.height = h;
    }

    const force = (targetAngle - currentAngle) * 0.095;
    angularVelocity = (angularVelocity + force) * 0.80;
    currentAngle += angularVelocity;

    const sizeChanged = (w !== lastStageW || h !== lastStageH);
    const isMoving = Math.abs(targetAngle - currentAngle) > 0.015 || Math.abs(angularVelocity) > 0.015;
    const hasFx = particles.length > 0;

    if (sizeChanged || isMoving) {
      lastStageW = w;
      lastStageH = h;
      const isMobile = w <= 900;
      const cx = w / 2;
      const baseY = h - (isMobile ? 68 : 22);
      const pivotY = Math.max(isMobile ? 255 : 290, baseY - (isMobile ? 195 : 275));
      const safeEdgeMargin = isMobile ? 14 : 24;
      const maxHalfSpan = Math.max(120, (w / 2) - safeEdgeMargin);
      const armLen = isMobile
        ? Math.min(165, maxHalfSpan * 0.51)
        : Math.min(275, w * 0.25);
      const stemH = isMobile ? 54 : 74;

      document.getElementById('center-plumb').setAttribute('x1', cx);
      document.getElementById('center-plumb').setAttribute('y1', pivotY - 75);
      document.getElementById('center-plumb').setAttribute('x2', cx);
      document.getElementById('center-plumb').setAttribute('y2', baseY);

      const arcR = armLen * 0.72;
      document.getElementById('angle-arc').setAttribute('d', 'M ' + (cx - arcR) + ' ' + pivotY + ' A ' + arcR + ' ' + arcR + ' 0 0 1 ' + (cx + arcR) + ' ' + pivotY);

      document.getElementById('pillar-rod').setAttribute('x', cx - 9);
      document.getElementById('pillar-rod').setAttribute('y', pivotY);
      document.getElementById('pillar-rod').setAttribute('height', Math.max(20, baseY - pivotY - 12));
      document.getElementById('pillar-neck').setAttribute('d', 'M ' + (cx - 18) + ' ' + (baseY - 22) + ' L ' + (cx + 18) + ' ' + (baseY - 22) + ' L ' + (cx + 12) + ' ' + (baseY - 36) + ' L ' + (cx - 12) + ' ' + (baseY - 36) + ' Z');
      document.getElementById('pillar-base-top').setAttribute('d', 'M ' + (cx - 64) + ' ' + (baseY - 10) + ' L ' + (cx + 64) + ' ' + (baseY - 10) + ' L ' + (cx + 42) + ' ' + (baseY - 24) + ' L ' + (cx - 42) + ' ' + (baseY - 24) + ' Z');
      document.getElementById('pillar-base-bottom').setAttribute('x', cx - 74);
      document.getElementById('pillar-base-bottom').setAttribute('y', baseY - 10);
      document.getElementById('pillar-base-bottom').setAttribute('width', 148);

      const beamBar = document.getElementById('beam-bar');
      beamBar.setAttribute('x', -armLen - 12); beamBar.setAttribute('y', -7); beamBar.setAttribute('width', (armLen + 12) * 2);
      document.getElementById('beam-needle').setAttribute('points', '0,-42 -6,-14 6,-14');
      document.getElementById('left-rivet').setAttribute('cx', -armLen); document.getElementById('right-rivet').setAttribute('cx', armLen);
      document.getElementById('beam-group').setAttribute('transform', 'translate(' + cx + ', ' + pivotY + ') rotate(' + currentAngle + ')');
      document.getElementById('pivot-ring').setAttribute('cx', cx); document.getElementById('pivot-ring').setAttribute('cy', pivotY);
      document.getElementById('pivot-core').setAttribute('cx', cx); document.getElementById('pivot-core').setAttribute('cy', pivotY);

      const rad = (currentAngle * Math.PI) / 180;
      const lx = cx - armLen * Math.cos(rad), ly = pivotY - armLen * Math.sin(rad);
      const rx = cx + armLen * Math.cos(rad), ry = pivotY + armLen * Math.sin(rad);

      document.getElementById('left-stem-outer').setAttribute('x1', lx); document.getElementById('left-stem-outer').setAttribute('y1', ly);
      document.getElementById('left-stem-outer').setAttribute('x2', lx); document.getElementById('left-stem-outer').setAttribute('y2', ly - stemH);
      document.getElementById('left-stem-inner').setAttribute('x1', lx); document.getElementById('left-stem-inner').setAttribute('y1', ly);
      document.getElementById('left-stem-inner').setAttribute('x2', lx); document.getElementById('left-stem-inner').setAttribute('y2', ly - stemH);

      document.getElementById('right-stem-outer').setAttribute('x1', rx); document.getElementById('right-stem-outer').setAttribute('y1', ry);
      document.getElementById('right-stem-outer').setAttribute('x2', rx); document.getElementById('right-stem-outer').setAttribute('y2', ry - stemH);
      document.getElementById('right-stem-inner').setAttribute('x1', rx); document.getElementById('right-stem-inner').setAttribute('y1', ry);
      document.getElementById('right-stem-inner').setAttribute('x2', rx); document.getElementById('right-stem-inner').setAttribute('y2', ry - stemH);

      const maxSafePanW = Math.max(104, (maxHalfSpan - armLen) * 2);
      const panW = isMobile
        ? Math.min(220, maxSafePanW)
        : Math.min(340, armLen * 1.78);
      const panL = document.getElementById('pan-left'), panR = document.getElementById('pan-right');
      panL.style.width = panW + "px"; panR.style.width = panW + "px";
      panL.style.left = lx + "px"; panL.style.top = (ly - stemH) + "px";
      panR.style.left = rx + "px"; panR.style.top = (ry - stemH) + "px";
    }

    if (hasFx) {
      updateParticles();
    } else if (fxCanvas.width > 0 && fxCanvas.height > 0) {
      fxCtx.clearRect(0, 0, fxCanvas.width, fxCanvas.height);
    }

    if (isMoving || hasFx) {
      requestAnimationFrame(updatePhysics);
    } else {
      currentAngle = targetAngle;
      angularVelocity = 0;
      physicsLoopRunning = false;
    }
  }

  window.addEventListener('resize', () => {
    lastStageW = 0;
    wakePhysicsLoop();
  });

  updateProfileHUD();
  wakePhysicsLoop();
})();
</script>
</body>
</html>
"""

components.html(html_code, height=820, scrolling=False)
