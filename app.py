import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EquilibraX — Balanza Algebraica",
    page_icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0%25' y1='0%25' x2='100%25' y2='100%25'%3E%3Cstop offset='0%25' stop-color='%23fde047'/%3E%3Cstop offset='55%25' stop-color='%23eab308'/%3E%3Cstop offset='100%25' stop-color='%23ca8a04'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect x='4' y='8' width='56' height='48' rx='12' fill='url(%23g)' stroke='%23fef08a' stroke-width='3'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='JetBrains Mono, monospace' font-size='34' font-weight='800' font-style='normal' fill='%231e1b04'%3Ex%3C/text%3E%3C/svg%3E",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"],
        .main, section.main {
            background: #060913 !important;
            margin: 0 !important;
            padding: 0 !important;
            overflow: hidden !important;
            overscroll-behavior: none !important;
            min-height: 100dvh !important;
            height: 100dvh !important;
            width: 100% !important;
            max-width: 100% !important;
            box-sizing: border-box !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            min-height: 100dvh !important;
            height: 100dvh !important;
            overflow: hidden !important;
            background-color: #060913 !important;
        }
        [data-testid="stVerticalBlock"], [data-testid="stElementContainer"],
        .element-container, [data-testid="stCustomComponentV1"],
        [data-testid="stIFrame"] {
            padding: 0 !important;
            margin: 0 !important;
            gap: 0 !important;
            width: 100% !important;
            max-width: 100% !important;
            background-color: #060913 !important;
        }
        [data-testid="stIFrame"] {
            min-height: 100dvh !important;
            height: 100dvh !important;
            overflow: hidden !important;
        }
        header[data-testid="stHeader"], footer, #MainMenu,
        [data-testid="stToolbar"], [data-testid="stDecoration"],
        [data-testid="stStatusWidget"], [data-testid="stSidebar"],
        [data-testid="collapsedControl"] {
            display: none !important;
            visibility: hidden !important;
            height: 0 !important;
        }
        [data-testid="stIFrame"] iframe, iframe {
            position: relative !important;
            inset: auto !important;
            width: 100% !important;
            max-width: 100% !important;
            min-height: 100dvh !important;
            height: 100dvh !important;
            border: none !important;
            display: block !important;
            overflow: hidden !important;
            background-color: #060913 !important;
        }
        @media (max-width: 900px) {
            html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"],
            .main, section.main, .block-container, [data-testid="stIFrame"],
            [data-testid="stIFrame"] iframe, iframe {
                min-height: 100dvh !important;
                height: 100dvh !important;
                max-height: 100dvh !important;
                overflow-x: hidden !important;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = r"""<!DOCTYPE html>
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
    width: 100%;
    min-height: 100dvh;
    height: 100dvh;
    background-color: #060913;
    background: radial-gradient(circle at 50% 18%, #131e38 0%, #060913 78%);
    color: var(--text-main);
    overflow: hidden;
    overscroll-behavior: none;
    display: flex;
    flex-direction: column;
    transition: background 0.55s ease;
  }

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
  .mode-row-top, .mode-row-bottom {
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
    width: 460px;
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
  .custom-presets-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    justify-content: center;
    margin-top: 10px;
  }
  .custom-preset-chip {
    padding: 4px 9px;
    font-size: 0.74rem;
    font-family: 'JetBrains Mono', monospace;
    border-radius: 8px;
    background: rgba(168, 85, 247, 0.16);
    border: 1px solid rgba(192, 132, 252, 0.42);
    color: #e9d5ff;
  }
  .custom-preset-chip:hover {
    background: rgba(168, 85, 247, 0.34);
    border-color: #d8b4fe;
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
    min-height: 132px;
    height: auto;
    border-radius: 16px 16px 6px 6px;
    border: 2px dashed rgba(148, 163, 184, 0.24);
    background: linear-gradient(180deg, rgba(30, 41, 59, 0.18) 0%, rgba(13, 19, 34, 0.72) 100%);
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: center;
    gap: 4px;
    padding: 8px 8px 10px 8px;
    transform: translate(-50%, -100%);
    z-index: 15;
  }
  .pan-zone.drag-over { border-color: var(--accent-cyan); background: rgba(56, 189, 248, 0.16); }

  /* Bandejas agrupadas de paréntesis (Propiedad Distributiva) */
  .pan-groups {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
    gap: 8px;
    margin-bottom: 4px;
  }
  @keyframes groupPulseAura {
    0%, 100% { box-shadow: 0 4px 14px rgba(37, 99, 235, 0.32), inset 0 0 12px rgba(96, 165, 250, 0.18); }
    50% { box-shadow: 0 6px 20px rgba(56, 189, 248, 0.52), inset 0 0 18px rgba(147, 197, 253, 0.28); }
  }
  @keyframes negGroupFloat {
    0%, 100% {
      transform: translateY(-7px);
      box-shadow: 0 12px 24px rgba(244, 63, 94, 0.34), 0 0 18px rgba(232, 121, 249, 0.25), inset 0 0 14px rgba(251, 113, 133, 0.22);
    }
    50% {
      transform: translateY(-13px);
      box-shadow: 0 18px 30px rgba(244, 63, 94, 0.5), 0 0 24px rgba(232, 121, 249, 0.4), inset 0 0 18px rgba(253, 164, 175, 0.32);
    }
  }
  .grouped-crate {
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
    padding: 7px 10px 8px 10px;
    border-radius: 14px;
    background: linear-gradient(155deg, rgba(29, 78, 216, 0.65) 0%, rgba(15, 23, 42, 0.92) 100%);
    border: 1.5px solid rgba(96, 165, 250, 0.72);
    cursor: pointer;
    user-select: none;
    -webkit-user-select: none;
    transition: transform 0.16s ease, border-color 0.16s ease, filter 0.16s ease;
    animation: groupPulseAura 2.4s ease-in-out infinite;
    position: relative;
  }
  .grouped-crate.neg-outer {
    background: linear-gradient(155deg, rgba(159, 18, 57, 0.68) 0%, rgba(74, 4, 78, 0.86) 55%, rgba(15, 23, 42, 0.94) 100%);
    border: 1.5px dashed rgba(251, 113, 133, 0.88);
    animation: negGroupFloat 2.6s ease-in-out infinite;
    margin-bottom: 11px;
  }
  .grouped-crate.neg-outer::after {
    content: "";
    position: absolute;
    bottom: -11px;
    left: 50%;
    width: 2px;
    height: 11px;
    background: linear-gradient(180deg, rgba(251, 113, 133, 0.85), rgba(232, 121, 249, 0.25));
    transform: translateX(-50%);
    pointer-events: none;
  }
  .grouped-crate:hover {
    transform: translateY(-2px) scale(1.02);
    border-color: #fef08a;
    filter: brightness(1.1);
  }
  .grouped-crate-header {
    display: flex;
    align-items: center;
    gap: 8px;
    width: 100%;
    justify-content: space-between;
  }
  .grouped-crate-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    font-weight: 900;
    color: #bae6fd;
    background: rgba(15, 23, 42, 0.88);
    border: 1px solid rgba(56, 189, 248, 0.6);
    padding: 2px 7px;
    border-radius: 7px;
  }
  .grouped-crate.neg-outer .grouped-crate-badge {
    color: #fecdd3;
    border-color: rgba(251, 113, 133, 0.65);
  }
  .grouped-crate-action {
    font-size: 0.66rem;
    font-weight: 800;
    color: #dbeafe;
    background: rgba(37, 99, 235, 0.45);
    border: 1px solid rgba(147, 197, 253, 0.45);
    padding: 2px 7px;
    border-radius: 6px;
  }
  .distributive-trays-grid {
    display: flex;
    flex-direction: row;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
    gap: 6px;
  }
  @media (max-width: 900px) {
    .distributive-trays-grid {
      flex-direction: column;
      width: 100%;
    }
    .single-tray {
      width: 100%;
      justify-content: center;
    }
  }
  .single-tray {
    display: inline-flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 4px;
    padding: 5px 8px;
    border-radius: 10px;
    border: 1.5px dashed rgba(96, 165, 250, 0.68);
    background: rgba(6, 9, 19, 0.66);
    transition: transform 0.22s ease, opacity 0.22s ease, border-color 0.22s ease;
  }
  .grouped-crate.neg-outer .single-tray {
    border-color: rgba(251, 113, 133, 0.6);
  }
  .tray-tag {
    font-size: 0.6rem;
    font-weight: 800;
    color: #93c5fd;
    margin-right: 2px;
    letter-spacing: 0.03em;
    text-transform: uppercase;
  }
  .grouped-crate.neg-outer .tray-tag {
    color: #fda4af;
  }
  .mini-tile-x {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 2px 7px;
    border-radius: 6px;
    background: linear-gradient(145deg, #fde047, #ca8a04);
    border: 1px solid #fef08a;
    color: #1e1b04;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 900;
    font-size: 0.78rem;
    box-shadow: 0 2px 6px rgba(234, 179, 8, 0.35);
    transition: transform 0.25s ease, background 0.25s ease;
  }
  .mini-tile-x.substituting-mini {
    animation: xTransformGlow 0.52s ease-in-out forwards !important;
  }
  .mini-tile-pos {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 2px 6px;
    border-radius: 6px;
    background: linear-gradient(145deg, #60a5fa, #1d4ed8);
    border: 1px solid #93c5fd;
    color: #ffffff;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 800;
    font-size: 0.75rem;
    box-shadow: 0 2px 5px rgba(37, 99, 235, 0.35);
  }
  .mini-tile-neg {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 2px 6px;
    border-radius: 999px;
    background: radial-gradient(circle at 30% 30%, #fda4af, #9f1239);
    border: 1px solid #fda4af;
    color: #ffffff;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 800;
    font-size: 0.72rem;
    box-shadow: 0 2px 5px rgba(225, 29, 72, 0.35);
  }
  .mini-balloon-x {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 3px 8px;
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #fed7aa 0%, #f97316 55%, #9a3412 100%);
    border: 1px solid #ffedd5;
    color: #ffffff;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 900;
    font-size: 0.75rem;
    box-shadow: 0 -2px 8px rgba(249, 115, 22, 0.45);
    position: relative;
  }
  .mini-balloon-u {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 3px 7px;
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #fda4af 0%, #f43f5e 55%, #9f1239 100%);
    border: 1px solid #fecdd3;
    color: #ffffff;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 800;
    font-size: 0.73rem;
    box-shadow: 0 -2px 8px rgba(244, 63, 94, 0.45);
    position: relative;
  }
  .grouped-crate.neg-outer .grouped-crate-action {
    color: #fecdd3;
    background: rgba(225, 29, 72, 0.38);
    border-color: rgba(251, 113, 133, 0.5);
  }
  .grouped-crate.neg-outer:hover {
    animation: none;
    transform: translateY(-11px) scale(1.03);
    border-color: #fde047;
  }
  .mini-tile-sub {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 2px 7px;
    border-radius: 6px;
    background: linear-gradient(145deg, #34d399, #059669);
    border: 1px solid #a7f3d0;
    color: #022c22;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 900;
    font-size: 0.78rem;
    animation: subTilePopIn 0.38s cubic-bezier(0.22, 1, 0.36, 1) backwards;
  }
  .tray-eval-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 900;
    color: #6ee7b7;
    background: rgba(6, 78, 59, 0.85);
    border: 1px solid #34d399;
    padding: 1px 6px;
    border-radius: 6px;
    margin-left: 3px;
    animation: subTilePopIn 0.38s cubic-bezier(0.22, 1, 0.36, 1) backwards;
  }
  .crate-eval-summary {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    font-weight: 900;
    color: #fef08a;
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid #34d399;
    padding: 2px 9px;
    border-radius: 8px;
    margin-top: 2px;
    animation: subTilePopIn 0.38s cubic-bezier(0.22, 1, 0.36, 1) backwards;
  }
  @keyframes trayDissolve {
    0% { border-color: #fde047; transform: scale(1); opacity: 1; }
    50% { border-color: #fef08a; transform: scale(1.06); opacity: 0.85; box-shadow: 0 0 18px rgba(250, 204, 21, 0.65); }
    100% { border-color: transparent; transform: scale(1.1); opacity: 0; }
  }
  .grouped-crate.opening .single-tray {
    animation: trayDissolve 0.28s cubic-bezier(0.22, 1, 0.36, 1) forwards !important;
  }
  .grouped-crate.opening {
    border-color: transparent !important;
    background: transparent !important;
    box-shadow: none !important;
    animation: none !important;
    pointer-events: none;
  }

  /* Modo Evaluación por Sustitución visual en balanza */
  @keyframes subTilePopIn {
    0% { transform: scale(0.2) translateY(-14px); opacity: 0; }
    70% { transform: scale(1.12) translateY(0); opacity: 1; }
    100% { transform: scale(1) translateY(0); opacity: 1; }
  }
  @keyframes xTransformGlow {
    0% { transform: scale(1); box-shadow: 0 0 0 rgba(52, 211, 153, 0); }
    50% { transform: scale(1.16); box-shadow: 0 0 28px rgba(52, 211, 153, 0.95), 0 0 0 4px #fef08a; }
    100% { transform: scale(0.3); opacity: 0; }
  }
  .box.substituting-x {
    animation: xTransformGlow 0.55s ease-in-out forwards !important;
    pointer-events: none;
  }
  .box.substituted-unit {
    animation: subTilePopIn 0.42s cubic-bezier(0.22, 1, 0.36, 1) backwards;
    outline: 2px solid #34d399;
    box-shadow: 0 0 14px rgba(52, 211, 153, 0.55);
  }
  .sub-banner-pill {
    position: absolute;
    top: 96px;
    left: 50%;
    transform: translateX(-50%);
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.97), rgba(14, 116, 144, 0.95));
    border: 2px solid #34d399;
    color: #ecfdf5;
    padding: 8px 18px;
    border-radius: 14px;
    font-size: 0.88rem;
    font-weight: 800;
    z-index: 38;
    display: none;
    align-items: center;
    gap: 8px;
    box-shadow: 0 14px 34px rgba(16, 185, 129, 0.45);
    white-space: nowrap;
  }

  .pan-balloons {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: flex-start;
    gap: 6px;
    min-height: 36px;
    padding-bottom: 2px;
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
  .box.dragging-source {
    opacity: 0.24 !important;
    filter: grayscale(0.65) brightness(0.75) !important;
    outline: 2px dashed rgba(148, 163, 184, 0.55) !important;
    box-shadow: none !important;
    animation: none !important;
    transform: scale(0.95) !important;
  }
  .sym-term-chip.sym-dragging-source {
    opacity: 0.24 !important;
    filter: grayscale(0.65) brightness(0.75) !important;
    border-style: dashed !important;
    box-shadow: none !important;
    transform: scale(0.95) !important;
  }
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

  .notebook-backdrop {
    display: none;
  }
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
    border: 2px solid #fbbf24;
    box-shadow: 0 12px 32px rgba(251, 191, 36, 0.35);
  }
  .solve-prompt-input {
    width: 118px; background: #060913; border: 1.5px solid #38bdf8; border-radius: 10px;
    padding: 6px 10px; color: #fff; font-family: 'JetBrains Mono', monospace;
    font-size: 1.05rem; font-weight: 800; text-align: center; outline: none;
    transition: background-color 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease, color 0.25s ease;
  }
  @keyframes inputAttentionPulse {
    0%, 100% { box-shadow: 0 0 0 2px rgba(251, 191, 36, 0.45), 0 0 16px rgba(251, 191, 36, 0.4); }
    50% { box-shadow: 0 0 0 4px rgba(251, 191, 36, 0.8), 0 0 24px rgba(251, 191, 36, 0.75); }
  }
  .solve-prompt-bar.isolated .solve-prompt-input {
    background: linear-gradient(180deg, #422006 0%, #271504 100%);
    border: 2px solid #fbbf24;
    color: #fef08a;
    animation: inputAttentionPulse 1.4s ease-in-out infinite;
  }
  .solve-prompt-bar.isolated .solve-prompt-input::placeholder {
    color: rgba(253, 224, 71, 0.72);
  }

  @keyframes inputErrorFlash {
    0% {
      transform: translateX(0);
      border-color: #ef4444;
      background-color: rgba(239, 68, 68, 0.26);
      box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.42), 0 0 20px rgba(239, 68, 68, 0.55);
    }
    20% { transform: translateX(-6px); }
    40% { transform: translateX(6px); }
    60% { transform: translateX(-4px); }
    80% { transform: translateX(4px); }
    100% {
      transform: translateX(0);
      border-color: rgba(239, 68, 68, 0.75);
      background-color: rgba(239, 68, 68, 0.14);
      box-shadow: 0 0 0 1px rgba(239, 68, 68, 0.35);
    }
  }
  .solve-prompt-input.input-error-flash {
    border-color: rgba(239, 68, 68, 0.75) !important;
    background: rgba(239, 68, 68, 0.22) !important;
    color: #fecaca !important;
    animation: inputErrorFlash 0.38s cubic-bezier(0.36, 0.07, 0.19, 0.97) both !important;
  }
  .solve-prompt-bar.input-error-flash {
    border-color: rgba(239, 68, 68, 0.75) !important;
    background: linear-gradient(135deg, rgba(69, 10, 10, 0.95), rgba(127, 29, 29, 0.65)) !important;
    box-shadow: 0 10px 28px rgba(239, 68, 68, 0.38) !important;
  }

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
  .sym-term-chip.term-group {
    background: linear-gradient(135deg, rgba(37, 99, 235, 0.28), rgba(29, 78, 216, 0.42));
    border: 2px dashed #60a5fa;
    color: #dbeafe;
    cursor: pointer;
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.28);
  }
  .sym-term-chip.term-group.neg-group {
    background: linear-gradient(135deg, rgba(225, 29, 72, 0.28), rgba(159, 18, 57, 0.42));
    border: 2px dashed #fb7185;
    color: #ffe4e6;
    box-shadow: 0 6px 18px rgba(244, 63, 94, 0.28);
  }
  .sym-term-chip.term-group:hover {
    border-style: solid;
    border-color: #fef08a;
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

  .victory-modal.levelup-celebration {
    background: radial-gradient(circle at 50% 0%, rgba(251, 191, 36, 0.25) 0%, rgba(30, 27, 75, 0.96) 52%, #090e1c 100%);
    border: 2px solid #fbbf24;
    box-shadow: 0 26px 70px rgba(0, 0, 0, 0.85), 0 0 42px rgba(251, 191, 36, 0.35);
    animation: popLevelBanner 0.45s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }
  .victory-levelup-banner {
    background: rgba(6, 9, 19, 0.82);
    border: 1px solid rgba(251, 191, 36, 0.55);
    border-radius: 16px;
    padding: 12px 14px;
    margin: 10px 0 12px 0;
  }
  .victory-levelup-pill {
    display: inline-block;
    background: linear-gradient(135deg, #f59e0b, #eab308);
    color: #1e1b04;
    font-size: 0.72rem;
    font-weight: 900;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 3px 12px;
    border-radius: 999px;
    margin-bottom: 6px;
  }
  .victory-levelup-title {
    font-size: 1.35rem;
    font-weight: 900;
    background: linear-gradient(90deg, #ffffff 0%, #fde047 55%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 3px;
  }
  .victory-levelup-skill {
    font-size: 0.82rem;
    font-weight: 700;
    color: #a7f3d0;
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
    html, body {
      width: 100%;
      height: 100dvh;
      min-height: 100dvh;
      max-height: 100dvh;
      overflow: hidden;
    }
    .hud-top { flex: 0 0 auto; min-width: 0; }
    .main-arena {
      flex: 1 1 0;
      min-height: 0;
      width: 100%;
      overflow: hidden;
    }
    .stage {
      width: 100%;
      height: 100%;
      min-height: 0;
      overflow: hidden;
    }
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

    .toolbar {
      order: 2;
      width: 100%;
      flex-wrap: wrap;
      justify-content: center;
      overflow-x: visible;
      gap: 5px;
      padding-top: 2px;
    }
    .toolbar button {
      padding: 6px 8px;
      font-size: 0.74rem;
      flex: 0 0 auto;
    }
    .btn-text-hide { display: none; }
    #btn-notebook-toggle { display: flex; }

    .eq-board-center {
      top: 8px;
      padding: 5px 12px;
      min-width: 0;
      width: auto;
      max-width: calc(100vw - 16px);
    }
    .eq-term-left { font-size: 1.08rem; padding-right: 7px; }
    .eq-operator { font-size: 1.32rem; width: 22px; }
    .eq-term-right { font-size: 1.08rem; padding-left: 7px; }
    .portal-pill {
      top: 56px;
      font-size: 0.64rem;
      padding: 3px 10px;
      max-width: calc(100vw - 20px);
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .floating-toast { top: 86px; font-size: 0.78rem; }
    .sub-banner-pill { top: 86px; font-size: 0.75rem; padding: 6px 12px; }
    .pan-zone {
      padding: 6px 4px 8px 4px;
      min-height: 112px;
    }

    .notebook-backdrop {
      display: block;
      position: fixed;
      inset: 0;
      background: rgba(3, 6, 15, 0.64);
      backdrop-filter: blur(3px);
      z-index: 235;
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
      transition: opacity 0.24s ease, visibility 0.24s ease;
    }
    .notebook-backdrop.open {
      opacity: 1;
      visibility: visible;
      pointer-events: auto;
    }
    .notebook-panel {
      position: fixed;
      top: 0;
      right: 0;
      bottom: 0;
      left: auto;
      width: 75vw;
      max-width: 75vw;
      transform: translateX(100%);
      z-index: 240;
      background: rgba(8, 13, 26, 0.98);
      border-left: 1.5px solid rgba(56, 189, 248, 0.42);
      box-shadow: -14px 0 36px rgba(0, 0, 0, 0.72);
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

    .solve-prompt-bar {
      bottom: 8px;
      padding: 6px 10px;
      gap: 8px;
      width: auto;
      max-width: calc(100% - 16px);
      justify-content: center;
      border-radius: 13px;
    }
    .solve-prompt-bar #solve-prompt-label {
      display: none !important;
    }
    .solve-prompt-bar #solve-prompt-prefix {
      font-size: 1.02rem !important;
      white-space: nowrap;
    }
    .solve-prompt-bar .solve-prompt-input {
      width: 110px !important;
      min-width: 96px;
      flex: 0 1 auto;
      max-width: 130px;
      font-size: 0.95rem;
      padding: 6px 8px;
    }
    .solve-prompt-bar #btn-submit-x {
      padding: 7px 12px !important;
      font-size: 0.8rem !important;
      flex-shrink: 0;
    }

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

  /* Ajustes de adaptación real para móviles estrechos y pantallas altas/bajas */
  @media (max-width: 900px) {
    .hud-top {
      width: 100%;
      min-width: 0;
      padding-left: max(8px, env(safe-area-inset-left));
      padding-right: max(8px, env(safe-area-inset-right));
      gap: 5px;
    }
    .player-profile {
      display: flex;
      flex-wrap: wrap;
      width: 100%;
      min-width: 0;
      justify-content: flex-start;
      gap: 6px;
    }
    .player-profile .xp-box {
      flex: 1 1 54px;
      min-width: 48px;
      max-width: 120px;
    }
    .surprise-banner-hud, .learn-pill {
      max-width: 100%;
      white-space: normal;
      text-align: center;
      justify-content: center;
      flex: 1 1 auto;
      font-size: 0.66rem;
      padding: 4px 7px;
    }
    .toolbar {
      display: flex;
      flex-wrap: nowrap;
      justify-content: flex-start;
      width: 100%;
      min-width: 0;
      overflow-x: auto;
      overflow-y: hidden;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
      padding: 2px 0 3px;
    }
    .toolbar::-webkit-scrollbar { display: none; }
    .toolbar button {
      flex: 0 0 auto;
      min-width: 34px;
    }
    .eq-board-center {
      left: 50%;
      width: max-content;
      max-width: calc(100% - 16px);
      grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr);
      gap: 2px;
      padding: 5px 8px;
    }
    .eq-term-left, .eq-term-right {
      min-width: 0;
      font-size: clamp(0.78rem, 3.8vw, 1.08rem);
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .portal-pill {
      max-width: calc(100% - 20px);
      white-space: normal;
      text-align: center;
      line-height: 1.2;
    }
    .dock-bar {
      flex: 0 0 auto;
      width: 100%;
      min-width: 0;
      padding-left: max(8px, env(safe-area-inset-left));
      padding-right: max(8px, env(safe-area-inset-right));
    }
    .tray-spawners {
      min-width: 0;
      overflow-x: auto;
      justify-content: flex-start;
      flex-wrap: nowrap;
      scrollbar-width: none;
    }
    .tray-spawners::-webkit-scrollbar { display: none; }
    .tray-slot { flex: 0 0 auto; }
    .trash-bin { flex: 0 0 68px; }
    .solve-prompt-bar {
      left: 50%;
      transform: translateX(-50%);
      width: max-content;
      max-width: calc(100% - 16px);
    }
  }

  @media (max-width: 380px) {
    .level-badge { padding: 4px 7px; }
    .timer-pill { width: 66px; min-width: 66px; max-width: 66px; }
    .toolbar { gap: 4px; }
    .toolbar button { padding: 6px 7px; }
    .box { width: 30px; height: 30px; }
    .box-x { width: 50px; height: 36px; }
  }

  @media (max-height: 620px) and (max-width: 900px) {
    .dock-bar { min-height: 66px; }
    .pan-zone { min-height: 104px; }
    .eq-board-center { top: 5px; }
    .portal-pill { top: 48px; }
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
            <p>Escribe la tuya, con paréntesis 2(x + 1) = 8 o fracciones</p>
          </div>
        </div>
      </div>
    </div>
  </div>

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
          Soporta enteros, decimales (<code>0,5x</code>), fracciones y <strong>paréntesis</strong> (ej. <code>2(x + 1) = 8</code> aparecerá como caja agrupada para abrir en la balanza):
        </div>
        <input type="text" id="custom-eq-input" class="custom-input-text" value="2(x + 1) = 8" placeholder="Ej: 2(x + 1) = 8 o 3(x - 2) = x + 4" autocomplete="off" spellcheck="false" />
        <div class="custom-presets-bar">
          <button type="button" class="custom-preset-chip" data-preset="2(x + 1) = 8">2(x + 1) = 8</button>
          <button type="button" class="custom-preset-chip" data-preset="3(x - 2) = x + 2">3(x - 2) = x + 2</button>
          <button type="button" class="custom-preset-chip" data-preset="-2(x - 3) = 4">-2(x - 3) = 4</button>
          <button type="button" class="custom-preset-chip" data-preset="2(x + 1) = 3(x - 1)">2(x + 1) = 3(x - 1)</button>
        </div>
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
        <div class="custom-preview-eq" id="custom-preview-eq">2(x + 1) = 8</div>
        <div class="custom-preview-status" id="custom-preview-status" style="color:#34d399;">✅ Ecuación posible · 📦 Con caja distributiva</div>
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
      <div class="sub-banner-pill" id="sub-banner-pill">🔬 Evaluando sustitución en la balanza...</div>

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
            <input type="text" id="op-dialog-input" class="custom-input-text" style="width:150px; font-size:1.2rem; padding:8px 12px;" placeholder="Nº" autocomplete="off" spellcheck="false" />
          </div>
          <div class="op-presets" id="op-dialog-presets"></div>
          <div class="op-live-preview" id="op-dialog-preview"></div>
          <div id="op-dialog-feedback" style="font-size:0.78rem; font-weight:700; min-height:20px; margin-top:8px; color:#fb7185;"></div>
          <button class="btn-continue" id="btn-confirm-op" style="margin-top:8px;">Aplicar en ambos lados ⚖️</button>
        </div>
      </div>

      <div class="victory-overlay" id="victory-overlay">
        <div class="victory-modal" id="victory-modal-card">
          <div class="stars-row" id="victory-stars">⭐⭐⭐</div>
          <div id="victory-kicker" style="font-size: 0.8rem; color: #94a3b8; font-weight: 700; text-transform: uppercase; letter-spacing: 1px;">¡Ecuación Equilibrada!</div>
          <div class="victory-sol" id="victory-sol">x = 4</div>
          <div class="victory-dec" id="victory-dec" style="display:none;"></div>
          <div class="victory-levelup-banner" id="victory-levelup-banner" style="display:none;">
            <div class="victory-levelup-pill" id="victory-levelup-pill">🏆 ¡SUBES DE NIVEL! · 🎈 Globos</div>
            <div class="victory-levelup-title" id="victory-levelup-title">¡NIVEL 2 DESBLOQUEADO!</div>
            <div class="victory-levelup-skill" id="victory-levelup-skill">✨ Nueva habilidad: Globos negativos (-u)</div>
          </div>
          <div class="victory-stats">
            <div><span id="vic-stat1-lbl">Tiempo:</span><br><strong id="vic-time">12s</strong></div>
            <div><span id="vic-stat2-lbl">Movimientos:</span><br><strong id="vic-moves">3</strong></div>
            <div><span id="vic-stat3-lbl">Puntuación:</span><br><strong id="vic-xp">48 pts</strong></div>
          </div>
          <button class="btn-continue" id="btn-continue">Siguiente Reto ➔ (Enter)</button>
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
        <div class="pan-groups pan-groups-neg" id="pan-left-groups-neg"></div>
        <div class="pan-balloons" id="pan-left-balloons"></div>
        <div class="pan-groups pan-groups-pos" id="pan-left-groups-pos"></div>
        <div class="pan-weights" id="pan-left-weights"></div>
        <div class="pan-plate"></div>
      </div>

      <div class="pan-zone" id="pan-right" data-side="right">
        <div class="pan-groups pan-groups-neg" id="pan-right-groups-neg"></div>
        <div class="pan-balloons" id="pan-right-balloons"></div>
        <div class="pan-groups pan-groups-pos" id="pan-right-groups-pos"></div>
        <div class="pan-weights" id="pan-right-weights"></div>
        <div class="pan-plate"></div>
      </div>
    </div>

    <div class="notebook-backdrop" id="notebook-backdrop"></div>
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
  function notifyStreamlitFrameHeight() {
    try {
      const h = Math.max(
        document.documentElement ? document.documentElement.scrollHeight : 0,
        document.body ? document.body.scrollHeight : 0,
        window.innerHeight || 0
      );
      if (window.parent && window.parent !== window) {
        window.parent.postMessage({
          isStreamlitMessage: true,
          type: 'streamlit:setFrameHeight',
          height: h
        }, '*');
      }
    } catch (_) {}
  }

  const AlgebraEngine = (() => {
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

    function simplifyFrac(frac) {
      let num = frac && typeof frac === 'object' ? frac.num : Number(frac || 0);
      let den = frac && typeof frac === 'object' ? frac.den : 1;
      if (!den || den === 0) den = 1;
      if (num === 0) return { num: 0, den: 1 };
      if (den < 0) { num = -num; den = -den; }
      const g = gcd(num, den);
      return { num: num / g, den: den / g };
    }

    function makeFrac(num, den = 1) {
      return simplifyFrac({ num, den });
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
      const sa = simplifyFrac(a);
      const sb = simplifyFrac(b);
      return sa.num === sb.num && sa.den === sb.den;
    }

    function isZeroFrac(a) {
      return simplifyFrac(a).num === 0;
    }

    function isOneFrac(a) {
      const s = simplifyFrac(a);
      return s.num === 1 && s.den === 1;
    }

    function fracToFloat(a) {
      return a.num / a.den;
    }

    function formatFrac(a, showPlus = false, options = {}) {
      const f = makeFrac(a.num, a.den);
      const sign = f.num < 0 ? "-" : (showPlus && f.num > 0 ? "+" : "");
      const absN = Math.abs(f.num);
      if (options.decimalComma && f.den > 1) {
        const dec = Number((absN / f.den).toFixed(options.decimals || 4)).toString().replace('.', ',');
        return sign + dec;
      }
      if (f.den === 1) return sign + absN;
      return sign + absN + "/" + f.den;
    }

    function formatXTerm(xFrac, showPlus = false, options = {}) {
      const f = makeFrac(xFrac.num, xFrac.den);
      if (f.num === 0) return "";
      const sign = f.num < 0 ? "-" : (showPlus ? "+" : "");
      const absN = Math.abs(f.num);
      if (options.decimalComma && f.den > 1) {
        const dec = Number((absN / f.den).toFixed(options.decimals || 4)).toString().replace('.', ',');
        return sign + dec + "x";
      }
      if (f.den === 1) {
        return absN === 1 ? sign + "x" : sign + absN + "x";
      }
      return absN === 1 ? sign + "x/" + f.den : sign + "(" + absN + "/" + f.den + ")x";
    }

    function formatSide(xCoeff, uCoeff, options = {}) {
      const xF = makeFrac(xCoeff.num, xCoeff.den);
      const uF = makeFrac(uCoeff.num, uCoeff.den);
      const parts = [];
      if (!isZeroFrac(xF)) {
        parts.push(formatXTerm(xF, false, options));
      }
      if (!isZeroFrac(uF)) {
        if (parts.length === 0) {
          parts.push(formatFrac(uF, false, options));
        } else {
          const sign = uF.num > 0 ? " + " : " - ";
          parts.push(sign + formatFrac(makeFrac(Math.abs(uF.num), uF.den), false, options));
        }
      }
      return parts.length === 0 ? "0" : parts.join("");
    }

    function formatGroupTerm(g, isFirst = true) {
      const f = makeFrac(g.factor.num, g.factor.den);
      const inner = formatSide(g.innerX, g.innerU);
      const absN = Math.abs(f.num);
      let prefix = '';
      if (f.den === 1) {
        if (absN === 1) prefix = f.num < 0 ? '-' : (isFirst ? '' : '+ ');
        else prefix = (f.num < 0 ? (isFirst ? '-' : '- ') : (isFirst ? '' : '+ ')) + absN;
      } else {
        prefix = (f.num < 0 ? (isFirst ? '-' : '- ') : (isFirst ? '' : '+ ')) + '(' + absN + '/' + f.den + ')';
      }
      return prefix + '(' + inner + ')';
    }

    function formatSideWithGroups(xCoeff, uCoeff, groups = [], options = {}) {
      const parts = [];
      (groups || []).forEach((g, idx) => {
        parts.push(formatGroupTerm(g, idx === 0));
      });
      const xF = makeFrac(xCoeff.num, xCoeff.den);
      const uF = makeFrac(uCoeff.num, uCoeff.den);
      if (!isZeroFrac(xF)) {
        if (parts.length === 0) {
          parts.push(formatXTerm(xF, false, options));
        } else {
          const sign = xF.num > 0 ? " + " : " - ";
          parts.push(sign + formatXTerm(makeFrac(Math.abs(xF.num), xF.den), false, options));
        }
      }
      if (!isZeroFrac(uF)) {
        if (parts.length === 0) {
          parts.push(formatFrac(uF, false, options));
        } else {
          const sign = uF.num > 0 ? " + " : " - ";
          parts.push(sign + formatFrac(makeFrac(Math.abs(uF.num), uF.den), false, options));
        }
      }
      return parts.length === 0 ? "0" : parts.join("");
    }

    function cloneEq(eq) {
      return {
        lx: makeFrac(eq.lx.num, eq.lx.den),
        lu: makeFrac(eq.lu.num, eq.lu.den),
        rx: makeFrac(eq.rx.num, eq.rx.den),
        ru: makeFrac(eq.ru.num, eq.ru.den),
        x_val: eq.x_val ? makeFrac(eq.x_val.num, eq.x_val.den) : undefined
      };
    }

    function addScalarToBoth(eq, scalarFrac) {
      const s = makeFrac(scalarFrac.num, scalarFrac.den);
      const next = cloneEq(eq);
      next.lu = addFrac(next.lu, s);
      next.ru = addFrac(next.ru, s);
      return next;
    }

    function addXTermToBoth(eq, xFrac) {
      const xf = makeFrac(xFrac.num, xFrac.den);
      const next = cloneEq(eq);
      next.lx = addFrac(next.lx, xf);
      next.rx = addFrac(next.rx, xf);
      return next;
    }

    function mulBothSides(eq, scalarFrac) {
      const s = makeFrac(scalarFrac.num, scalarFrac.den);
      const next = cloneEq(eq);
      next.lx = mulFrac(next.lx, s);
      next.lu = mulFrac(next.lu, s);
      next.rx = mulFrac(next.rx, s);
      next.ru = mulFrac(next.ru, s);
      return next;
    }

    function divBothSides(eq, scalarFrac) {
      const s = makeFrac(scalarFrac.num, scalarFrac.den);
      if (isZeroFrac(s)) return cloneEq(eq);
      const next = cloneEq(eq);
      next.lx = divFrac(next.lx, s);
      next.lu = divFrac(next.lu, s);
      next.rx = divFrac(next.rx, s);
      next.ru = divFrac(next.ru, s);
      return next;
    }

    function flipAllSigns(eq) {
      const next = cloneEq(eq);
      next.lx = negFrac(next.lx);
      next.lu = negFrac(next.lu);
      next.rx = negFrac(next.rx);
      next.ru = negFrac(next.ru);
      return next;
    }

    function simplifyBothSides(eq) {
      return cloneEq(eq);
    }

    function evaluateSide(side, xFrac) {
      const xf = makeFrac(xFrac.num, xFrac.den);
      return addFrac(mulFrac(side.x, xf), side.u);
    }

    function isSolvedForX(eq) {
      const leftSolved = isOneFrac(eq.lx) && isZeroFrac(eq.lu) && isZeroFrac(eq.rx);
      const rightSolved = isOneFrac(eq.rx) && isZeroFrac(eq.ru) && isZeroFrac(eq.lx);
      return leftSolved || rightSolved;
    }

    function fromTermLists(leftTerms, rightTerms, xValue = makeFrac(1, 1), leftGroups = [], rightGroups = []) {
      const sumTerms = (terms, groups) => {
        let xTotal = makeFrac(0, 1);
        let uTotal = makeFrac(0, 1);
        for (const t of (terms || [])) {
          const f = makeFrac(t.num, t.den);
          if (t.kind === 'x') xTotal = addFrac(xTotal, f);
          else uTotal = addFrac(uTotal, f);
        }
        for (const g of (groups || [])) {
          xTotal = addFrac(xTotal, mulFrac(g.factor, g.innerX));
          uTotal = addFrac(uTotal, mulFrac(g.factor, g.innerU));
        }
        return { xTotal, uTotal };
      };
      const L = sumTerms(leftTerms, leftGroups);
      const R = sumTerms(rightTerms, rightGroups);
      return {
        lx: L.xTotal,
        lu: L.uTotal,
        rx: R.xTotal,
        ru: R.uTotal,
        x_val: makeFrac(xValue.num, xValue.den)
      };
    }

    function expandFracToUnits(frac, kind, idFactory) {
      const out = [];
      const f = makeFrac(frac.num, frac.den);
      if (isZeroFrac(f)) return out;
      const sign = f.num > 0 ? 1 : -1;
      const absN = Math.abs(f.num);
      if (f.den === 1) {
        for (let i = 0; i < absN; i++) {
          out.push({ id: idFactory(), kind, num: sign, den: 1 });
        }
      } else {
        const whole = Math.floor(absN / f.den);
        const rem = absN % f.den;
        for (let i = 0; i < whole; i++) {
          out.push({ id: idFactory(), kind, num: sign, den: 1 });
        }
        for (let i = 0; i < rem; i++) {
          out.push({ id: idFactory(), kind, num: sign, den: f.den });
        }
      }
      return out;
    }

    function toPanTermLists(eq, idFactory) {
      const leftGroups = (eq.leftGroups || []).map(g => ({
        id: idFactory(),
        factor: makeFrac(g.factor.num, g.factor.den),
        innerX: makeFrac(g.innerX.num, g.innerX.den),
        innerU: makeFrac(g.innerU.num, g.innerU.den)
      }));
      const rightGroups = (eq.rightGroups || []).map(g => ({
        id: idFactory(),
        factor: makeFrac(g.factor.num, g.factor.den),
        innerX: makeFrac(g.innerX.num, g.innerX.den),
        innerU: makeFrac(g.innerU.num, g.innerU.den)
      }));

      let baseLx = eq.lx, baseLu = eq.lu, baseRx = eq.rx, baseRu = eq.ru;
      if (leftGroups.length > 0 || rightGroups.length > 0) {
        baseLx = eq.freeLx !== undefined ? eq.freeLx : makeFrac(0, 1);
        baseLu = eq.freeLu !== undefined ? eq.freeLu : makeFrac(0, 1);
        baseRx = eq.freeRx !== undefined ? eq.freeRx : makeFrac(0, 1);
        baseRu = eq.freeRu !== undefined ? eq.freeRu : makeFrac(0, 1);
      }

      return {
        left: [
          ...expandFracToUnits(baseLx, 'x', idFactory),
          ...expandFracToUnits(baseLu, 'u', idFactory)
        ],
        right: [
          ...expandFracToUnits(baseRx, 'x', idFactory),
          ...expandFracToUnits(baseRu, 'u', idFactory)
        ],
        leftGroups,
        rightGroups
      };
    }

    function toSymbolicTermLists(eq, idFactory) {
      const left = [];
      const right = [];
      if (eq.leftGroups && eq.leftGroups.length > 0) {
        eq.leftGroups.forEach(g => {
          left.push({
            id: idFactory(),
            kind: 'group',
            factor: makeFrac(g.factor.num, g.factor.den),
            innerX: makeFrac(g.innerX.num, g.innerX.den),
            innerU: makeFrac(g.innerU.num, g.innerU.den)
          });
        });
        if (eq.freeLx && !isZeroFrac(eq.freeLx)) left.push({ id: idFactory(), kind: 'x', num: eq.freeLx.num, den: eq.freeLx.den });
        if (eq.freeLu && !isZeroFrac(eq.freeLu)) left.push({ id: idFactory(), kind: 'u', num: eq.freeLu.num, den: eq.freeLu.den });
      } else {
        if (!isZeroFrac(eq.lx)) left.push({ id: idFactory(), kind: 'x', num: eq.lx.num, den: eq.lx.den });
        if (!isZeroFrac(eq.lu)) left.push({ id: idFactory(), kind: 'u', num: eq.lu.num, den: eq.lu.den });
      }

      if (eq.rightGroups && eq.rightGroups.length > 0) {
        eq.rightGroups.forEach(g => {
          right.push({
            id: idFactory(),
            kind: 'group',
            factor: makeFrac(g.factor.num, g.factor.den),
            innerX: makeFrac(g.innerX.num, g.innerX.den),
            innerU: makeFrac(g.innerU.num, g.innerU.den)
          });
        });
        if (eq.freeRx && !isZeroFrac(eq.freeRx)) right.push({ id: idFactory(), kind: 'x', num: eq.freeRx.num, den: eq.freeRx.den });
        if (eq.freeRu && !isZeroFrac(eq.freeRu)) right.push({ id: idFactory(), kind: 'u', num: eq.freeRu.num, den: eq.freeRu.den });
      } else {
        if (!isZeroFrac(eq.rx)) right.push({ id: idFactory(), kind: 'x', num: eq.rx.num, den: eq.rx.den });
        if (!isZeroFrac(eq.ru)) right.push({ id: idFactory(), kind: 'u', num: eq.ru.num, den: eq.ru.den });
      }
      return { left, right };
    }

    return {
      gcd,
      lcm,
      simplifyFrac,
      makeFrac,
      addFrac,
      subFrac,
      mulFrac,
      divFrac,
      negFrac,
      eqFrac,
      isZeroFrac,
      isOneFrac,
      fracToFloat,
      formatFrac,
      formatXTerm,
      formatSide,
      formatGroupTerm,
      formatSideWithGroups,
      addScalarToBoth,
      addXTermToBoth,
      mulBothSides,
      divBothSides,
      flipAllSigns,
      simplifyBothSides,
      evaluateSide,
      isSolvedForX,
      fromTermLists,
      toPanTermLists,
      toSymbolicTermLists,
      expandFracToUnits
    };
  })();

  const EquationState = {
    fromPan(left, right, xValue, leftGroups = [], rightGroups = []) {
      return AlgebraEngine.fromTermLists(left, right, xValue, leftGroups, rightGroups);
    },
    fromSymbolic(left, right, xValue) {
      const filterTerms = arr => (arr || []).filter(t => t.kind !== 'group');
      const filterGroups = arr => (arr || []).filter(t => t.kind === 'group');
      return AlgebraEngine.fromTermLists(filterTerms(left), filterTerms(right), xValue, filterGroups(left), filterGroups(right));
    },
    toPan(eq, idFactory) {
      return AlgebraEngine.toPanTermLists(eq, idFactory);
    },
    toSymbolic(eq, idFactory) {
      return AlgebraEngine.toSymbolicTermLists(eq, idFactory);
    }
  };

  const {
    gcd, lcm, simplifyFrac, makeFrac, addFrac, subFrac, mulFrac, divFrac,
    negFrac, eqFrac, isZeroFrac, isOneFrac, fracToFloat, formatFrac, formatXTerm
  } = AlgebraEngine;

  function formatExpression(xFrac, uFrac, options = {}) {
    return AlgebraEngine.formatSide(xFrac, uFrac, options);
  }

  function closeNotebookPanel() {
    document.getElementById('notebook-panel').classList.remove('open');
    const bd = document.getElementById('notebook-backdrop');
    if (bd) bd.classList.remove('open');
  }

  let lastIsMob = window.innerWidth <= 900;

  function checkResponsiveUI() {
    const isMob = window.innerWidth <= 900;
    const breakpointChanged = isMob !== lastIsMob;
    lastIsMob = isMob;

    document.getElementById('btn-close-notebook').style.display = isMob ? 'flex' : 'none';
    document.querySelector('.trash-text-mobile').style.display = isMob ? 'inline' : 'none';
    if (!isMob) closeNotebookPanel();

    if (typeof activeDrag !== 'undefined' && !activeDrag && typeof portalPill !== 'undefined' && portalPill && typeof getDefaultPortalText === 'function') {
      portalPill.textContent = getDefaultPortalText();
    }

    if (typeof lastStageW !== 'undefined') lastStageW = 0;
    if (typeof lastStageH !== 'undefined') lastStageH = 0;

    if (breakpointChanged && typeof renderAll === 'function') {
      renderAll();
    }
    if (typeof updateGeometry === 'function' && typeof currentAngle !== 'undefined') {
      updateGeometry(currentAngle);
    }
    if (typeof wakePhysicsLoop === 'function') {
      wakePhysicsLoop();
    }
    notifyStreamlitFrameHeight();
  }

  window.addEventListener('resize', checkResponsiveUI);
  window.addEventListener('orientationchange', () => {
    setTimeout(checkResponsiveUI, 60);
    setTimeout(checkResponsiveUI, 220);
  });
  if (window.visualViewport) {
    window.visualViewport.addEventListener('resize', checkResponsiveUI);
  }
  if (typeof ResizeObserver !== 'undefined') {
    const stageEl = document.getElementById('stage');
    if (stageEl) {
      new ResizeObserver(() => checkResponsiveUI()).observe(stageEl);
    }
    if (document.body) {
      new ResizeObserver(() => notifyStreamlitFrameHeight()).observe(document.body);
    }
  }
  function toggleNotebook() {
    const panel = document.getElementById('notebook-panel');
    const bd = document.getElementById('notebook-backdrop');
    const willOpen = !panel.classList.contains('open');
    panel.classList.toggle('open', willOpen);
    if (bd) bd.classList.toggle('open', willOpen);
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
    crateOpen: () => {
      playTone(392.00, 'triangle', 0.10, 0.12, 0);
      playTone(523.25, 'triangle', 0.12, 0.12, 0.06);
      playTone(659.25, 'triangle', 0.16, 0.13, 0.12);
    },
    substitute: () => {
      playTone(440.00, 'sine', 0.11, 0.11, 0);
      playTone(554.37, 'sine', 0.12, 0.11, 0.08);
      playTone(659.25, 'triangle', 0.18, 0.13, 0.16);
    },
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
    x_val: makeFrac(3, 1),
    lx: makeFrac(2, 1),
    lu: makeFrac(2, 1),
    rx: makeFrac(0, 1),
    ru: makeFrac(8, 1),
    leftGroups: [{ factor: makeFrac(2, 1), innerX: makeFrac(1, 1), innerU: makeFrac(1, 1) }],
    rightGroups: [],
    freeLx: makeFrac(0, 1),
    freeLu: makeFrac(0, 1),
    freeRx: makeFrac(0, 1),
    freeRu: makeFrac(8, 1)
  };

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
    if (isZeroFrac(dx)) return false;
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
    {
      title: "Nivel 9/10: Paréntesis (Propiedad Distributiva)",
      skill: "Abrir caja agrupada 2·(x + 1)",
      x_val: makeFrac(3),
      lx: makeFrac(2), lu: makeFrac(2), rx: makeFrac(0), ru: makeFrac(8),
      leftGroups: [{ factor: makeFrac(2), innerX: makeFrac(1), innerU: makeFrac(1) }],
      rightGroups: [],
      freeLx: makeFrac(0), freeLu: makeFrac(0), freeRx: makeFrac(0), freeRu: makeFrac(8)
    },
    { title: "Nivel 10/10: Maestro del Álgebra", skill: "Síntesis integral entera", x_val: makeFrac(-4), lx: makeFrac(3), lu: makeFrac(-2), rx: makeFrac(1), ru: makeFrac(-10) }
  ];

  const TRAP_EQUATIONS = [
    { title: "Trampa 1/8: Coeficiente negativo (-2x = 8)", skill: "Dividir entre negativo (-2)", x_val: makeFrac(-4), lx: makeFrac(-2), lu: makeFrac(0), rx: makeFrac(0), ru: makeFrac(8) },
    { title: "Trampa 2/8: Incógnita a la derecha (7 = 2x + 1)", skill: "Despejar x en el lado derecho", x_val: makeFrac(3), lx: makeFrac(0), lu: makeFrac(7), rx: makeFrac(2), ru: makeFrac(1) },
    { title: "Trampa 3/8: Restar un término negativo (x - 4 = -7)", skill: "Signos al pasar -4 al otro lado", x_val: makeFrac(-3), lx: makeFrac(1), lu: makeFrac(-4), rx: makeFrac(0), ru: makeFrac(-7) },
    { title: "Trampa 4/8: X negativa a ambos lados (2x + 3 = 5x - 3)", skill: "Agrupar x sin perder el signo", x_val: makeFrac(2), lx: makeFrac(2), lu: makeFrac(3), rx: makeFrac(5), ru: makeFrac(-3) },
    { title: "Trampa 5/8: Coeficiente -1 (-x + 5 = 4)", skill: "Cambiar signo cuando queda -x", x_val: makeFrac(1), lx: makeFrac(-1), lu: makeFrac(5), rx: makeFrac(0), ru: makeFrac(4) },
    {
      title: "Trampa 6/8: Paréntesis con resta 2(x - 3) = 4",
      skill: "Abrir caja agrupada antes de despejar",
      x_val: makeFrac(5),
      lx: makeFrac(2), lu: makeFrac(-6), rx: makeFrac(0), ru: makeFrac(4),
      leftGroups: [{ factor: makeFrac(2), innerX: makeFrac(1), innerU: makeFrac(-3) }],
      rightGroups: [],
      freeLx: makeFrac(0), freeLu: makeFrac(0), freeRx: makeFrac(0), freeRu: makeFrac(4)
    },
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
    "🌱 Equilibrio",
    "🎈 Globos Negativos",
    "⚖️ Coeficientes",
    "🔄 Dos Platillos",
    "🧩 Simplificación",
    "⚡ Signos en x",
    "🪞 Espejo",
    "➖ X negativas",
    "📦 Distributiva",
    "👑 Maestro"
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

  let profile = loadSavedProfile();
  academyIndex = profile.academyIndex || 0;
  fractionIndex = profile.fractionIndex || 0;
  trapIndex = profile.trapIndex || 0;

  let highestLevelReached = profile.level;
  let lastCelebratedLevel = profile.level;

  let toastTimer = null;
  function showToast(msg, isLesson = false, duration = 2600) {
    const sb = document.getElementById('sub-banner-pill');
    if (sb && sb.style.display !== 'none') sb.style.display = 'none';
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

  function celebrateLevelUpInVictory(newLvl, skillText) {
    sfx.levelUp();
    const w = fxCanvas.width || window.innerWidth;
    const h = fxCanvas.height || window.innerHeight;
    const pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a855f7', '#ffffff'];
    spawnParticles(w * 0.25, h * 0.35, pal, 55, 10);
    spawnParticles(w * 0.5, h * 0.25, pal, 60, 11);
    spawnParticles(w * 0.75, h * 0.35, pal, 55, 10);
    return {
      newLvl,
      rank: getLevelBadge(newLvl),
      skillText
    };
  }

  function addXP(amount) {
    profile.xp += amount;
    while (profile.xp >= POINTS_PER_LEVEL) {
      profile.xp -= POINTS_PER_LEVEL;
      profile.level++;
    }
    if (profile.level > highestLevelReached) {
      highestLevelReached = profile.level;
    }
    const isNewLevelReached = profile.level > lastCelebratedLevel;
    if (isNewLevelReached) {
      lastCelebratedLevel = profile.level;
    }
    saveProfileToStorage();
    updateProfileHUD();
    if (isNewLevelReached) {
      const skillUnlocked = getCampaignStructureLabel(profile.level).replace(/^Nivel \d+\/\d+ ·\s*/i, '');
      return celebrateLevelUpInVictory(profile.level, skillUnlocked);
    }
    return null;
  }

  function getCampaignStructureLabel(level) {
    if (level === 1) return "Nivel 1/10 · 🌱 Equilibrio: x + b = c";
    if (level === 2) return "Nivel 2/10 · 🎈 Globos Negativos: x - b = c";
    if (level === 3) return "Nivel 3/10 · ⚖️ Coeficientes: ax + b = c";
    if (level === 4) return "Nivel 4/10 · 🔄 Dos Platillos: ax + b = dx + e";
    if (level === 5) return "Nivel 5/10 · 🧩 Simplificación en un mismo platillo";
    if (level === 6) return "Nivel 6/10 · ⚡ Signos en x: -ax + b = c ó b - ax = c";
    if (level === 7) return "Nivel 7/10 · 🪞 Espejo: x a la derecha";
    if (level === 8) return "Nivel 8/10 · ➖ X negativas (x < 0)";
    if (level === 9) return "Nivel 9/10 · 📦 Distributiva: a(x + b) = c";
    return "Nivel " + level + " · 👑 Maestro: Repertorio integral";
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
    document.getElementById('solve-x-input').blur();
    document.getElementById('solve-prompt-bar').style.display = 'none';

    if (mode === 'academy') {
      ribbon.textContent = "🎓 ACADEMIA GUIADA";
      title.textContent = "¡Modo completado!";
      badge.textContent = "Nivel " + ACADEMY_LEVELS.length + "/" + ACADEMY_LEVELS.length + " · 100% superado";
      desc.textContent = "Has completado los " + ACADEMY_LEVELS.length + " niveles progresivos de la Academia Guiada, desde las primeras pesas hasta las ecuaciones con signos negativos.";
    } else {
      ribbon.textContent = "🪤 ERRORES FRECUENTES";
      title.textContent = "¡Modo completado!";
      badge.textContent = "Trampa " + TRAP_EQUATIONS.length + "/" + TRAP_EQUATIONS.length + " · 100% superado";
      desc.textContent = "Has superado las " + TRAP_EQUATIONS.length + " trampas algebraicas clásicas sin caer en los errores típicos de signo y despeje.";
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

  let draftCustom = { lx: makeFrac(2), lu: makeFrac(2), rx: makeFrac(0), ru: makeFrac(8) };
  let parsedValidEq = {
    x_val: makeFrac(3, 1),
    lx: makeFrac(2), lu: makeFrac(2), rx: makeFrac(0), ru: makeFrac(8),
    leftGroups: [{ factor: makeFrac(2), innerX: makeFrac(1), innerU: makeFrac(1) }],
    rightGroups: [],
    freeLx: makeFrac(0), freeLu: makeFrac(0), freeRx: makeFrac(0), freeRu: makeFrac(8),
    rawText: '2(x + 1) = 8'
  };

  function parseScalarOrDecimalToken(numStr) {
    if (!numStr) return null;
    numStr = String(numStr).trim().replace(/,/g, '.');
    if (numStr.includes('/')) {
      const parts = numStr.split('/');
      if (parts.length !== 2) return null;
      const numF = parseScalarOrDecimalToken(parts[0]);
      const denF = parseScalarOrDecimalToken(parts[1]);
      if (!numF || !denF || denF.num === 0) return null;
      return divFrac(numF, denF);
    }
    const m = numStr.match(/^([+\-]?)(\d+(?:\.\d+)?|\.\d+)$/);
    if (!m) return null;
    const sign = m[1] === '-' ? -1 : 1;
    const raw = m[2];
    if (raw.includes('.')) {
      const [intPart, decPart] = raw.split('.');
      if (!decPart || decPart.length > 6) return null;
      const scale = Math.pow(10, decPart.length);
      const totalNum = (parseInt(intPart || '0', 10) * scale) + parseInt(decPart, 10);
      return makeFrac(sign * totalNum, scale);
    }
    const n = parseInt(raw, 10);
    if (isNaN(n)) return null;
    return makeFrac(sign * n, 1);
  }

  function parseFracToken(numStr) {
    return parseScalarOrDecimalToken(numStr);
  }

  function parseLinearAtom(tok) {
    if (!tok) return null;
    const xCount = (tok.match(/x/g) || []).length;
    if (xCount > 1) return null;
    if (xCount === 1) {
      const mFracX = tok.match(/^([+\-]?(?:\d+(?:\.\d+)?|\.\d+)?)x\/([+\-]?(?:\d+(?:\.\d+)?|\.\d+))$/);
      if (mFracX) {
        const coefStr = mFracX[1];
        const denF = parseScalarOrDecimalToken(mFracX[2]);
        if (!denF || denF.num === 0) return null;
        let numF = makeFrac(1, 1);
        if (coefStr === '-') numF = makeFrac(-1, 1);
        else if (coefStr !== '' && coefStr !== '+') {
          numF = parseScalarOrDecimalToken(coefStr);
          if (!numF) return null;
        }
        return { x: divFrac(numF, denF), u: makeFrac(0, 1) };
      }
      const mParenX = tok.match(/^([+\-]?)\(([+\-]?[0-9./]+)\)x$/);
      if (mParenX) {
        const outerSign = mParenX[1] === '-' ? -1 : 1;
        const innerF = parseScalarOrDecimalToken(mParenX[2]);
        if (!innerF) return null;
        return { x: mulFrac(makeFrac(outerSign, 1), innerF), u: makeFrac(0, 1) };
      }
      if (tok.indexOf('x') !== tok.length - 1) return null;
      const coefPart = tok.slice(0, -1);
      if (coefPart === '+' || coefPart === '') return { x: makeFrac(1, 1), u: makeFrac(0, 1) };
      if (coefPart === '-') return { x: makeFrac(-1, 1), u: makeFrac(0, 1) };
      const f = parseScalarOrDecimalToken(coefPart);
      if (!f) return null;
      return { x: f, u: makeFrac(0, 1) };
    } else {
      const mParenU = tok.match(/^([+\-]?)\(([+\-]?[0-9./]+)\)$/);
      if (mParenU) {
        const outerSign = mParenU[1] === '-' ? -1 : 1;
        const innerF = parseScalarOrDecimalToken(mParenU[2]);
        if (!innerF) return null;
        return { x: makeFrac(0, 1), u: mulFrac(makeFrac(outerSign, 1), innerF) };
      }
      const f = parseScalarOrDecimalToken(tok);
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
    let clean = sideStr.replace(/\s+/g, '').replace(/,/g, '.').replace(/\*/g, '').toLowerCase();
    if (!clean) return null;
    if (!/^[0-9.x+\-\/()]+$/.test(clean)) return null;
    if (/\)\s*\(/.test(clean) || /\)x/.test(clean) || /\/[^0-9.+\-]/.test(clean)) return null;

    const groups = [];
    let working = clean;
    let guard = 0;

    while (working.includes('(') && guard < 12) {
      guard++;
      const mGroup = working.match(/([+\-]?(?:[0-9.]+(?:\/[0-9.]+)?)?)\(([^()]+)\)(?:\/([0-9.]+))?(x)?/);
      if (!mGroup) return null;
      const multStr = mGroup[1];
      const innerStr = mGroup[2];
      const divStr = mGroup[3];
      const trailingX = mGroup[4];

      let factor = makeFrac(1, 1);
      if (multStr === '-') factor = makeFrac(-1, 1);
      else if (multStr === '+' || multStr === '') factor = makeFrac(1, 1);
      else {
        const mf = parseScalarOrDecimalToken(multStr);
        if (!mf) return null;
        factor = mf;
      }
      if (divStr) {
        const df = parseScalarOrDecimalToken(divStr);
        if (!df || df.num === 0) return null;
        factor = divFrac(factor, df);
      }

      const innerParsed = parseFlatLinearExpr(innerStr);
      if (!innerParsed) return null;

      if (trailingX) {
        if (innerParsed.xTotal.num !== 0) return null;
        innerParsed.xTotal = innerParsed.uTotal;
        innerParsed.uTotal = makeFrac(0, 1);
      }

      const isDistributiveGroup =
        !trailingX &&
        !isZeroFrac(factor) &&
        !isZeroFrac(innerParsed.xTotal) &&
        !isZeroFrac(innerParsed.uTotal) &&
        Math.abs(fracToFloat(factor)) <= 8;

      if (isDistributiveGroup) {
        groups.push({
          factor,
          innerX: innerParsed.xTotal,
          innerU: innerParsed.uTotal
        });
        working = working.slice(0, mGroup.index) + '+0' + working.slice(mGroup.index + mGroup[0].length);
      } else {
        const expandedX = mulFrac(factor, innerParsed.xTotal);
        const expandedU = mulFrac(factor, innerParsed.uTotal);
        let expandedStr = '';
        if (expandedX.num !== 0) expandedStr += (expandedX.num > 0 ? '+' : '') + formatFrac(expandedX) + 'x';
        if (expandedU.num !== 0) expandedStr += (expandedU.num > 0 ? '+' : '') + formatFrac(expandedU);
        if (!expandedStr) expandedStr = '+0';
        working = working.slice(0, mGroup.index) + expandedStr + working.slice(mGroup.index + mGroup[0].length);
      }
    }

    if (working.includes('(') || working.includes(')')) return null;
    working = working.replace(/\+\-/g, '-').replace(/\-\-/g, '+').replace(/\+\+/g, '+').replace(/\-\+/g, '-');
    const freeParsed = parseFlatLinearExpr(working);
    if (!freeParsed) return null;

    let xTotal = freeParsed.xTotal;
    let uTotal = freeParsed.uTotal;
    for (const g of groups) {
      xTotal = addFrac(xTotal, mulFrac(g.factor, g.innerX));
      uTotal = addFrac(uTotal, mulFrac(g.factor, g.innerU));
    }

    return {
      xTotal,
      uTotal,
      freeX: freeParsed.xTotal,
      freeU: freeParsed.uTotal,
      groups
    };
  }

  function validateAndPreviewCustom(lx, lu, rx, ru, leftGroups = [], rightGroups = [], freeLx = null, freeLu = null, freeRx = null, freeRu = null) {
    const previewEq = document.getElementById('custom-preview-eq');
    const previewStatus = document.getElementById('custom-preview-status');
    const applyBtn = document.getElementById('btn-apply-custom');

    const fLx = freeLx !== null ? freeLx : lx;
    const fLu = freeLu !== null ? freeLu : lu;
    const fRx = freeRx !== null ? freeRx : rx;
    const fRu = freeRu !== null ? freeRu : ru;

    const leftPreviewStr = AlgebraEngine.formatSideWithGroups(fLx, fLu, leftGroups);
    const rightPreviewStr = AlgebraEngine.formatSideWithGroups(fRx, fRu, rightGroups);
    previewEq.textContent = leftPreviewStr + " = " + rightPreviewStr;

    if (Math.abs(fracToFloat(lx)) > 12 || Math.abs(fracToFloat(rx)) > 12 || Math.abs(fracToFloat(lu)) > 16 || Math.abs(fracToFloat(ru)) > 16) {
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = '⚠️ Usa valores más pequeños (máx. 12x y 16 unidades) para que quepan en el platillo';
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

    if (isZeroFrac(dx)) {
      previewStatus.style.color = '#fb7185';
      previewStatus.textContent = isZeroFrac(du)
        ? '🚫 No se permiten identidades infinitas (0 = 0): debe quedar alguna x sin cancelar'
        : '🚫 No se permiten ecuaciones sin solución (0x ≠ 0): las x se anulan en ambos lados';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    const sol = divFrac(du, dx);
    previewStatus.style.color = '#34d399';
    const groupHint = (leftGroups.length + rightGroups.length) > 0 ? " · 📦 Con caja distributiva" : "";
    previewStatus.textContent = '✅ Ecuación posible' + groupHint;
    applyBtn.disabled = false;
    parsedValidEq = {
      x_val: sol,
      lx, lu, rx, ru,
      leftGroups, rightGroups,
      freeLx: fLx, freeLu: fLu, freeRx: fRx, freeRu: fRu
    };
  }

  function syncStepperUI() {
    document.getElementById('val-lx').textContent = formatFrac(draftCustom.lx) + "x";
    document.getElementById('val-lu').textContent = formatFrac(draftCustom.lu, true);
    document.getElementById('val-rx').textContent = formatFrac(draftCustom.rx) + "x";
    document.getElementById('val-ru').textContent = formatFrac(draftCustom.ru, true);
    validateAndPreviewCustom(draftCustom.lx, draftCustom.lu, draftCustom.rx, draftCustom.ru);
  }

  function parseAndValidateInputString(raw) {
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
      previewStatus.textContent = '⚠️ Solo ecuaciones lineales (ej. 2(x + 1) = 8, 0,5x, 1/2x; sin x² ni (x)(x))';
      applyBtn.disabled = true;
      parsedValidEq = null;
      return;
    }

    draftCustom = { lx: leftParsed.xTotal, lu: leftParsed.uTotal, rx: rightParsed.xTotal, ru: rightParsed.uTotal };
    validateAndPreviewCustom(
      leftParsed.xTotal, leftParsed.uTotal,
      rightParsed.xTotal, rightParsed.uTotal,
      leftParsed.groups, rightParsed.groups,
      leftParsed.freeX, leftParsed.freeU,
      rightParsed.freeX, rightParsed.freeU
    );
  }

  function openCustomBuilder() {
    const input = document.getElementById('custom-eq-input');
    const hasGroups = (customEqData.leftGroups && customEqData.leftGroups.length > 0) || (customEqData.rightGroups && customEqData.rightGroups.length > 0);
    if (hasGroups) {
      const fLx = customEqData.freeLx || makeFrac(0);
      const fLu = customEqData.freeLu || makeFrac(0);
      const fRx = customEqData.freeRx || makeFrac(0);
      const fRu = customEqData.freeRu || makeFrac(0);
      input.value = AlgebraEngine.formatSideWithGroups(fLx, fLu, customEqData.leftGroups) + " = " + AlgebraEngine.formatSideWithGroups(fRx, fRu, customEqData.rightGroups);
    } else {
      input.value = formatExpression(customEqData.lx, customEqData.lu) + " = " + formatExpression(customEqData.rx, customEqData.ru);
    }
    draftCustom = {
      lx: makeFrac(customEqData.lx.num, customEqData.lx.den),
      lu: makeFrac(customEqData.lu.num, customEqData.lu.den),
      rx: makeFrac(customEqData.rx.num, customEqData.rx.den),
      ru: makeFrac(customEqData.ru.num, customEqData.ru.den)
    };
    parseAndValidateInputString(input.value);
    document.getElementById('custom-modal').style.display = 'flex';
    setTimeout(() => { input.focus(); input.select(); }, 80);
  }

  document.getElementById('custom-eq-input').addEventListener('input', e => {
    parseAndValidateInputString(e.target.value);
  });

  document.getElementById('custom-eq-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') {
      const applyBtn = document.getElementById('btn-apply-custom');
      if (applyBtn && !applyBtn.disabled) {
        e.preventDefault();
        applyBtn.click();
      }
    } else if (e.key === 'Escape') {
      document.getElementById('custom-modal').style.display = 'none';
    }
  });

  document.querySelectorAll('.custom-preset-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const input = document.getElementById('custom-eq-input');
      input.value = chip.dataset.preset;
      parseAndValidateInputString(input.value);
      input.focus();
    });
  });

  document.getElementById('tab-write').addEventListener('click', () => {
    document.getElementById('tab-write').classList.add('active');
    document.getElementById('tab-steppers').classList.remove('active');
    document.getElementById('panel-write').style.display = 'block';
    document.getElementById('panel-steppers').style.display = 'none';
    const val = formatExpression(draftCustom.lx, draftCustom.lu) + " = " + formatExpression(draftCustom.rx, draftCustom.ru);
    document.getElementById('custom-eq-input').value = val;
    parseAndValidateInputString(val);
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
      ru: parsedValidEq.ru,
      leftGroups: parsedValidEq.leftGroups || [],
      rightGroups: parsedValidEq.rightGroups || [],
      freeLx: parsedValidEq.freeLx || makeFrac(0),
      freeLu: parsedValidEq.freeLu || makeFrac(0),
      freeRx: parsedValidEq.freeRx || makeFrac(0),
      freeRu: parsedValidEq.freeRu || makeFrac(0)
    };
    currentMode = 'custom';
    document.getElementById('custom-modal').style.display = 'none';
    document.getElementById('splash-screen').classList.add('hidden');
    applyEquationToBoard(customEqData);
    const hasGroups = (customEqData.leftGroups.length + customEqData.rightGroups.length) > 0;
    if (hasGroups) {
      showToast("📦 Toca o haz clic en la caja agrupada para aplicar la propiedad distributiva", true, 3400);
    } else {
      showToast("🛠️ Ecuación cargada: " + formatExpression(customEqData.lx, customEqData.lu) + " = " + formatExpression(customEqData.rx, customEqData.ru));
    }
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
    notifyStreamlitFrameHeight();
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

  function stopEquationTimer() {
    if (timerIntervalId) {
      clearInterval(timerIntervalId);
      timerIntervalId = null;
    }
    stopSurpriseRushMusic();
    hideFinalCountdown();
  }

  document.getElementById('btn-lobby').addEventListener('click', () => {
    stopEquationTimer();
    closeNotebookPanel();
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
  document.getElementById('btn-close-notebook').addEventListener('click', closeNotebookPanel);
  document.getElementById('notebook-backdrop').addEventListener('click', closeNotebookPanel);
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
  let state = { xValue: makeFrac(1, 1), left: [], right: [], leftGroups: [], rightGroups: [] };
  let isSubstitutingVisual = false;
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

  function handleTimeExpired() {
    if (alreadyScored || surpriseTimeoutHandled) return;
    surpriseTimeoutHandled = true;
    alreadyScored = true;
    clearInterval(timerIntervalId);
    stopSurpriseRushMusic();
    hideFinalCountdown();

    profile.streak = 0;
    saveProfileToStorage();
    updateProfileHUD();
    sfx.boom();

    const solStr = formatFrac(state.xValue);
    document.getElementById('solve-x-input').blur();
    document.getElementById('solve-prompt-bar').style.display = 'none';
    document.getElementById('op-dialog-overlay').style.display = 'none';
    closeNotebookPanel();

    const solvedPan = EquationState.toPan(
      { lx: makeFrac(1, 1), lu: makeFrac(0, 1), rx: makeFrac(0, 1), ru: state.xValue },
      () => nextId++
    );
    state.left = solvedPan.left;
    state.right = solvedPan.right;
    state.leftGroups = [];
    state.rightGroups = [];
    renderAll();
    recordVerificationSteps(state.xValue);

    const modalCard = document.getElementById('victory-modal-card');
    const lvlBanner = document.getElementById('victory-levelup-banner');
    if (modalCard) modalCard.classList.remove('levelup-celebration');
    if (lvlBanner) lvlBanner.style.display = 'none';

    document.getElementById('victory-stars').textContent = '⏱️';
    document.getElementById('victory-kicker').textContent = isSurpriseChallenge
      ? "¡Tiempo Agotado en la Partida Sorpresa!"
      : "¡Se acabó el tiempo!";
    document.getElementById('victory-sol').textContent = "Solución: x = " + solStr;
    const decEl = document.getElementById('victory-dec');
    if (decEl) {
      if (state.xValue.den > 1) {
        decEl.style.display = 'block';
        decEl.textContent = "Forma decimal: x = " + fracToFloat(state.xValue).toFixed(3).replace(/\.?0+$/, '').replace('.', ',');
      } else {
        decEl.style.display = 'none';
      }
    }
    document.getElementById('vic-stat1-lbl').textContent = "Límite:";
    document.getElementById('vic-time').textContent = isSurpriseChallenge ? "10s" : "60s";
    document.getElementById('vic-stat2-lbl').textContent = "Movimientos:";
    document.getElementById('vic-moves').textContent = String(movesMade);
    document.getElementById('vic-stat3-lbl').textContent = "Puntuación:";
    document.getElementById('vic-xp').textContent = "0 pts";

    const continueBtn = document.getElementById('btn-continue');
    if (continueBtn) {
      continueBtn.textContent = "Siguiente Reto ➔ (Enter)";
    }

    showToast("⏱️ ¡Se acabó el tiempo! Solución: x = " + solStr, true, 3200);
    document.getElementById('victory-overlay').style.display = 'flex';
    setTimeout(() => { if (continueBtn) continueBtn.focus(); }, 60);
  }

  function isSplashVisible() {
    const splash = document.getElementById('splash-screen');
    return Boolean(splash && !splash.classList.contains('hidden'));
  }

  function updateTimerHUD() {
    if (isSplashVisible() || isUntimedLearningMode()) {
      hideFinalCountdown();
      return;
    }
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

    if (remaining === 0 && !alreadyScored) {
      handleTimeExpired();
    }
  }

  function startEquationTimer() {
    stopEquationTimer();
    surpriseTimeoutHandled = false;
    equationStartTime = Date.now();
    if (isSplashVisible() || isUntimedLearningMode()) {
      return;
    }
    updateTimerHUD();
    if (isSurpriseChallenge) {
      startSurpriseRushMusic();
    }
    timerIntervalId = setInterval(() => {
      if (!alreadyScored && !isSplashVisible() && !isUntimedLearningMode()) {
        updateTimerHUD();
      }
    }, 300);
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
      leftGroups: JSON.parse(JSON.stringify(state.leftGroups || [])),
      rightGroups: JSON.parse(JSON.stringify(state.rightGroups || [])),
      stepHistory: JSON.parse(JSON.stringify(stepHistory)),
      movesMade
    });
    document.getElementById('btn-undo').disabled = false;
  }

  function undoLastAction() {
    if (isSubstitutingVisual) return;
    if (currentMode === 'symbolic') { undoSymbolicAction(); return; }
    if (undoStack.length === 0) return;
    const prev = undoStack.pop();
    state.left = prev.left;
    state.right = prev.right;
    state.leftGroups = prev.leftGroups || [];
    state.rightGroups = prev.rightGroups || [];
    stepHistory = prev.stepHistory;
    movesMade = prev.movesMade;
    document.getElementById('btn-undo').disabled = undoStack.length === 0;
    renderHistory(); renderAll(); sfx.pop();
  }

  function estimateMinimumAlgebraSteps(eq) {
    if (!eq || !isValidUniqueSolvableEquation(eq)) return 0;
    let steps = 0;
    let cur = AlgebraEngine.simplifyBothSides(eq);

    if ([cur.lx.den, cur.lu.den, cur.rx.den, cur.ru.den].some(d => d > 1)) {
      steps++;
      const mcm = [cur.lx.den, cur.lu.den, cur.rx.den, cur.ru.den].filter(d => d > 1).reduce((a, b) => lcm(a, b), 1);
      cur = AlgebraEngine.mulBothSides(cur, makeFrac(mcm, 1));
    }

    if (!isZeroFrac(cur.lx) && !isZeroFrac(cur.rx)) {
      steps++;
    }
    const netX = subFrac(cur.lx, cur.rx);

    const keepLeft = fracToFloat(cur.lx) >= fracToFloat(cur.rx);
    if (keepLeft) {
      if (!isZeroFrac(cur.lu)) steps++;
    } else {
      if (!isZeroFrac(cur.ru)) steps++;
    }

    if (!isOneFrac(netX) && !eqFrac(netX, makeFrac(-1, 1))) {
      steps++;
    } else if ((keepLeft && netX.num < 0) || (!keepLeft && netX.num > 0)) {
      steps++;
    }
    return steps;
  }

  function buildCampaignCandidateByLevel(level, randInt) {
    let x_val, lx, lu, rx, ru;

    if (level === 1) {
      // Nivel 1: Equilibrio -> x + b = c (b > 0, solución entera positiva)
      x_val = randInt(1, 9);
      lx = 1; rx = 0;
      lu = randInt(1, 8);
      ru = lx * x_val + lu;
    } else if (level === 2) {
      // Nivel 2: Globos Negativos -> x - b = c (globos -1 y pares cero)
      x_val = randInt(1, 10);
      lx = 1; rx = 0;
      lu = randInt(-8, -1);
      ru = lx * x_val + lu;
    } else if (level === 3) {
      // Nivel 3: Coeficientes -> ax + b = c (a in {2, 3, 4})
      x_val = randInt(1, 8);
      lx = randInt(2, 4); rx = 0;
      lu = randInt(-7, 8);
      if (lu === 0) lu = randInt(1, 6);
      ru = lx * x_val + lu;
    } else if (level === 4) {
      // Nivel 4: Dos Platillos -> ax + b = dx + e (x a ambos lados)
      x_val = randInt(1, 8);
      lx = randInt(2, 5);
      rx = randInt(1, 4);
      if (lx === rx) lx++;
      lu = randInt(-7, 7);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 5) {
      // Nivel 5: Simplificación -> Términos repetidos en un mismo platillo antes de despejar
      x_val = randInt(1, 8);
      const simplifyOnLeft = Math.random() < 0.65;
      if (simplifyOnLeft) {
        const netLx = randInt(2, 4);
        const rxVal = Math.random() < 0.45 ? 0 : randInt(1, 2);
        const netLu = randInt(-4, 5);
        const ruVal = (netLx - rxVal) * x_val + netLu;
        if (Math.abs(ruVal) > 12) return null;

        let g1x, g1u, fLx, fLu;
        if (Math.random() < 0.5) {
          g1x = randInt(1, netLx - 1);
          g1u = 0;
          fLx = netLx - g1x;
          fLu = netLu;
        } else {
          g1x = 0;
          const extraU = randInt(1, 3);
          const sign = Math.random() < 0.5 ? 1 : -1;
          g1u = sign * extraU;
          fLx = netLx;
          fLu = netLu - g1u;
        }
        if (Math.abs(g1u) + Math.abs(fLu) > 10 || (g1x === 0 && g1u === 0) || (fLx === 0 && fLu === 0)) return null;
        return {
          x_val: makeFrac(x_val, 1),
          lx: makeFrac(netLx, 1),
          lu: makeFrac(netLu, 1),
          rx: makeFrac(rxVal, 1),
          ru: makeFrac(ruVal, 1),
          leftGroups: [{ factor: makeFrac(1, 1), innerX: makeFrac(g1x, 1), innerU: makeFrac(g1u, 1) }],
          rightGroups: [],
          freeLx: makeFrac(fLx, 1),
          freeLu: makeFrac(fLu, 1),
          freeRx: makeFrac(rxVal, 1),
          freeRu: makeFrac(ruVal, 1)
        };
      } else {
        const lxVal = randInt(2, 4);
        const rxVal = Math.random() < 0.5 ? 0 : 1;
        const luVal = randInt(-3, 4);
        const netRu = (lxVal - rxVal) * x_val + luVal;
        if (Math.abs(netRu) > 11) return null;
        const extraU = randInt(1, 3) * (Math.random() < 0.5 ? 1 : -1);
        const fRu = netRu - extraU;
        if (Math.abs(fRu) > 10 || fRu === 0) return null;
        return {
          x_val: makeFrac(x_val, 1),
          lx: makeFrac(lxVal, 1),
          lu: makeFrac(luVal, 1),
          rx: makeFrac(rxVal, 1),
          ru: makeFrac(netRu, 1),
          leftGroups: [],
          rightGroups: [{ factor: makeFrac(1, 1), innerX: makeFrac(0, 1), innerU: makeFrac(extraU, 1) }],
          freeLx: makeFrac(lxVal, 1),
          freeLu: makeFrac(luVal, 1),
          freeRx: makeFrac(rxVal, 1),
          freeRu: makeFrac(fRu, 1)
        };
      }
    } else if (level === 6) {
      // Nivel 6: Signos en x -> -ax + b = c ó b - ax = c (globos -x e inversión de signos)
      x_val = randInt(1, 8);
      const a = randInt(1, 3);
      lx = -a;
      rx = 0;
      lu = randInt(1, 9);
      ru = lx * x_val + lu;
    } else if (level === 7) {
      // Nivel 7: Espejo -> c = ax + b ó dx + e = ax + b (x a la derecha)
      x_val = randInt(1, 8);
      if (Math.random() < 0.55) {
        lx = 0;
        rx = randInt(2, 4);
        ru = randInt(-6, 7);
        if (ru === 0) ru = randInt(1, 6);
        lu = rx * x_val + ru;
      } else {
        lx = randInt(1, 2);
        rx = randInt(3, 5);
        ru = randInt(-6, 6);
        lu = (rx - lx) * x_val + ru;
      }
    } else if (level === 8) {
      // Nivel 8: X negativas -> Ecuaciones con resultado negativo (x < 0)
      x_val = randInt(-9, -1);
      if (Math.random() < 0.55) {
        lx = randInt(1, 4);
        rx = 0;
      } else {
        lx = randInt(2, 4);
        rx = randInt(1, 3);
        if (lx === rx) lx++;
      }
      lu = randInt(-5, 9);
      ru = (lx - rx) * x_val + lu;
    } else if (level === 9) {
      // Nivel 9: Distributiva -> a(x + b) = c ó a(x + b) = dx + e (cajas agrupadas)
      x_val = randInt(-5, 7);
      if (x_val === 0) x_val = 3;
      const a = randInt(2, 3);
      const b = randInt(-3, 4) || 2;
      const d = Math.random() < 0.45 ? 0 : randInt(1, 2);
      if (a === d) return null;
      const e = (a - d) * x_val + a * b;
      if (Math.abs(e) > 12) return null;
      return {
        x_val: makeFrac(x_val, 1),
        lx: makeFrac(a, 1),
        lu: makeFrac(a * b, 1),
        rx: makeFrac(d, 1),
        ru: makeFrac(e, 1),
        leftGroups: [{ factor: makeFrac(a, 1), innerX: makeFrac(1, 1), innerU: makeFrac(b, 1) }],
        rightGroups: [],
        freeLx: makeFrac(0, 1),
        freeLu: makeFrac(0, 1),
        freeRx: makeFrac(d, 1),
        freeRu: makeFrac(e, 1)
      };
    } else {
      // Nivel 10+: Maestro -> Repertorio integral (paréntesis, dos lados, signos y soluciones mixtas)
      const variant = randInt(1, 4);
      if (variant === 1) {
        x_val = randInt(-6, 7) || -2;
        const a = Math.random() < 0.35 ? -2 : randInt(2, 3);
        const b = randInt(-3, 3) || -2;
        const d = Math.random() < 0.5 ? 0 : randInt(-2, 2);
        if (a === d) return null;
        const e = (a - d) * x_val + a * b;
        if (Math.abs(e) > 12) return null;
        return {
          x_val: makeFrac(x_val, 1),
          lx: makeFrac(a, 1),
          lu: makeFrac(a * b, 1),
          rx: makeFrac(d, 1),
          ru: makeFrac(e, 1),
          leftGroups: [{ factor: makeFrac(a, 1), innerX: makeFrac(1, 1), innerU: makeFrac(b, 1) }],
          rightGroups: [],
          freeLx: makeFrac(0, 1),
          freeLu: makeFrac(0, 1),
          freeRx: makeFrac(d, 1),
          freeRu: makeFrac(e, 1)
        };
      } else if (variant === 2) {
        x_val = randInt(-8, 8) || -3;
        lx = randInt(-3, 4);
        rx = randInt(-3, 4);
        if (lx === rx || (lx === 0 && rx === 0)) return null;
        lu = randInt(-8, 8);
        ru = (lx - rx) * x_val + lu;
      } else if (variant === 3) {
        x_val = randInt(-7, 7) || 4;
        lx = 0;
        rx = randInt(-4, -2);
        ru = randInt(-8, 8) || 3;
        lu = rx * x_val + ru;
      } else {
        x_val = randInt(-7, 8) || -4;
        lx = randInt(2, 4);
        rx = randInt(-2, 1);
        if (lx === rx) lx++;
        lu = randInt(-9, -1);
        ru = (lx - rx) * x_val + lu;
      }
    }

    if (Math.abs(lu) > 13 || Math.abs(ru) > 13 || Math.abs(lx) > 6 || Math.abs(rx) > 6) return null;
    if (lx === 0 && lu === 0) return null;
    if (rx === 0 && ru === 0) return null;

    return {
      x_val: makeFrac(x_val, 1),
      lx: makeFrac(lx, 1),
      lu: makeFrac(lu, 1),
      rx: makeFrac(rx, 1),
      ru: makeFrac(ru, 1)
    };
  }

  function generateRandomEquation(level) {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    const bucketKey = 'campaign_lvl_' + level;
    let fallbackCandidate = null;

    for (let attempt = 0; attempt < 180; attempt++) {
      const candidate = buildCampaignCandidateByLevel(level, randInt);
      if (!candidate || !isValidUniqueSolvableEquation(candidate)) continue;
      if (!fallbackCandidate) fallbackCandidate = candidate;

      const strictSol = attempt < 110;
      if (!isEquationOrSolutionRepeated(candidate, strictSol, bucketKey)) {
        return candidate;
      }
    }

    if (fallbackCandidate) return fallbackCandidate;
    return {
      x_val: makeFrac(4, 1),
      lx: makeFrac(1, 1),
      lu: makeFrac(3, 1),
      rx: makeFrac(0, 1),
      ru: makeFrac(7, 1)
    };
  }

  function generateRandomFractionEquation() {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    const bucketKey = 'mode_fractions';
    let fallbackCandidate = null;

    for (let attempt = 0; attempt < 180; attempt++) {
      const den = [2, 3, 4][randInt(0, 2)];
      let numX = randInt(-7, 9);
      if (numX === 0 || numX % den === 0) numX = 3;
      const xVal = makeFrac(numX, den);

      let lx, lu, rx, ru;
      if (Math.random() < 0.5) {
        lx = makeFrac(den, 1);
        rx = makeFrac(0, 1);
        lu = makeFrac(randInt(-5, 6), 1);
        ru = addFrac(mulFrac(lx, xVal), lu);
      } else {
        lx = makeFrac(1, den);
        rx = makeFrac(0, 1);
        lu = makeFrac(randInt(-3, 4), 1);
        ru = addFrac(mulFrac(lx, xVal), lu);
      }

      if (Math.abs(fracToFloat(lu)) <= 9 && Math.abs(fracToFloat(ru)) <= 10) {
        const candidate = { x_val: xVal, lx, lu, rx, ru };
        if (!isValidUniqueSolvableEquation(candidate)) continue;
        if (!fallbackCandidate) fallbackCandidate = candidate;
        const strictSol = attempt < 110;
        if (!isEquationOrSolutionRepeated(candidate, strictSol, bucketKey)) {
          return candidate;
        }
      }
    }
    return fallbackCandidate || {
      x_val: makeFrac(3, 2),
      lx: makeFrac(2, 1),
      lu: makeFrac(1, 1),
      rx: makeFrac(0, 1),
      ru: makeFrac(4, 1)
    };
  }

  function expandGroupInPan(side, groupId) {
    if (isSubstitutingVisual) return;
    const listKey = side === 'left' ? 'leftGroups' : 'rightGroups';
    const groups = state[listKey] || [];
    const idx = groups.findIndex(g => g.id === groupId);
    if (idx === -1) return;

    const grp = groups[idx];
    const crateEl = document.querySelector(`.grouped-crate[data-group-id="${groupId}"]`);

    const applyExpansion = () => {
      saveUndoSnapshot();
      movesMade++;

      const expandedX = mulFrac(grp.factor, grp.innerX);
      const expandedU = mulFrac(grp.factor, grp.innerU);

      groups.splice(idx, 1);
      const xPieces = AlgebraEngine.expandFracToUnits(expandedX, 'x', () => nextId++);
      const uPieces = AlgebraEngine.expandFracToUnits(expandedU, 'u', () => nextId++);
      state[side].push(...xPieces, ...uPieces);

      sfx.crateOpen();
      const groupText = AlgebraEngine.formatGroupTerm(grp, true);
      const distText = AlgebraEngine.formatSide(expandedX, expandedU);
      const sideName = side === 'left' ? 'izquierdo' : 'derecho';
      const msg = grp.factor.num < 0
        ? `🎈 Distributiva con signo negativo: ${groupText} = ${distText}`
        : `📦 Propiedad distributiva (${sideName}): ${groupText} = ${distText}`;
      checkZeroPairsAndCombine(side, msg);
    };

    if (crateEl && !crateEl.classList.contains('opening')) {
      crateEl.classList.add('opening');
      const rect = crateEl.getBoundingClientRect();
      const stageRect = document.getElementById('stage').getBoundingClientRect();
      const cx = rect.left + rect.width / 2 - stageRect.left;
      const cy = rect.top + rect.height / 2 - stageRect.top;
      const burstColors = grp.factor.num < 0
        ? ['#fb7185', '#f472b6', '#fde047', '#ffffff']
        : ['#38bdf8', '#fde047', '#34d399', '#ffffff'];
      spawnParticles(cx, cy, burstColors, 22, 6.5);
      setTimeout(applyExpansion, 240);
    } else {
      applyExpansion();
    }
  }

  function applyEquationToBoard(eq) {
    currentEquation = eq;
    isSubstitutingVisual = false;
    const subBanner = document.getElementById('sub-banner-pill');
    if (subBanner) subBanner.style.display = 'none';
    undoStack = [];
    stepHistory = [];
    movesMade = 0;
    alreadyScored = false;
    document.getElementById('btn-undo').disabled = true;
    document.getElementById('victory-overlay').style.display = 'none';

    const solveInput = document.getElementById('solve-x-input');
    const solveBar = document.getElementById('solve-prompt-bar');
    if (solveInput) {
      solveInput.value = '';
      solveInput.disabled = false;
      solveInput.classList.remove('input-error-flash');
    }
    if (solveBar) {
      solveBar.style.display = 'flex';
      solveBar.classList.remove('isolated', 'input-error-flash');
    }
    document.getElementById('solve-prompt-label').textContent = "🎯 ¿Cuánto vale x?";
    document.getElementById('solve-prompt-prefix').textContent = "x =";

    state.xValue = makeFrac(eq.x_val.num, eq.x_val.den);
    const initialPan = EquationState.toPan(eq, () => nextId++);
    state.left = initialPan.left;
    state.right = initialPan.right;
    state.leftGroups = initialPan.leftGroups || [];
    state.rightGroups = initialPan.rightGroups || [];

    markEquationUsed(eq);
    updateProfileHUD();
    const initDesc = eq.title ? eq.title : (isSurpriseChallenge ? "⚡ Reto Sorpresa (10s)" : "Ecuación inicial");
    recordStep(initDesc, false, true);
    renderAll();

    if ((state.leftGroups.length + state.rightGroups.length) > 0 && eq.title) {
      showToast("📦 " + eq.title + " · Haz clic en la caja para abrir el paréntesis", true, 3200);
    } else if (eq.title) {
      showToast("📘 " + eq.title, true, 2400);
    } else if (isSurpriseChallenge) {
      showToast("⚡ ¡PARTIDA SORPRESA! Tienes 10s para resolver y ganar 100 pts", true, 2800);
    }
    startEquationTimer();
    setTimeout(() => {
      if (solveInput && !isSplashVisible()) solveInput.focus();
    }, 80);
  }

  function loadNextEquation() {
    if (currentMode === 'symbolic') {
      loadNextSymbolicEquation();
      return;
    }
    if (currentMode === 'academy') {
      if (academyIndex >= ACADEMY_LEVELS.length) {
        updateProfileHUD();
        showModeCompletedModal('academy');
        return;
      }
      isSurpriseChallenge = false;
      stopSurpriseRushMusic();
      applyEquationToBoard(ACADEMY_LEVELS[academyIndex]);
    } else if (currentMode === 'fractions') {
      isSurpriseChallenge = false;
      stopSurpriseRushMusic();
      if (fractionIndex < FRACTION_CURRICULUM.length) {
        applyEquationToBoard(FRACTION_CURRICULUM[fractionIndex]);
      } else {
        applyEquationToBoard(generateRandomFractionEquation());
      }
    } else if (currentMode === 'traps') {
      if (trapIndex >= TRAP_EQUATIONS.length) {
        updateProfileHUD();
        showModeCompletedModal('traps');
        return;
      }
      isSurpriseChallenge = false;
      stopSurpriseRushMusic();
      applyEquationToBoard(TRAP_EQUATIONS[trapIndex]);
    } else if (currentMode === 'custom') {
      isSurpriseChallenge = false;
      stopSurpriseRushMusic();
      applyEquationToBoard(customEqData);
    } else {
      const lvl = profile.level;
      levelGamesPlayed[lvl] = (levelGamesPlayed[lvl] || 0) + 1;
      const targetGame = getSurpriseTargetForLevel(lvl);
      const shouldTriggerSurprise = !surpriseTriggeredInLevel[lvl] && levelGamesPlayed[lvl] === targetGame;

      if (shouldTriggerSurprise) {
        surpriseTriggeredInLevel[lvl] = true;
        isSurpriseChallenge = true;
        const surpriseLevel = Math.max(1, lvl - 1);
        applyEquationToBoard(generateRandomEquation(surpriseLevel));
      } else {
        isSurpriseChallenge = false;
        stopSurpriseRushMusic();
        applyEquationToBoard(generateRandomEquation(lvl));
      }
    }
  }

  function getPanTotals(side) {
    let xTotal = makeFrac(0, 1);
    let uTotal = makeFrac(0, 1);
    for (const item of state[side]) {
      const f = makeFrac(item.num, item.den);
      if (item.kind === 'x') xTotal = addFrac(xTotal, f);
      else uTotal = addFrac(uTotal, f);
    }
    const groups = side === 'left' ? (state.leftGroups || []) : (state.rightGroups || []);
    for (const g of groups) {
      xTotal = addFrac(xTotal, mulFrac(g.factor, g.innerX));
      uTotal = addFrac(uTotal, mulFrac(g.factor, g.innerU));
    }
    return { xTotal, uTotal };
  }

  function getPanFreeTotals(side) {
    let xFree = makeFrac(0, 1);
    let uFree = makeFrac(0, 1);
    for (const item of state[side]) {
      const f = makeFrac(item.num, item.den);
      if (item.kind === 'x') xFree = addFrac(xFree, f);
      else uFree = addFrac(uFree, f);
    }
    return { xFree, uFree };
  }

  function getPanDisplayExpression(side, options = {}) {
    const groups = side === 'left' ? (state.leftGroups || []) : (state.rightGroups || []);
    if (groups.length === 0) {
      const totals = getPanTotals(side);
      return AlgebraEngine.formatSide(totals.xTotal, totals.uTotal, options);
    }
    const free = getPanFreeTotals(side);
    return AlgebraEngine.formatSideWithGroups(free.xFree, free.uFree, groups, options);
  }

  function getPanWeight(side) {
    const { xTotal, uTotal } = getPanTotals(side);
    return fracToFloat(xTotal) * fracToFloat(state.xValue) + fracToFloat(uTotal);
  }

  function recordStep(actionDesc, isWarn = false, isInit = false) {
    const leftExpr = getPanDisplayExpression('left');
    const rightExpr = getPanDisplayExpression('right');
    const leftW = getPanWeight('left');
    const rightW = getPanWeight('right');
    const balanced = Math.abs(leftW - rightW) < 0.001;
    const relSign = balanced ? " = " : (leftW > rightW ? " > " : " < ");
    const eqText = leftExpr + relSign + rightExpr;
    if (isInit) stepHistory = [];
    stepHistory.push({ moveNum: movesMade, action: actionDesc, eqText, isWarn });
    renderHistory();
  }

  function renderHistory() {
    const list = document.getElementById('notebook-list');
    document.getElementById('move-count-badge').textContent = movesMade + (movesMade === 1 ? " mov" : " movs");
    list.innerHTML = '';
    stepHistory.forEach((step, idx) => {
      const div = document.createElement('div');
      const extraClass = step.isCheckStep ? ' check-step' : (step.isWarn ? ' warn' : '');
      div.className = 'log-item' + (idx === stepHistory.length - 1 ? ' active' : '') + extraClass;
      if (step.isCheckStep) {
        div.innerHTML =
          `<div class="log-meta">${step.action}</div>` +
          `<div class="log-math">${step.eqText}</div>` +
          `<div class="log-subline"><span class="log-subline-title">${step.subTitle || 'Al sustituir en la ecuación:'}</span>${step.subDetail || ''}</div>`;
      } else {
        div.innerHTML = `<div class="log-meta">${step.moveNum === 0 ? 'Inicio' : 'Paso ' + step.moveNum} · ${step.action}</div><div class="log-math">${step.eqText}</div>`;
      }
      list.appendChild(div);
    });
    list.scrollTop = list.scrollHeight;
  }

  function recordVerificationSteps(xFrac) {
    if (!currentEquation) return;
    const xStr = formatFrac(xFrac);
    const hasCustomGroups =
      (currentEquation.leftGroups && currentEquation.leftGroups.length > 0) ||
      (currentEquation.rightGroups && currentEquation.rightGroups.length > 0);
    const origLeft = hasCustomGroups
      ? AlgebraEngine.formatSideWithGroups(
          currentEquation.freeLx || makeFrac(0, 1),
          currentEquation.freeLu || makeFrac(0, 1),
          currentEquation.leftGroups || []
        )
      : formatExpression(currentEquation.lx, currentEquation.lu);
    const origRight = hasCustomGroups
      ? AlgebraEngine.formatSideWithGroups(
          currentEquation.freeRx || makeFrac(0, 1),
          currentEquation.freeRu || makeFrac(0, 1),
          currentEquation.rightGroups || []
        )
      : formatExpression(currentEquation.rx, currentEquation.ru);

    const formatSubSide = (xCoeff, uCoeff) => {
      if (isZeroFrac(xCoeff)) return formatFrac(uCoeff);
      const xPart = isOneFrac(xCoeff)
        ? xStr
        : (eqFrac(xCoeff, makeFrac(-1, 1)) ? "-(" + xStr + ")" : formatFrac(xCoeff) + "·(" + xStr + ")");
      if (isZeroFrac(uCoeff)) return xPart;
      const uSign = uCoeff.num > 0 ? " + " : " - ";
      return xPart + uSign + formatFrac(makeFrac(Math.abs(uCoeff.num), uCoeff.den));
    };

    const subLeft = formatSubSide(currentEquation.lx, currentEquation.lu);
    const subRight = formatSubSide(currentEquation.rx, currentEquation.ru);
    const evalLeft = formatFrac(AlgebraEngine.evaluateSide({ x: currentEquation.lx, u: currentEquation.lu }, xFrac));
    const evalRight = formatFrac(AlgebraEngine.evaluateSide({ x: currentEquation.rx, u: currentEquation.ru }, xFrac));

    stepHistory.push({
      moveNum: movesMade,
      action: `✅ Comprobación con x = ${xStr}`,
      eqText: `${origLeft} = ${origRight}`,
      subTitle: "Al sustituir y evaluar ambos miembros:",
      subDetail: `${subLeft} = ${subRight}  ⇒  ${evalLeft} = ${evalRight} ✔`,
      isCheckStep: true
    });
    renderHistory();
  }

  function getPanRectCenter(side) {
    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const panRect = document.getElementById('pan-' + side).getBoundingClientRect();
    return { x: panRect.left + panRect.width / 2 - stageRect.left, y: panRect.top + panRect.height / 2 - stageRect.top };
  }

  function getItemVisualProps(item) {
    const f = makeFrac(item.num, item.den);
    if (item.kind === 'x') {
      if (f.den === 1 && f.num === 1) return { cls: 'box-x', label: 'x' };
      if (f.den === 1 && f.num === -1) return { cls: 'box-nx', label: '-x' };
      if (f.num > 0) {
        const lbl = f.num === 1 ? ('x/' + f.den) : (f.num + 'x/' + f.den);
        return { cls: 'box-frac-x', label: lbl };
      } else {
        const absN = Math.abs(f.num);
        const lbl = absN === 1 ? ('-x/' + f.den) : ('-' + absN + 'x/' + f.den);
        return { cls: 'box-frac-nx', label: lbl };
      }
    } else {
      if (f.den === 1 && f.num === 1) return { cls: 'box-pos', label: '+1' };
      if (f.den === 1 && f.num === -1) return { cls: 'box-neg', label: '-1' };
      if (f.num > 0) return { cls: 'box-frac-pos', label: '+' + f.num + '/' + f.den };
      return { cls: 'box-frac-neg', label: f.num + '/' + f.den };
    }
  }

  function createBoxElement(item, source, index) {
    const div = document.createElement('div');
    const vis = getItemVisualProps(item);
    div.className = 'box ' + vis.cls;
    div.textContent = vis.label;
    div.dataset.kind = item.kind;
    div.dataset.num = item.num;
    div.dataset.den = item.den;
    div.dataset.source = source;
    if (index !== undefined) div.dataset.index = index;
    if (item.id !== undefined) div.dataset.id = item.id;

    div.addEventListener('contextmenu', e => {
      e.preventDefault();
      if (source === 'left' || source === 'right') {
        splitBoxToHalves(source, index);
      }
    });
    return div;
  }

  function splitBoxToHalves(side, index) {
    const item = state[side][index];
    if (!item) return;
    const f = makeFrac(item.num, item.den);
    if (f.den >= 4) {
      showToast("ℹ️ Esta ficha ya tiene denominador " + f.den);
      return;
    }
    saveUndoSnapshot();
    movesMade++;
    const halfF = makeFrac(f.num, f.den * 2);
    state[side].splice(index, 1,
      { id: nextId++, kind: item.kind, num: halfF.num, den: halfF.den },
      { id: nextId++, kind: item.kind, num: halfF.num, den: halfF.den }
    );
    sfx.split();
    const lbl = item.kind === 'x' ? formatXTerm(halfF) : formatFrac(halfF, true);
    recordStep("Dividir ficha en dos mitades (" + lbl + ")");
    showToast("✂️ Ficha dividida en dos de " + lbl);
    renderAll();
  }

  function canCombineTwoItems(a, b) {
    if (!a || !b || a.kind !== b.kind) return false;
    const sum = addFrac(makeFrac(a.num, a.den), makeFrac(b.num, b.den));
    if (isZeroFrac(sum)) return true;
    const absSum = Math.abs(fracToFloat(sum));
    return absSum <= 1 && sum.den <= 6;
  }

  function mergeTwoItemsOnPan(side, idxA, idxB) {
    if (idxA === idxB) return false;
    const itemA = state[side][idxA];
    const itemB = state[side][idxB];
    if (!canCombineTwoItems(itemA, itemB)) return false;

    saveUndoSnapshot();
    movesMade++;
    const sum = addFrac(makeFrac(itemA.num, itemA.den), makeFrac(itemB.num, itemB.den));
    const hi = Math.max(idxA, idxB);
    const lo = Math.min(idxA, idxB);
    state[side].splice(hi, 1);
    state[side].splice(lo, 1);

    const pos = getPanRectCenter(side);
    if (isZeroFrac(sum)) {
      sfx.boom();
      spawnParticles(pos.x, pos.y, ['#38bdf8', '#fb7185', '#fde047'], 24, 6);
      recordStep("Par cero anulado en platillo " + (side === 'left' ? 'izquierdo' : 'derecho'));
      showToast("💥 ¡Par cero! Opuestos se anulan (= 0)");
    } else {
      state[side].splice(lo, 0, { id: nextId++, kind: itemA.kind, num: sum.num, den: sum.den });
      sfx.flip();
      spawnParticles(pos.x, pos.y, ['#34d399', '#38bdf8', '#fef08a'], 22, 6);
      const resLabel = itemA.kind === 'x' ? formatXTerm(sum) : formatFrac(sum, true);
      recordStep("Unir fichas en platillo " + (side === 'left' ? 'izquierdo' : 'derecho') + " → " + resLabel);
      showToast("✨ ¡Fichas unidas! Resultado: " + resLabel);
    }
    renderAll();
    return true;
  }

  function autoCombineLikeFractions(side) {
    let changed = true;
    while (changed) {
      changed = false;
      for (let i = 0; i < state[side].length; i++) {
        for (let j = i + 1; j < state[side].length; j++) {
          const a = state[side][i], b = state[side][j];
          if (a.kind === b.kind && a.den > 1 && b.den > 1 && a.den === b.den && (a.num > 0) === (b.num > 0)) {
            const sum = addFrac(makeFrac(a.num, a.den), makeFrac(b.num, b.den));
            if (isOneFrac(sum) || eqFrac(sum, makeFrac(-1, 1))) {
              state[side].splice(j, 1);
              state[side].splice(i, 1, { id: nextId++, kind: a.kind, num: sum.num, den: sum.den });
              changed = true;
              break;
            }
          }
        }
        if (changed) break;
      }
    }
  }

  function checkZeroPairsAndCombine(side, actionDescription) {
    autoCombineLikeFractions(side);
    let posIdx = -1, negIdx = -1;
    for (let i = 0; i < state[side].length; i++) {
      for (let j = i + 1; j < state[side].length; j++) {
        const a = state[side][i], b = state[side][j];
        if (a.kind === b.kind && eqFrac(addFrac(a, b), makeFrac(0, 1))) {
          posIdx = i; negIdx = j; break;
        }
      }
      if (posIdx !== -1) break;
    }

    if (posIdx !== -1 && negIdx !== -1) {
      const containerId = state[side][posIdx].num < 0 ? ('pan-' + side + '-balloons') : ('pan-' + side + '-weights');
      const container2Id = state[side][negIdx].num < 0 ? ('pan-' + side + '-balloons') : ('pan-' + side + '-weights');
      const el1 = document.querySelector(`#${containerId} [data-index="${posIdx}"]`);
      const el2 = document.querySelector(`#${container2Id} [data-index="${negIdx}"]`);
      if (el1) el1.classList.add('annihilating');
      if (el2) el2.classList.add('annihilating');
      sfx.boom();
      const pos = getPanRectCenter(side);
      spawnParticles(pos.x, pos.y, ['#38bdf8', '#fb7185', '#fde047'], 22, 6);

      setTimeout(() => {
        const hi = Math.max(posIdx, negIdx), lo = Math.min(posIdx, negIdx);
        state[side].splice(hi, 1);
        state[side].splice(lo, 1);
        checkZeroPairsAndCombine(side, null);
      }, 310);

      if (actionDescription) recordStep(actionDescription + " → ¡Par cero!");
      renderAll(false);
    } else {
      if (actionDescription) recordStep(actionDescription);
      renderAll(true);
    }
  }

  function renderAll(checkWin = true) {
    const leftExpr = getPanDisplayExpression('left');
    const rightExpr = getPanDisplayExpression('right');
    document.getElementById('eq-left').textContent = leftExpr;
    document.getElementById('eq-right').textContent = rightExpr;

    const leftW = getPanWeight('left');
    const rightW = getPanWeight('right');
    const balanced = Math.abs(leftW - rightW) < 0.001;
    const eqSign = document.getElementById('eq-sign');
    eqSign.textContent = balanced ? "=" : (leftW > rightW ? ">" : "<");
    eqSign.className = "eq-operator " + (balanced ? "op-eq" : "op-neq");

    ['left', 'right'].forEach(side => {
      const groupsNegWrap = document.getElementById('pan-' + side + '-groups-neg');
      const groupsPosWrap = document.getElementById('pan-' + side + '-groups-pos');
      const balloonsWrap = document.getElementById('pan-' + side + '-balloons');
      const weightsWrap = document.getElementById('pan-' + side + '-weights');
      if (groupsNegWrap) groupsNegWrap.innerHTML = '';
      if (groupsPosWrap) groupsPosWrap.innerHTML = '';
      balloonsWrap.innerHTML = '';
      weightsWrap.innerHTML = '';

      const groupsList = side === 'left' ? (state.leftGroups || []) : (state.rightGroups || []);
      groupsList.forEach(grp => {
        const isNegFactor = grp.factor.num < 0;
        const targetGroupsWrap = isNegFactor ? groupsNegWrap : groupsPosWrap;
        if (!targetGroupsWrap) return;

        const crate = document.createElement('div');
        crate.className = 'grouped-crate' + (isNegFactor ? ' neg-outer' : '');
        crate.dataset.groupId = grp.id;
        crate.dataset.side = side;
        const groupLabel = AlgebraEngine.formatGroupTerm(grp, true);
        crate.title = `Haz clic para aplicar la propiedad distributiva: ${groupLabel}`;

        const header = document.createElement('div');
        header.className = 'grouped-crate-header';
        header.innerHTML = `
          <span class="grouped-crate-badge">${groupLabel}</span>
          <span class="grouped-crate-action">📦 Abrir</span>
        `;
        crate.appendChild(header);

        const traysGrid = document.createElement('div');
        traysGrid.className = 'distributive-trays-grid';

        const trayCount = Math.min(6, Math.max(1, Math.abs(Math.round(fracToFloat(grp.factor)))));
        const factorDisplay = formatFrac(grp.factor);
        for (let t = 0; t < trayCount; t++) {
          const tray = document.createElement('div');
          tray.className = 'single-tray';
          const tag = document.createElement('span');
          tag.className = 'tray-tag';
          tag.textContent = trayCount > 1 ? `Bandeja ${t + 1}:` : `${factorDisplay}×`;
          tray.appendChild(tag);

          if (!isZeroFrac(grp.innerX)) {
            const xBadge = document.createElement('span');
            const isXNeg = grp.innerX.num < 0;
            xBadge.className = isXNeg ? 'mini-balloon-x' : 'mini-tile-x';
            xBadge.textContent = formatXTerm(grp.innerX);
            tray.appendChild(xBadge);
          }
          if (!isZeroFrac(grp.innerU)) {
            const uBadge = document.createElement('span');
            const isUNeg = grp.innerU.num < 0;
            uBadge.className = isUNeg ? 'mini-balloon-u' : 'mini-tile-pos';
            uBadge.textContent = formatFrac(grp.innerU, true);
            tray.appendChild(uBadge);
          }
          traysGrid.appendChild(tray);
        }

        crate.appendChild(traysGrid);

        crate.addEventListener('click', (ev) => {
          ev.stopPropagation();
          expandGroupInPan(side, grp.id);
        });
        targetGroupsWrap.appendChild(crate);
      });

      state[side].forEach((item, idx) => {
        const boxEl = createBoxElement(item, side, idx);
        if (item.num < 0) balloonsWrap.appendChild(boxEl);
        else weightsWrap.appendChild(boxEl);
      });
    });

    const totalGroups = (state.leftGroups ? state.leftGroups.length : 0) + (state.rightGroups ? state.rightGroups.length : 0);
    if (totalGroups > 0) {
      portalPill.textContent = "📦 Toca cada caja agrupada para abrir el paréntesis (propiedad distributiva)";
    } else if (!activeDrag) {
      portalPill.textContent = getDefaultPortalText();
    }

    const eqNow = EquationState.fromPan(state.left, state.right, state.xValue, state.leftGroups, state.rightGroups);
    const hasGroupsNow = (state.leftGroups.length + state.rightGroups.length) > 0;
    const isIsolated = !hasGroupsNow && AlgebraEngine.isSolvedForX(eqNow);
    const solveBar = document.getElementById('solve-prompt-bar');
    if (solveBar && solveBar.style.display !== 'none') {
      solveBar.classList.toggle('isolated', isIsolated);
    }

    updateProfileHUD();
    if (checkWin && balanced) checkVictoryCondition();
    wakePhysicsLoop();
  }

  function hasOnlySingleXOnSide(side) {
    return state[side].length === 1 &&
           state[side][0].kind === 'x' &&
           state[side][0].num === 1 &&
           state[side][0].den === 1;
  }

  function checkVictoryCondition() {
    if (alreadyScored || isSubstitutingVisual) return;
    if ((state.leftGroups && state.leftGroups.length > 0) || (state.rightGroups && state.rightGroups.length > 0)) return;
    const leftSolved = hasOnlySingleXOnSide('left') && state.right.every(i => i.kind === 'u');
    const rightSolved = hasOnlySingleXOnSide('right') && state.left.every(i => i.kind === 'u');

    if (leftSolved || rightSolved) {
      const solveBar = document.getElementById('solve-prompt-bar');
      const labelEl = document.getElementById('solve-prompt-label');
      const inputEl = document.getElementById('solve-x-input');
      if (solveBar && solveBar.style.display !== 'none') {
        solveBar.classList.add('isolated');
        labelEl.textContent = "✨ ¡Ya despejaste x! Escribe su valor:";
        showToast("🎯 ¡Despejada! Escribe cuánto vale x abajo y pulsa Comprobar", true, 3200);
        setTimeout(() => { if (inputEl) inputEl.focus(); }, 60);
      }
    }
  }

  function normalizeUserFrac(valStr) {
    let s = (valStr || '').trim().replace(/,/g, '.').replace(/\s+/g, '');
    if (s.toLowerCase().startsWith('x=')) s = s.slice(2);
    if (!s) return null;
    if (s.includes('/')) {
      const parts = s.split('/');
      if (parts.length !== 2) return null;
      const n = parseInt(parts[0], 10);
      const d = parseInt(parts[1], 10);
      if (isNaN(n) || isNaN(d) || d === 0) return null;
      return makeFrac(n, d);
    }
    const num = Number(s);
    if (isNaN(num)) return null;
    for (let den = 1; den <= 100; den++) {
      const candNum = Math.round(num * den);
      if (Math.abs(candNum / den - num) < 1e-6) {
        return makeFrac(candNum, den);
      }
    }
    return null;
  }

  function checkVisualEqualityAfterSubstitution(xFrac) {
    if (!currentEquation) return true;
    const leftVal = AlgebraEngine.evaluateSide({ x: currentEquation.lx, u: currentEquation.lu }, xFrac);
    const rightVal = AlgebraEngine.evaluateSide({ x: currentEquation.rx, u: currentEquation.ru }, xFrac);
    return eqFrac(leftVal, rightVal);
  }

  function playVisualSubstitutionInBalance(xFrac, onComplete) {
    if (currentMode === 'symbolic') {
      playVisualSubstitutionInSymbolic(xFrac, onComplete);
      return;
    }

    isSubstitutingVisual = true;
    const solveBar = document.getElementById('solve-prompt-bar');
    if (solveBar) solveBar.style.display = 'none';

    const xStr = formatFrac(xFrac);
    const banner = document.getElementById('sub-banner-pill');
    const toastEl = document.getElementById('floating-toast');
    if (toastEl) toastEl.classList.remove('show');
    if (banner) {
      banner.textContent = `🔬 Evaluando x = ${xStr}: sustituyendo cada x en ambos platillos...`;
      banner.style.display = 'flex';
    }

    sfx.substitute();

    document.querySelectorAll('#pan-left .box[data-kind="x"], #pan-right .box[data-kind="x"]').forEach(el => {
      el.classList.add('substituting-x');
      const rect = el.getBoundingClientRect();
      const stageRect = document.getElementById('stage').getBoundingClientRect();
      spawnParticles(
        rect.left + rect.width / 2 - stageRect.left,
        rect.top + rect.height / 2 - stageRect.top,
        ['#fde047', '#34d399', '#38bdf8', '#ffffff'],
        14,
        5
      );
    });

    document.querySelectorAll('#pan-left .grouped-crate, #pan-right .grouped-crate').forEach(crateEl => {
      const side = crateEl.dataset.side;
      const gId = Number(crateEl.dataset.groupId);
      const groupsList = side === 'left' ? (state.leftGroups || []) : (state.rightGroups || []);
      const grp = groupsList.find(g => g.id === gId);
      if (!grp || isZeroFrac(grp.innerX)) return;

      crateEl.querySelectorAll('.mini-tile-x, .mini-balloon-x').forEach(mx => {
        mx.classList.add('substituting-mini');
      });

      const subXVal = mulFrac(grp.innerX, xFrac);
      const trayTotal = addFrac(subXVal, grp.innerU);
      const crateTotal = mulFrac(grp.factor, trayTotal);

      setTimeout(() => {
        crateEl.querySelectorAll('.single-tray').forEach(trayEl => {
          const xNode = trayEl.querySelector('.mini-tile-x, .mini-balloon-x');
          if (xNode) {
            const subChip = document.createElement('span');
            subChip.className = 'mini-tile-sub';
            subChip.textContent = formatFrac(subXVal);
            xNode.replaceWith(subChip);
          }
          const evalBadge = document.createElement('span');
          evalBadge.className = 'tray-eval-badge';
          evalBadge.textContent = '= ' + formatFrac(trayTotal);
          trayEl.appendChild(evalBadge);
        });

        const summaryBadge = document.createElement('div');
        summaryBadge.className = 'crate-eval-summary';
        summaryBadge.textContent = `Evaluación: ${formatFrac(grp.factor)} × (${formatFrac(trayTotal)}) = ${formatFrac(crateTotal)}`;
        crateEl.appendChild(summaryBadge);
      }, 420);
    });

    setTimeout(() => {
      ['left', 'right'].forEach(side => {
        const nextItems = [];
        state[side].forEach(item => {
          if (item.kind === 'x') {
            const xTermFrac = makeFrac(item.num, item.den);
            const numericVal = mulFrac(xTermFrac, xFrac);
            const expandedUnits = AlgebraEngine.expandFracToUnits(numericVal, 'u', () => nextId++);
            expandedUnits.forEach(u => {
              u.justSubstituted = true;
              nextItems.push(u);
            });
          } else {
            nextItems.push(item);
          }
        });
        state[side] = nextItems;
      });

      renderAll(false);

      document.querySelectorAll('#pan-left .box, #pan-right .box').forEach(el => {
        const side = el.closest('#pan-left') ? 'left' : 'right';
        const idx = Number(el.dataset.index);
        if (state[side][idx] && state[side][idx].justSubstituted) {
          el.classList.add('substituted-unit');
          delete state[side][idx].justSubstituted;
        }
      });

      const leftEval = getPanTotals('left').uTotal;
      const rightEval = getPanTotals('right').uTotal;
      const isBalancedNow = eqFrac(leftEval, rightEval);

      if (banner) {
        banner.textContent = isBalancedNow
          ? `✅ ¡Equilibrio confirmado! ${formatFrac(leftEval)} = ${formatFrac(rightEval)} (Balanza nivelada a 0°)`
          : `⚠️ Desequilibrio: ${formatFrac(leftEval)} ≠ ${formatFrac(rightEval)}`;
      }
      if (isBalancedNow) sfx.flip();

      setTimeout(() => {
        if (banner) banner.style.display = 'none';
        isSubstitutingVisual = false;
        if (typeof onComplete === 'function') onComplete(isBalancedNow);
      }, 1500);
    }, 560);
  }

  function playVisualSubstitutionInSymbolic(xFrac, onComplete) {
    isSubstitutingVisual = true;
    const solveBar = document.getElementById('solve-prompt-bar');
    if (solveBar) solveBar.style.display = 'none';

    const xStr = formatFrac(xFrac);
    const instr = document.getElementById('sym-instruction');
    if (instr) {
      instr.innerHTML = `🔬 <strong>Evaluando x = ${xStr}</strong> en ambos miembros...`;
    }
    sfx.substitute();

    document.querySelectorAll('.sym-term-chip.term-x').forEach(chip => {
      chip.style.transition = 'transform 0.35s ease, background 0.35s ease, border-color 0.35s ease';
      chip.style.transform = 'scale(1.12)';
      chip.style.borderColor = '#34d399';
      chip.style.background = 'linear-gradient(135deg, rgba(16, 185, 129, 0.35), rgba(5, 150, 105, 0.5))';
      chip.style.color = '#ecfdf5';
      const coefNum = Number(chip.dataset.num);
      const coefDen = Number(chip.dataset.den);
      const val = mulFrac(makeFrac(coefNum, coefDen), xFrac);
      chip.textContent = formatFrac(val);
    });

    setTimeout(() => {
      const leftEval = AlgebraEngine.evaluateSide({ x: currentEquation.lx, u: currentEquation.lu }, xFrac);
      const rightEval = AlgebraEngine.evaluateSide({ x: currentEquation.rx, u: currentEquation.ru }, xFrac);
      const isBalancedNow = eqFrac(leftEval, rightEval);
      if (instr) {
        instr.innerHTML = isBalancedNow
          ? `✅ <strong>¡Igualdad verificada!</strong> ${formatFrac(leftEval)} = ${formatFrac(rightEval)}`
          : `⚠️ <strong>No coincide:</strong> ${formatFrac(leftEval)} ≠ ${formatFrac(rightEval)}`;
      }
      if (isBalancedNow) sfx.flip();
      setTimeout(() => {
        isSubstitutingVisual = false;
        if (typeof onComplete === 'function') onComplete(isBalancedNow);
      }, 1150);
    }, 750);
  }

  function triggerSolveInputErrorFeedback(inputEl, solveBar) {
    if (!inputEl) return;
    inputEl.classList.remove('input-error-flash');
    if (solveBar) solveBar.classList.remove('input-error-flash');
    void inputEl.offsetWidth;
    inputEl.classList.add('input-error-flash');
    if (solveBar) solveBar.classList.add('input-error-flash');
    setTimeout(() => {
      inputEl.classList.remove('input-error-flash');
      if (solveBar) solveBar.classList.remove('input-error-flash');
    }, 950);
  }

  function submitTypedXSolution() {
    if (alreadyScored || isSubstitutingVisual) return;
    const inputEl = document.getElementById('solve-x-input');
    const solveBar = document.getElementById('solve-prompt-bar');
    const rawVal = inputEl ? inputEl.value : '';
    const userFrac = normalizeUserFrac(rawVal);

    if (!userFrac) {
      sfx.boom();
      triggerSolveInputErrorFeedback(inputEl, solveBar);
      showToast("⚠️ Escribe un número válido (ej: 4, -2 o 3/2)");
      if (inputEl) inputEl.focus();
      return;
    }

    if (eqFrac(userFrac, state.xValue) && checkVisualEqualityAfterSubstitution(userFrac)) {
      if (inputEl) inputEl.disabled = true;
      playVisualSubstitutionInBalance(userFrac, () => {
        completeEquationSuccess(false);
      });
    } else {
      sfx.boom();
      profile.streak = 0;
      saveProfileToStorage();
      updateProfileHUD();
      triggerSolveInputErrorFeedback(inputEl, solveBar);
      showToast("❌ Con x = " + formatFrac(userFrac) + " no se cumple la igualdad. Revisa el signo o sigue despejando");
      if (inputEl) {
        inputEl.select();
        inputEl.focus();
      }
    }
  }

  function completeEquationSuccess(autoSolved = false) {
    if (alreadyScored) return;
    alreadyScored = true;
    stopEquationTimer();
    closeNotebookPanel();

    const elapsedSec = getElapsedSeconds();
    const minSteps = estimateMinimumAlgebraSteps(currentEquation);
    const extraMoves = Math.max(0, movesMade - minSteps);
    const stars = autoSolved ? 1 : (extraMoves <= 1 && elapsedSec <= 40 ? 3 : (extraMoves <= 3 && elapsedSec <= 75 ? 2 : 1));
    const isCampaignMode = currentMode === 'campaign';

    let levelUpInfo = null;
    let earnedPts = 0;
    if (!autoSolved && isCampaignMode) {
      if (isSurpriseChallenge) {
        earnedPts = 100;
        surpriseLevelDone = profile.level;
        profile.solved++;
        profile.streak++;
        levelUpInfo = addXP(earnedPts);
      } else {
        const basePts = 40;
        const speedBonus = Math.max(0, Math.round((60 - Math.min(60, elapsedSec)) * 0.4));
        const efficiencyBonus = extraMoves === 0 ? 15 : (extraMoves === 1 ? 8 : 0);
        const streakBonus = Math.min(20, profile.streak * 4);
        earnedPts = basePts + speedBonus + efficiencyBonus + streakBonus;
        profile.solved++;
        profile.streak++;
        levelUpInfo = addXP(earnedPts);
      }
    } else if (!autoSolved) {
      profile.solved++;
      profile.streak++;
      saveProfileToStorage();
      updateProfileHUD();
    } else {
      profile.streak = 0;
      saveProfileToStorage();
      updateProfileHUD();
    }

    const wasSurprise = isSurpriseChallenge;
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();

    let completedModeJustNow = null;
    if (currentMode === 'academy') {
      academyIndex = Math.min(ACADEMY_LEVELS.length, academyIndex + 1);
      if (academyIndex >= ACADEMY_LEVELS.length) completedModeJustNow = 'academy';
    } else if (currentMode === 'fractions') {
      fractionIndex++;
    } else if (currentMode === 'traps') {
      trapIndex = Math.min(TRAP_EQUATIONS.length, trapIndex + 1);
      if (trapIndex >= TRAP_EQUATIONS.length) completedModeJustNow = 'traps';
    }
    saveProfileToStorage();
    updateProfileHUD();

    const solStr = formatFrac(state.xValue);
    recordVerificationSteps(state.xValue);
    const solveBar = document.getElementById('solve-prompt-bar');
    if (solveBar) solveBar.style.display = 'none';

    if (completedModeJustNow) {
      showModeCompletedModal(completedModeJustNow);
      return;
    }

    document.getElementById('victory-stars').textContent = autoSolved ? '🏳️' : (wasSurprise ? '⚡🏆⚡' : ('⭐'.repeat(stars) + '☆'.repeat(3 - stars)));
    document.getElementById('victory-kicker').textContent = autoSolved
      ? "Solución Mostrada"
      : (wasSurprise ? "⚡ ¡RETO SORPRESA SUPERADO!" : "¡Ecuación Equilibrada!");
    document.getElementById('victory-sol').textContent = "x = " + solStr;

    const decEl = document.getElementById('victory-dec');
    if (state.xValue.den > 1) {
      decEl.style.display = 'block';
      decEl.textContent = "Forma decimal: x = " + fracToFloat(state.xValue).toFixed(3).replace(/\.?0+$/, '').replace('.', ',');
    } else {
      decEl.style.display = 'none';
    }

    const modalCard = document.getElementById('victory-modal-card');
    const lvlBanner = document.getElementById('victory-levelup-banner');
    if (levelUpInfo && !autoSolved && isCampaignMode) {
      modalCard.classList.add('levelup-celebration');
      lvlBanner.style.display = 'block';
      document.getElementById('victory-levelup-pill').textContent = `🏆 ¡SUBES DE NIVEL! · ${levelUpInfo.rank}`;
      document.getElementById('victory-levelup-title').textContent = `¡NIVEL ${levelUpInfo.newLvl} DESBLOQUEADO!`;
      document.getElementById('victory-levelup-skill').textContent = `✨ Nueva habilidad: ${levelUpInfo.skillText}`;
    } else {
      modalCard.classList.remove('levelup-celebration');
      lvlBanner.style.display = 'none';
    }

    document.getElementById('vic-stat1-lbl').textContent = "Tiempo:";
    document.getElementById('vic-time').textContent = elapsedSec + "s";
    document.getElementById('vic-stat2-lbl').textContent = "Movimientos:";
    document.getElementById('vic-moves').textContent = movesMade;
    document.getElementById('vic-stat3-lbl').textContent = "Puntuación:";
    document.getElementById('vic-xp').textContent = isCampaignMode
      ? (autoSolved ? "0 pts" : "+" + earnedPts + " pts")
      : "Práctica libre";

    document.getElementById('victory-overlay').style.display = 'flex';
    const continueBtn = document.getElementById('btn-continue');
    if (continueBtn) setTimeout(() => continueBtn.focus(), 60);
    if (!levelUpInfo) {
      sfx.win();
      const stageRect = document.getElementById('stage').getBoundingClientRect();
      spawnParticles(stageRect.width / 2, stageRect.height / 2, ['#34d399', '#fbbf24', '#38bdf8', '#a855f7'], 45, 9);
    }
  }

  let currentOpType = 'div';

  function parseDivisorInput(raw) {
    return parseFracToken(raw);
  }

  function openOperationDialog(type) {
    if (isSubstitutingVisual) return;
    const totalGroups = (state.leftGroups ? state.leftGroups.length : 0) + (state.rightGroups ? state.rightGroups.length : 0);
    if (currentMode !== 'symbolic' && totalGroups > 0) {
      showToast("📦 Primero abre las cajas agrupadas (paréntesis) haciendo clic sobre ellas", true, 3000);
      return;
    }
    currentOpType = type;
    const isDiv = type === 'div';
    document.getElementById('op-dialog-title').textContent = isDiv ? "➗ Dividir ambos lados" : "✖️ Multiplicar ambos lados";
    document.getElementById('op-dialog-symbol').textContent = isDiv ? "÷" : "×";
    document.getElementById('op-dialog-desc').textContent = isDiv
      ? "Divide ambos lados entre el número que elijas (ej. 2, -2, 3):"
      : "Multiplica ambos lados por un número entero (ej. 2, 3, -1):";

    const L = currentMode === 'symbolic' ? getSymbolicTotals('left') : getPanTotals('left');
    const R = currentMode === 'symbolic' ? getSymbolicTotals('right') : getPanTotals('right');
    document.getElementById('op-dialog-eq').textContent = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
    document.getElementById('op-dialog-feedback').textContent = "";

    const presetsWrap = document.getElementById('op-dialog-presets');
    presetsWrap.innerHTML = '';
    const candidates = new Set();

    if (isDiv) {
      if (!isZeroFrac(L.xTotal) && L.xTotal.den === 1 && Math.abs(L.xTotal.num) > 1) candidates.add(L.xTotal.num);
      if (!isZeroFrac(R.xTotal) && R.xTotal.den === 1 && Math.abs(R.xTotal.num) > 1) candidates.add(R.xTotal.num);
      if (L.xTotal.num < 0 || R.xTotal.num < 0) candidates.add(-1);
      [2, 3, 4].forEach(n => candidates.add(n));
    } else {
      [L.xTotal.den, L.uTotal.den, R.xTotal.den, R.uTotal.den].forEach(d => { if (d > 1) candidates.add(d); });
      const dens = [...candidates].filter(d => d > 1);
      if (dens.length >= 2) candidates.add(lcm(dens[0], dens[1]));
      if (L.xTotal.num < 0 || R.xTotal.num < 0) candidates.add(-1);
      [2, 3].forEach(n => candidates.add(n));
    }

    const inp = document.getElementById('op-dialog-input');
    inp.value = "";
    document.getElementById('op-dialog-overlay').style.display = 'flex';
    updateOpDialogPreview();
    setTimeout(() => { inp.focus(); }, 60);
  }

  function updateOpDialogPreview() {
    const previewEl = document.getElementById('op-dialog-preview');
    const fb = document.getElementById('op-dialog-feedback');
    if (!previewEl) return;
    const raw = document.getElementById('op-dialog-input').value;
    const f = parseDivisorInput(raw);
    if (!f || isZeroFrac(f)) {
      previewEl.style.display = 'none';
      return;
    }
    const L = currentMode === 'symbolic' ? getSymbolicTotals('left') : getPanTotals('left');
    const R = currentMode === 'symbolic' ? getSymbolicTotals('right') : getPanTotals('right');
    const curEq = { lx: L.xTotal, lu: L.uTotal, rx: R.xTotal, ru: R.uTotal, x_val: state.xValue };
    const nextEq = currentOpType === 'div'
      ? AlgebraEngine.divBothSides(curEq, f)
      : AlgebraEngine.mulBothSides(curEq, f);

    const anyTooSmall = [nextEq.lx, nextEq.lu, nextEq.rx, nextEq.ru].some(v => v.den > 12);
    const anyTooBig = [nextEq.lx, nextEq.lu, nextEq.rx, nextEq.ru].some(v => Math.abs(fracToFloat(v)) > 24);
    if (anyTooSmall || anyTooBig) {
      previewEl.style.display = 'none';
      if (fb) fb.textContent = anyTooSmall
        ? "⚠️ El denominador resultante sería mayor que 12."
        : "⚠️ El resultado supera el límite visual (24).";
      return;
    }
    if (fb) fb.textContent = "";
    previewEl.style.display = 'block';
    previewEl.textContent = "Vista previa: " + formatExpression(nextEq.lx, nextEq.lu) + " = " + formatExpression(nextEq.rx, nextEq.ru);
  }

  function applyOperationFromDialog() {
    const raw = document.getElementById('op-dialog-input').value;
    const fb = document.getElementById('op-dialog-feedback');
    const f = parseDivisorInput(raw);
    if (!f || isZeroFrac(f)) {
      fb.textContent = "⚠️ Introduce un número válido distinto de cero (ej. 2, -2, 3).";
      return;
    }
    if (currentOpType === 'mul' && f.den !== 1) {
      fb.textContent = "⚠️ Para multiplicar ambos lados usa un número entero (ej. 2, 3, -1).";
      return;
    }

    if (currentMode === 'symbolic') {
      const L = getSymbolicTotals('left');
      const R = getSymbolicTotals('right');
      const curEq = { lx: L.xTotal, lu: L.uTotal, rx: R.xTotal, ru: R.uTotal, x_val: state.xValue };
      const nextEq = currentOpType === 'div'
        ? AlgebraEngine.divBothSides(curEq, f)
        : AlgebraEngine.mulBothSides(curEq, f);

      const anyTooSmall = [nextEq.lx, nextEq.lu, nextEq.rx, nextEq.ru].some(v => v.den > 12);
      const anyTooBig = [nextEq.lx, nextEq.lu, nextEq.rx, nextEq.ru].some(v => Math.abs(fracToFloat(v)) > 24);
      if (anyTooSmall || anyTooBig) {
        fb.textContent = anyTooSmall
          ? "⚠️ El denominador resultante sería mayor que 12."
          : "⚠️ El resultado supera el límite visual (24).";
        return;
      }

      document.getElementById('op-dialog-overlay').style.display = 'none';
      saveSymbolicUndo();
      movesMade++;
      const rebuilt = EquationState.toSymbolic(nextEq, () => nextId++);
      symbolicState.left = rebuilt.left;
      symbolicState.right = rebuilt.right;
      sfx.flip();
      const opWord = currentOpType === 'div' ? "Dividir ambos lados entre " : "Multiplicar ambos lados por ";
      const eqText = formatExpression(nextEq.lx, nextEq.lu) + " = " + formatExpression(nextEq.rx, nextEq.ru);
      stepHistory.push({ moveNum: movesMade, action: opWord + formatFrac(f), eqText, isWarn: false });
      renderHistory();
      showToast((currentOpType === 'div' ? "➗ Dividido entre " : "✖️ Multiplicado por ") + formatFrac(f));
      renderSymbolicBoard(true);
      return;
    }

    const L = getPanTotals('left');
    const R = getPanTotals('right');
    const curEq = EquationState.fromPan(state.left, state.right, state.xValue);
    const nextEq = currentOpType === 'div'
      ? AlgebraEngine.divBothSides(curEq, f)
      : AlgebraEngine.mulBothSides(curEq, f);

    const anyTooSmall = [nextEq.lx, nextEq.lu, nextEq.rx, nextEq.ru].some(v => v.den > 12);
    const anyTooBig = [nextEq.lx, nextEq.lu, nextEq.rx, nextEq.ru].some(v => Math.abs(fracToFloat(v)) > 24);
    if (anyTooSmall || anyTooBig) {
      fb.textContent = anyTooSmall
        ? "⚠️ El denominador resultante sería mayor que 12 (prueba otro número)."
        : "⚠️ El resultado supera el límite de fichas en la balanza.";
      return;
    }

    document.getElementById('op-dialog-overlay').style.display = 'none';
    saveUndoSnapshot();
    movesMade++;
    const rebuilt = EquationState.toPan(nextEq, () => nextId++);
    state.left = rebuilt.left;
    state.right = rebuilt.right;

    sfx.flip();
    const stageRect = document.getElementById('stage').getBoundingClientRect();
    spawnParticles(stageRect.width / 2, stageRect.height * 0.45, ['#34d399', '#a855f7', '#fbbf24'], 30, 8);
    const opWord = currentOpType === 'div' ? "Dividir ambos platillos entre " : "Multiplicar ambos platillos por ";
    recordStep(opWord + formatFrac(f));
    showToast((currentOpType === 'div' ? "➗ Dividido entre " : "✖️ Multiplicado por ") + formatFrac(f));
    renderAll();
  }

  document.getElementById('btn-divide').addEventListener('click', () => openOperationDialog('div'));
  document.getElementById('btn-mult').addEventListener('click', () => openOperationDialog('mul'));
  document.getElementById('btn-close-op-dialog').addEventListener('click', () => {
    document.getElementById('op-dialog-overlay').style.display = 'none';
  });
  document.getElementById('btn-confirm-op').addEventListener('click', applyOperationFromDialog);
  document.getElementById('op-dialog-input').addEventListener('input', updateOpDialogPreview);
  document.getElementById('op-dialog-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') applyOperationFromDialog();
    if (e.key === 'Escape') document.getElementById('op-dialog-overlay').style.display = 'none';
  });

  function mirrorSimplify() {
    if (isSubstitutingVisual) return;
    if (currentMode === 'symbolic') {
      simplifySymbolicSides();
      return;
    }
    const totalGroups = (state.leftGroups ? state.leftGroups.length : 0) + (state.rightGroups ? state.rightGroups.length : 0);
    if (totalGroups > 0) {
      showToast("📦 Primero abre las cajas agrupadas haciendo clic sobre ellas", true, 2800);
      return;
    }
    let idxL = -1, idxR = -1;
    for (let i = 0; i < state.left.length; i++) {
      for (let j = 0; j < state.right.length; j++) {
        if (state.left[i].kind === state.right[j].kind && eqFrac(state.left[i], state.right[j])) {
          idxL = i; idxR = j; break;
        }
      }
      if (idxL !== -1) break;
    }
    if (idxL === -1) {
      showToast("ℹ️ No hay fichas idénticas en ambos platillos para cancelar");
      return;
    }
    saveUndoSnapshot(); movesMade++;
    const removed = state.left[idxL];
    const f = makeFrac(removed.num, removed.den);
    const label = removed.kind === 'x' ? formatXTerm(f) : formatFrac(f, true);
    state.left.splice(idxL, 1); state.right.splice(idxR, 1);
    sfx.boom();
    const pL = getPanRectCenter('left'), pR = getPanRectCenter('right');
    spawnParticles(pL.x, pL.y, ['#a855f7', '#38bdf8'], 18, 5);
    spawnParticles(pR.x, pR.y, ['#a855f7', '#38bdf8'], 18, 5);
    recordStep("Cancelar " + label + " en ambos platillos");
    showToast("⚡ Simplificado " + label + " en ambos lados");
    renderAll();
  }

  function flipAllEquationSigns() {
    if (isSubstitutingVisual) return;
    if (currentMode === 'symbolic') {
      flipSymbolicAllSigns();
      return;
    }
    const totalGroups = (state.leftGroups ? state.leftGroups.length : 0) + (state.rightGroups ? state.rightGroups.length : 0);
    if (totalGroups > 0) {
      showToast("📦 Primero abre las cajas agrupadas haciendo clic sobre ellas", true, 2800);
      return;
    }
    if (state.left.length === 0 && state.right.length === 0) return;
    saveUndoSnapshot();
    movesMade++;

    const stageEl = document.getElementById('stage');
    stageEl.classList.remove('flipping-scale');
    void stageEl.offsetWidth;
    stageEl.classList.add('flipping-scale');

    const curEq = EquationState.fromPan(state.left, state.right, state.xValue);
    const flippedEq = AlgebraEngine.flipAllSigns(curEq);
    const rebuilt = EquationState.toPan(flippedEq, () => nextId++);
    state.left = rebuilt.left;
    state.right = rebuilt.right;

    sfx.flip();
    const stageRect = stageEl.getBoundingClientRect();
    spawnParticles(stageRect.width / 2, stageRect.height * 0.45, ['#fb7185', '#fde047', '#38bdf8'], 32, 8);
    recordStep("Invertir signos de toda la ecuación (× -1)");
    showToast("🔄 ¡Signos invertidos! Todas las pesas ↔ globos han cambiado en ambos platillos");
    renderAll();
  }

  function clearHints() { document.querySelectorAll('.hint-glow').forEach(el => el.classList.remove('hint-glow')); }

  function showSmartHint() {
    if (isSubstitutingVisual) return;
    if (currentMode === 'symbolic') {
      showSymbolicHint();
      return;
    }
    clearHints();
    const leftGroups = state.leftGroups || [];
    const rightGroups = state.rightGroups || [];
    if (leftGroups.length > 0 || rightGroups.length > 0) {
      const firstCrate = document.querySelector('.grouped-crate');
      if (firstCrate) firstCrate.classList.add('hint-glow');
      const g = leftGroups[0] || rightGroups[0];
      const gTxt = AlgebraEngine.formatGroupTerm(g, true);
      showToast(`💡 Pista: Haz clic en la caja ${gTxt} para aplicar la propiedad distributiva`, true, 3600);
      return;
    }
    const L = getPanTotals('left');
    const R = getPanTotals('right');

    const anyDen = [L.xTotal.den, L.uTotal.den, R.xTotal.den, R.uTotal.den].find(d => d > 1);
    if (anyDen) {
      showToast("💡 Hay denominadores: pulsa ✖️ Multiplicar ambos lados para eliminar las fracciones");
      return;
    }

    if (!isZeroFrac(L.xTotal) && !isZeroFrac(R.xTotal)) {
      const moveRightToLeft = fracToFloat(L.xTotal) >= fracToFloat(R.xTotal);
      const fromSide = moveRightToLeft ? 'right' : 'left';
      const toSideText = moveRightToLeft ? 'izquierdo' : 'derecho';
      const idx = state[fromSide].findIndex(i => i.kind === 'x');
      if (idx !== -1) {
        const box = document.querySelector(`#pan-${fromSide} .box[data-index="${idx}"]`);
        if (box) box.classList.add('hint-glow');
      }
      showToast(`💡 Pista: Arrastra la ficha de x al platillo ${toSideText} para juntar las incógnitas`);
      return;
    }

    if (!isZeroFrac(L.xTotal) && !isZeroFrac(L.uTotal)) {
      const idx = state.left.findIndex(i => i.kind === 'u');
      if (idx !== -1) {
        const box = document.querySelector(`#pan-left .box[data-index="${idx}"]`);
        if (box) box.classList.add('hint-glow');
      }
      showToast("💡 Pista: Arrastra los números del platillo izquierdo al derecho para dejar la x sola");
      return;
    }

    if (!isZeroFrac(R.xTotal) && !isZeroFrac(R.uTotal)) {
      const idx = state.right.findIndex(i => i.kind === 'u');
      if (idx !== -1) {
        const box = document.querySelector(`#pan-right .box[data-index="${idx}"]`);
        if (box) box.classList.add('hint-glow');
      }
      showToast("💡 Pista: Arrastra los números del platillo derecho al izquierdo para dejar la x sola");
      return;
    }

    const activeX = !isZeroFrac(L.xTotal) ? L.xTotal : R.xTotal;
    if (!isZeroFrac(activeX) && !isOneFrac(activeX)) {
      if (eqFrac(activeX, makeFrac(-1, 1))) {
        showToast("💡 Queda -x: pulsa 🔄 ± Signos para obtener x positiva");
      } else {
        showToast(`💡 Pista: Queda ${formatXTerm(activeX)}. Pulsa ➗ Dividir ambos lados entre el coeficiente que acompaña a x`);
      }
      return;
    }

    const solStr = formatFrac(state.xValue);
    showToast(`💡 ¡Ya está despejada! Escribe ${solStr} en el cuadro inferior y pulsa Comprobar`);
    const inp = document.getElementById('solve-x-input');
    if (inp) inp.focus();
  }

  function revealStepByStepSolution() {
    if (alreadyScored || isSubstitutingVisual) return;
    if (currentMode === 'symbolic') {
      revealSymbolicSolution();
      return;
    }
    const solStr = formatFrac(state.xValue);
    const L = getPanTotals('left');
    const R = getPanTotals('right');
    const curEq = EquationState.fromPan(state.left, state.right, state.xValue, state.leftGroups, state.rightGroups);

    saveUndoSnapshot();
    const stepsText = [];
    let wEq = {
      lx: curEq.lx, lu: curEq.lu, rx: curEq.rx, ru: curEq.ru, x_val: state.xValue
    };

    if ((state.leftGroups && state.leftGroups.length > 0) || (state.rightGroups && state.rightGroups.length > 0)) {
      stepsText.push("1) Abrir paréntesis (distributiva): " + formatExpression(wEq.lx, wEq.lu) + " = " + formatExpression(wEq.rx, wEq.ru));
    }

    const dens = [wEq.lx.den, wEq.lu.den, wEq.rx.den, wEq.ru.den].filter(d => d > 1);
    if (dens.length > 0) {
      const m = dens.reduce((a, b) => lcm(a, b), 1);
      wEq = AlgebraEngine.mulBothSides(wEq, makeFrac(m, 1));
      stepsText.push("• Multiplicamos por " + m + ": " + formatExpression(wEq.lx, wEq.lu) + " = " + formatExpression(wEq.rx, wEq.ru));
    }

    if (!isZeroFrac(wEq.lx) && !isZeroFrac(wEq.rx)) {
      wEq = AlgebraEngine.addXTermToBoth(wEq, negFrac(wEq.rx));
      stepsText.push("• Agrupamos x a la izquierda: " + formatExpression(wEq.lx, wEq.lu) + " = " + formatExpression(wEq.rx, wEq.ru));
    }

    if (!isZeroFrac(wEq.lx) && !isZeroFrac(wEq.lu)) {
      wEq = AlgebraEngine.addScalarToBoth(wEq, negFrac(wEq.lu));
      stepsText.push("• Pasamos números a la derecha: " + formatExpression(wEq.lx, wEq.lu) + " = " + formatExpression(wEq.rx, wEq.ru));
    } else if (!isZeroFrac(wEq.rx) && !isZeroFrac(wEq.ru)) {
      wEq = AlgebraEngine.addScalarToBoth(wEq, negFrac(wEq.ru));
      stepsText.push("• Pasamos números a la izquierda: " + formatExpression(wEq.lx, wEq.lu) + " = " + formatExpression(wEq.rx, wEq.ru));
    }

    const finalX = !isZeroFrac(wEq.lx) ? wEq.lx : wEq.rx;
    if (!isZeroFrac(finalX) && !isOneFrac(finalX)) {
      wEq = AlgebraEngine.divBothSides(wEq, finalX);
      stepsText.push("• Dividimos entre " + formatFrac(finalX) + ": x = " + solStr);
    }

    const solvedPan = EquationState.toPan(wEq, () => nextId++);
    state.left = solvedPan.left;
    state.right = solvedPan.right;
    state.leftGroups = [];
    state.rightGroups = [];
    movesMade++;
    recordStep("🏳️ Rendición — Solución guiada: x = " + solStr, true);
    renderAll(false);
    showToast("🏳️ Solución: x = " + solStr + (stepsText.length ? " (" + stepsText[stepsText.length - 1] + ")" : ""), true, 3500);
    setTimeout(() => completeEquationSuccess(true), 950);
  }

  let symbolicState = {
    xValue: makeFrac(3, 1),
    left: [],
    right: []
  };
  let symbolicDifficulty = 1;
  let symbolicUndoStack = [];
  let activeSymDrag = null;

  function saveSymbolicUndo() {
    symbolicUndoStack.push({
      left: JSON.parse(JSON.stringify(symbolicState.left)),
      right: JSON.parse(JSON.stringify(symbolicState.right)),
      stepHistory: JSON.parse(JSON.stringify(stepHistory)),
      movesMade
    });
    document.getElementById('btn-undo').disabled = false;
  }

  function undoSymbolicAction() {
    if (symbolicUndoStack.length === 0) return;
    const prev = symbolicUndoStack.pop();
    symbolicState.left = prev.left;
    symbolicState.right = prev.right;
    stepHistory = prev.stepHistory;
    movesMade = prev.movesMade;
    document.getElementById('btn-undo').disabled = symbolicUndoStack.length === 0;
    renderHistory();
    renderSymbolicBoard(false);
    sfx.pop();
  }

  function getSymbolicTotals(side) {
    let xTotal = makeFrac(0, 1);
    let uTotal = makeFrac(0, 1);
    for (const item of symbolicState[side]) {
      if (item.kind === 'group') {
        xTotal = addFrac(xTotal, mulFrac(item.factor, item.innerX));
        uTotal = addFrac(uTotal, mulFrac(item.factor, item.innerU));
      } else {
        const f = makeFrac(item.num, item.den);
        if (item.kind === 'x') xTotal = addFrac(xTotal, f);
        else uTotal = addFrac(uTotal, f);
      }
    }
    return { xTotal, uTotal };
  }

  function formatSymbolicTermChip(item, isFirst) {
    if (item.kind === 'group') {
      return AlgebraEngine.formatGroupTerm(item, isFirst);
    }
    const f = makeFrac(item.num, item.den);
    if (item.kind === 'x') {
      if (isFirst) return formatXTerm(f, false);
      const sign = f.num >= 0 ? "+ " : "- ";
      return sign + formatXTerm(makeFrac(Math.abs(f.num), f.den), false);
    } else {
      if (isFirst) return formatFrac(f, false);
      const sign = f.num >= 0 ? "+ " : "- ";
      return sign + formatFrac(makeFrac(Math.abs(f.num), f.den), false);
    }
  }

  function generateSymbolicEquation(diffLevel) {
    const randInt = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
    const bucketKey = 'symbolic_diff_' + diffLevel;
    let fallbackEq = null;

    for (let attempt = 0; attempt < 180; attempt++) {
      let xVal, lx, lu, rx, ru;
      if (diffLevel === 1) {
        xVal = makeFrac(randInt(-5, 9) || 4, 1);
        lx = makeFrac(randInt(1, 5), 1);
        rx = makeFrac(0, 1);
        lu = makeFrac(randInt(-8, 9) || 3, 1);
        ru = addFrac(mulFrac(lx, xVal), lu);
      } else if (diffLevel === 2) {
        xVal = makeFrac(randInt(-6, 8) || 3, 1);
        lx = makeFrac(randInt(2, 6), 1);
        rx = makeFrac(randInt(1, 4), 1);
        if (eqFrac(lx, rx)) lx = addFrac(lx, makeFrac(1, 1));
        lu = makeFrac(randInt(-9, 9) || -2, 1);
        ru = addFrac(mulFrac(subFrac(lx, rx), xVal), lu);
      } else if (diffLevel === 3) {
        const d1 = [2, 3, 4][randInt(0, 2)];
        const d2 = [2, 3][randInt(0, 1)];
        const solNum = randInt(-5, 7) || 3;
        const solDen = [1, 2, 3][randInt(0, 2)];
        xVal = makeFrac(solNum, solDen);
        lx = makeFrac(randInt(1, 3), d1);
        rx = Math.random() < 0.5 ? makeFrac(0, 1) : makeFrac(1, d2);
        if (eqFrac(lx, rx)) rx = makeFrac(0, 1);
        lu = makeFrac(randInt(-3, 4), d2);
        ru = addFrac(mulFrac(subFrac(lx, rx), xVal), lu);
      } else {
        const trapVariant = randInt(1, 3);
        if (trapVariant === 1) {
          xVal = makeFrac(randInt(-6, -1), 1);
          lx = makeFrac(randInt(-5, -2), 1);
          rx = makeFrac(0, 1);
          lu = makeFrac(randInt(1, 9), 1);
          ru = addFrac(mulFrac(lx, xVal), lu);
        } else if (trapVariant === 2) {
          xVal = makeFrac(randInt(-4, 7) || 3, 1);
          lx = makeFrac(randInt(1, 2), 1);
          rx = makeFrac(randInt(3, 6), 1);
          ru = makeFrac(randInt(-8, 8) || 2, 1);
          lu = addFrac(mulFrac(subFrac(rx, lx), xVal), ru);
        } else {
          xVal = makeFrac(randInt(-5, 6) || 2, 1);
          lx = makeFrac(randInt(-4, -1), 1);
          rx = makeFrac(randInt(1, 3), 1);
          lu = makeFrac(randInt(-7, 7) || -3, 1);
          ru = addFrac(mulFrac(subFrac(lx, rx), xVal), lu);
        }
      }

      const candidate = { x_val: xVal, lx, lu, rx, ru };
      if (!isValidUniqueSolvableEquation(candidate)) continue;
      if (!fallbackEq) fallbackEq = candidate;
      const strictSol = attempt < 110;
      if (!isEquationOrSolutionRepeated(candidate, strictSol, bucketKey)) {
        return candidate;
      }
    }
    return fallbackEq || {
      x_val: makeFrac(4, 1),
      lx: makeFrac(2, 1),
      lu: makeFrac(3, 1),
      rx: makeFrac(0, 1),
      ru: makeFrac(11, 1)
    };
  }

  function applySymbolicEquation(eq) {
    currentEquation = eq;
    symbolicUndoStack = [];
    stepHistory = [];
    movesMade = 0;
    alreadyScored = false;
    document.getElementById('btn-undo').disabled = true;
    document.getElementById('victory-overlay').style.display = 'none';

    const solveInput = document.getElementById('solve-x-input');
    const solveBar = document.getElementById('solve-prompt-bar');
    if (solveInput) {
      solveInput.value = '';
      solveInput.disabled = false;
      solveInput.classList.remove('input-error-flash');
    }
    if (solveBar) {
      solveBar.style.display = 'flex';
      solveBar.classList.remove('isolated', 'input-error-flash');
    }
    document.getElementById('solve-prompt-label').textContent = "🎯 ¿Cuánto vale x?";
    document.getElementById('solve-prompt-prefix').textContent = "x =";

    symbolicState.xValue = makeFrac(eq.x_val.num, eq.x_val.den);
    state.xValue = makeFrac(eq.x_val.num, eq.x_val.den);
    const symTerms = EquationState.toSymbolic(eq, () => nextId++);
    symbolicState.left = symTerms.left;
    symbolicState.right = symTerms.right;

    markEquationUsed(eq);
    updateProfileHUD();
    const diffNames = { 1: "Básicas", 2: "Dos lados", 3: "Fracciones", 4: "Trampas de signo" };
    const eqStr = formatExpression(eq.lx, eq.lu) + " = " + formatExpression(eq.rx, eq.ru);
    stepHistory.push({ moveNum: 0, action: "Taller Simbólico (" + diffNames[symbolicDifficulty] + ")", eqText: eqStr, isWarn: false });
    renderHistory();
    renderSymbolicBoard(false);
    startEquationTimer();
    setTimeout(() => { if (solveInput && !isSplashVisible()) solveInput.focus(); }, 80);
  }

  function loadNextSymbolicEquation() {
    applySymbolicEquation(generateSymbolicEquation(symbolicDifficulty));
  }

  function updateSymbolicFractionBar() {
    const bar = document.getElementById('sym-frac-breakdown');
    const detail = document.getElementById('sym-frac-detail');
    const btnMcm = document.getElementById('sym-btn-apply-mcm');
    if (!bar || !detail || !btnMcm) return;

    const allItems = [...symbolicState.left, ...symbolicState.right];
    const dens = [...new Set(allItems.map(i => i.den).filter(d => d > 1))];
    if (dens.length === 0) {
      bar.classList.remove('visible');
      return;
    }
    bar.classList.add('visible');
    detail.innerHTML = `🧩 Denominadores detectados: <strong>${dens.join(', ')}</strong>`;
    btnMcm.textContent = "✖️ Eliminar denominadores";
  }

  function applySymbolicMcmShortcut() {
    const btnMcm = document.getElementById('sym-btn-apply-mcm');
    const mcmVal = parseInt(btnMcm && btnMcm.dataset.mcm, 10);
    if (!mcmVal || mcmVal <= 1) return;

    saveSymbolicUndo();
    movesMade++;
    const multFrac = makeFrac(mcmVal, 1);
    ['left', 'right'].forEach(side => {
      symbolicState[side] = symbolicState[side].map(item => {
        const res = mulFrac(makeFrac(item.num, item.den), multFrac);
        return { id: nextId++, kind: item.kind, num: res.num, den: res.den };
      });
    });

    sfx.flip();
    const L = getSymbolicTotals('left');
    const R = getSymbolicTotals('right');
    const eqText = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
    stepHistory.push({ moveNum: movesMade, action: `Eliminar denominadores (× ${mcmVal} en ambos lados)`, eqText, isWarn: false });
    renderHistory();
    showToast(`✨ ¡Denominadores eliminados! Todo multiplicado por ${mcmVal}`);
    renderSymbolicBoard(true);
  }

  function renderSymbolicBoard(checkSolved = true) {
    updateSymbolicFractionBar();
    ['left', 'right'].forEach(side => {
      const zone = document.getElementById('sym-' + side + '-zone');
      zone.innerHTML = '';
      if (symbolicState[side].length === 0) {
        const zeroChip = document.createElement('div');
        zeroChip.className = 'sym-term-chip term-zero';
        zeroChip.textContent = '0';
        zone.appendChild(zeroChip);
      } else {
        symbolicState[side].forEach((item, idx) => {
          const chip = document.createElement('div');
          if (item.kind === 'group') {
            chip.className = 'sym-term-chip term-group' + (item.factor.num < 0 ? ' neg-group' : '');
            chip.dataset.side = side;
            chip.dataset.index = idx;
            const txt = formatSymbolicTermChip(item, idx === 0);
            chip.innerHTML = `<span>${txt}</span><span class="sym-move-arrow">📦 expandir</span>`;
            chip.title = "Haz clic para multiplicar el paréntesis (propiedad distributiva)";
            chip.addEventListener('click', () => {
              expandSymbolicGroup(side, idx);
            });
            zone.appendChild(chip);
            return;
          }
          chip.className = 'sym-term-chip ' + (item.kind === 'x' ? 'term-x' : 'term-u');
          chip.dataset.side = side;
          chip.dataset.index = idx;
          const txt = formatSymbolicTermChip(item, idx === 0);
          const arrow = side === 'left' ? '➔' : '⬅';
          chip.innerHTML = `<span>${txt}</span><span class="sym-move-arrow">${arrow}</span>`;
          chip.title = "Toca o arrastra al otro lado del = (cambia de signo)";
          zone.appendChild(chip);
        });
      }
    });

    const L = getSymbolicTotals('left');
    const R = getSymbolicTotals('right');
    const symEqNow = { lx: L.xTotal, lu: L.uTotal, rx: R.xTotal, ru: R.uTotal, x_val: symbolicState.xValue };
    const hasSymGroups = [...symbolicState.left, ...symbolicState.right].some(t => t.kind === 'group');
    const isIsolated = !hasSymGroups && AlgebraEngine.isSolvedForX(symEqNow);
    const solveBar = document.getElementById('solve-prompt-bar');
    if (solveBar && solveBar.style.display !== 'none') {
      solveBar.classList.toggle('isolated', isIsolated);
    }

    if (checkSolved && isIsolated) {
      const labelEl = document.getElementById('solve-prompt-label');
      const inputEl = document.getElementById('solve-x-input');
      if (labelEl) labelEl.textContent = "✨ ¡Ya despejaste x! Escribe su valor:";
      showToast("🎯 ¡Despejada! Escribe cuánto vale x abajo y pulsa Comprobar", true, 3000);
      setTimeout(() => { if (inputEl) inputEl.focus(); }, 60);
    }
  }

  function expandSymbolicGroup(side, idx) {
    const item = symbolicState[side][idx];
    if (!item || item.kind !== 'group') return;
    saveSymbolicUndo();
    movesMade++;
    const expX = mulFrac(item.factor, item.innerX);
    const expU = mulFrac(item.factor, item.innerU);
    const replacements = [];
    if (!isZeroFrac(expX)) replacements.push({ id: nextId++, kind: 'x', num: expX.num, den: expX.den });
    if (!isZeroFrac(expU)) replacements.push({ id: nextId++, kind: 'u', num: expU.num, den: expU.den });
    symbolicState[side].splice(idx, 1, ...replacements);

    sfx.crateOpen();
    const L = getSymbolicTotals('left');
    const R = getSymbolicTotals('right');
    const eqText = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
    const gTxt = AlgebraEngine.formatGroupTerm(item, true);
    stepHistory.push({ moveNum: movesMade, action: `Propiedad distributiva: ${gTxt}`, eqText, isWarn: false });
    renderHistory();
    showToast(`📦 ${gTxt} = ${AlgebraEngine.formatSide(expX, expU)}`);
    renderSymbolicBoard(true);
  }

  function transposeSymbolicTerm(fromSide, index) {
    const item = symbolicState[fromSide][index];
    if (!item) return;
    if (item.kind === 'group') {
      expandSymbolicGroup(fromSide, index);
      return;
    }
    const toSide = fromSide === 'left' ? 'right' : 'left';
    saveSymbolicUndo();
    movesMade++;

    const flipped = {
      id: nextId++,
      kind: item.kind,
      num: -item.num,
      den: item.den
    };
    symbolicState[fromSide].splice(index, 1);
    symbolicState[toSide].push(flipped);

    const oldStr = item.kind === 'x' ? formatXTerm(makeFrac(item.num, item.den), true) : formatFrac(makeFrac(item.num, item.den), true);
    const newStr = item.kind === 'x' ? formatXTerm(makeFrac(flipped.num, flipped.den), true) : formatFrac(makeFrac(flipped.num, flipped.den), true);
    sfx.flip();

    const L = getSymbolicTotals('left');
    const R = getSymbolicTotals('right');
    const eqText = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
    stepHistory.push({ moveNum: movesMade, action: `Transponer ${oldStr} al otro lado (${newStr})`, eqText, isWarn: false });
    renderHistory();
    showToast(`⚡ ${oldStr} cruza el '=' y cambia a ${newStr}`);
    renderSymbolicBoard(true);
  }

  function simplifySymbolicSides() {
    if ([...symbolicState.left, ...symbolicState.right].some(t => t.kind === 'group')) {
      showToast("📦 Primero expande el paréntesis haciendo clic sobre él");
      return;
    }
    let canGroup = false;
    ['left', 'right'].forEach(side => {
      const xCount = symbolicState[side].filter(i => i.kind === 'x').length;
      const uCount = symbolicState[side].filter(i => i.kind === 'u').length;
      if (xCount > 1 || uCount > 1) canGroup = true;
    });
    if (!canGroup) {
      showToast("ℹ️ No hay términos semejantes sin agrupar en el mismo lado");
      return;
    }

    document.querySelectorAll('.sym-term-chip:not(.term-zero)').forEach(el => el.classList.add('merging-glow'));
    sfx.boom();

    setTimeout(() => {
      saveSymbolicUndo();
      movesMade++;
      ['left', 'right'].forEach(side => {
        const totals = getSymbolicTotals(side);
        const nextList = [];
        if (!isZeroFrac(totals.xTotal)) {
          nextList.push({ id: nextId++, kind: 'x', num: totals.xTotal.num, den: totals.xTotal.den });
        }
        if (!isZeroFrac(totals.uTotal)) {
          nextList.push({ id: nextId++, kind: 'u', num: totals.uTotal.num, den: totals.uTotal.den });
        }
        symbolicState[side] = nextList;
      });
      const L = getSymbolicTotals('left');
      const R = getSymbolicTotals('right');
      const eqText = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
      stepHistory.push({ moveNum: movesMade, action: "Agrupar términos semejantes (x con x, números con números)", eqText, isWarn: false });
      renderHistory();
      showToast("➕ Términos semejantes agrupados");
      renderSymbolicBoard(true);
    }, 240);
  }

  function flipSymbolicAllSigns() {
    if ([...symbolicState.left, ...symbolicState.right].some(t => t.kind === 'group')) {
      showToast("📦 Primero expande el paréntesis haciendo clic sobre él");
      return;
    }
    if (symbolicState.left.length === 0 && symbolicState.right.length === 0) return;
    saveSymbolicUndo();
    movesMade++;
    ['left', 'right'].forEach(side => {
      symbolicState[side] = symbolicState[side].map(item => ({
        id: nextId++,
        kind: item.kind,
        num: -item.num,
        den: item.den
      }));
    });
    sfx.flip();
    const L = getSymbolicTotals('left');
    const R = getSymbolicTotals('right');
    const eqText = formatExpression(L.xTotal, L.uTotal) + " = " + formatExpression(R.xTotal, R.uTotal);
    stepHistory.push({ moveNum: movesMade, action: "Cambiar signo a toda la ecuación (× -1)", eqText, isWarn: false });
    renderHistory();
    showToast("🔄 Signos cambiados en ambos miembros");
    renderSymbolicBoard(true);
  }

  function showSymbolicHint() {
    const hasGroup = [...symbolicState.left, ...symbolicState.right].some(t => t.kind === 'group');
    if (hasGroup) {
      showToast("💡 Pista: Haz clic sobre el paréntesis para multiplicarlo (propiedad distributiva)");
      return;
    }
    const hasMultiSameSide = ['left', 'right'].some(side =>
      symbolicState[side].filter(i => i.kind === 'x').length > 1 ||
      symbolicState[side].filter(i => i.kind === 'u').length > 1
    );
    if (hasMultiSameSide) {
      showToast("💡 Pista: Pulsa ➕ Agrupar términos semejantes (o tecla S) para sumar los términos del mismo lado");
      return;
    }

    const L = getSymbolicTotals('left');
    const R = getSymbolicTotals('right');
    const dens = [...new Set([...symbolicState.left, ...symbolicState.right].map(i => i.den).filter(d => d > 1))];
    if (dens.length > 0) {
      showToast("💡 Pista: Multiplica ambos lados por un múltiplo común de los denominadores para quitar las fracciones");
      return;
    }

    if (!isZeroFrac(L.xTotal) && !isZeroFrac(R.xTotal)) {
      const moveRightToLeft = fracToFloat(L.xTotal) >= fracToFloat(R.xTotal);
      showToast(moveRightToLeft
        ? "💡 Pista: Toca o arrastra el término con x de la derecha hacia la izquierda (tecla X)"
        : "💡 Pista: Toca o arrastra el término con x de la izquierda hacia la derecha (tecla X)");
      return;
    }

    if (!isZeroFrac(L.xTotal) && !isZeroFrac(L.uTotal)) {
      showToast("💡 Pista: Toca o arrastra el número de la izquierda hacia la derecha cambiando su signo (tecla U)");
      return;
    }

    if (!isZeroFrac(R.xTotal) && !isZeroFrac(R.uTotal)) {
      showToast("💡 Pista: Toca o arrastra el número de la derecha hacia la izquierda cambiando su signo (tecla U)");
      return;
    }

    const activeX = !isZeroFrac(L.xTotal) ? L.xTotal : R.xTotal;
    if (!isZeroFrac(activeX) && !isOneFrac(activeX)) {
      if (eqFrac(activeX, makeFrac(-1, 1))) {
        showToast("💡 Pista: Queda -x. Pulsa 🔄 Cambiar signo o tecla I");
      } else {
        showToast(`💡 Pista: Queda ${formatXTerm(activeX)}. Pulsa ➗ Dividir ambos lados entre el coeficiente de x (tecla D)`);
      }
      return;
    }

    showToast(`💡 ¡Ya está despejada! Escribe ${formatFrac(symbolicState.xValue)} abajo y pulsa Comprobar`);
  }

  function revealSymbolicSolution() {
    const solStr = formatFrac(symbolicState.xValue);
    const L = getSymbolicTotals('left');
    const R = getSymbolicTotals('right');
    const curEq = { lx: L.xTotal, lu: L.uTotal, rx: R.xTotal, ru: R.uTotal, x_val: symbolicState.xValue };

    saveSymbolicUndo();
    const dens = [curEq.lx.den, curEq.lu.den, curEq.rx.den, curEq.ru.den].filter(d => d > 1);
    let wEq = { ...curEq };
    if (dens.length > 0) {
      const m = dens.reduce((a, b) => lcm(a, b), 1);
      wEq = AlgebraEngine.mulBothSides(wEq, makeFrac(m, 1));
    }
    if (!isZeroFrac(wEq.lx) && !isZeroFrac(wEq.rx)) {
      wEq = AlgebraEngine.addXTermToBoth(wEq, negFrac(wEq.rx));
    }
    if (!isZeroFrac(wEq.lx) && !isZeroFrac(wEq.lu)) {
      wEq = AlgebraEngine.addScalarToBoth(wEq, negFrac(wEq.lu));
    } else if (!isZeroFrac(wEq.rx) && !isZeroFrac(wEq.ru)) {
      wEq = AlgebraEngine.addScalarToBoth(wEq, negFrac(wEq.ru));
    }
    const finalX = !isZeroFrac(wEq.lx) ? wEq.lx : wEq.rx;
    if (!isZeroFrac(finalX) && !isOneFrac(finalX)) {
      wEq = AlgebraEngine.divBothSides(wEq, finalX);
    }

    const rebuilt = EquationState.toSymbolic(wEq, () => nextId++);
    symbolicState.left = rebuilt.left;
    symbolicState.right = rebuilt.right;
    movesMade++;
    stepHistory.push({ moveNum: movesMade, action: "🏳️ Solución simbólica: x = " + solStr, eqText: "x = " + solStr, isWarn: true });
    renderHistory();
    renderSymbolicBoard(false);
    showToast("🏳️ Solución: x = " + solStr, true, 3000);
    setTimeout(() => completeEquationSuccess(true), 900);
  }

  document.querySelectorAll('.sym-lvl-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.sym-lvl-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      symbolicDifficulty = parseInt(btn.dataset.symlvl, 10) || 1;
      loadNextSymbolicEquation();
    });
  });

  document.getElementById('sym-btn-simplify').addEventListener('click', simplifySymbolicSides);
  document.getElementById('sym-btn-sign').addEventListener('click', flipSymbolicAllSigns);
  document.getElementById('sym-btn-div').addEventListener('click', () => openOperationDialog('div'));
  document.getElementById('sym-btn-mul').addEventListener('click', () => openOperationDialog('mul'));
  document.getElementById('sym-btn-apply-mcm').addEventListener('click', () => openOperationDialog('mul'));

  const symGhost = document.getElementById('sym-ghost-pill');
  const symLeftZone = document.getElementById('sym-left-zone');
  const symRightZone = document.getElementById('sym-right-zone');

  document.getElementById('sym-equation-stage').addEventListener('pointerdown', e => {
    if (isSubstitutingVisual) return;
    const chip = e.target.closest('.sym-term-chip:not(.term-zero):not(.term-group)');
    if (!chip) return;
    e.preventDefault();
    const fromSide = chip.dataset.side;
    const index = parseInt(chip.dataset.index, 10);
    const item = symbolicState[fromSide][index];
    if (!item) return;

    const origLabel = item.kind === 'x'
      ? formatXTerm(makeFrac(item.num, item.den), true)
      : formatFrac(makeFrac(item.num, item.den), true);
    const flippedLabel = item.kind === 'x'
      ? formatXTerm(makeFrac(-item.num, item.den), true)
      : formatFrac(makeFrac(-item.num, item.den), true);

    activeSymDrag = {
      el: chip,
      fromSide,
      index,
      startX: e.clientX,
      startY: e.clientY,
      moved: false,
      origLabel,
      flippedLabel
    };
    symGhost.textContent = origLabel;
    symGhost.classList.remove('flipped');
  });

  window.addEventListener('pointermove', e => {
    if (!activeSymDrag) return;
    if (Math.hypot(e.clientX - activeSymDrag.startX, e.clientY - activeSymDrag.startY) > 7) {
      if (!activeSymDrag.moved && activeSymDrag.el) {
        activeSymDrag.el.classList.add('sym-dragging-source');
      }
      activeSymDrag.moved = true;
      symGhost.style.display = 'block';
    }
    if (!activeSymDrag.moved) return;
    symGhost.style.left = e.clientX + 'px';
    symGhost.style.top = e.clientY + 'px';

    const targetSide = activeSymDrag.fromSide === 'left' ? 'right' : 'left';
    const targetZone = targetSide === 'left' ? symLeftZone : symRightZone;
    const rect = targetZone.getBoundingClientRect();
    const overTarget = e.clientX >= rect.left && e.clientX <= rect.right && e.clientY >= rect.top && e.clientY <= rect.bottom;

    targetZone.classList.toggle('drop-target', overTarget);
    if (overTarget) {
      symGhost.textContent = `${activeSymDrag.origLabel} ➔ ${activeSymDrag.flippedLabel}`;
      symGhost.classList.add('flipped');
    } else {
      symGhost.textContent = activeSymDrag.origLabel;
      symGhost.classList.remove('flipped');
    }
  });

  window.addEventListener('pointerup', e => {
    if (!activeSymDrag) return;
    if (activeSymDrag.el) activeSymDrag.el.classList.remove('sym-dragging-source');
    symGhost.style.display = 'none';
    symLeftZone.classList.remove('drop-target');
    symRightZone.classList.remove('drop-target');

    const { fromSide, index, moved } = activeSymDrag;
    activeSymDrag = null;

    if (!moved) {
      transposeSymbolicTerm(fromSide, index);
      return;
    }

    const targetSide = fromSide === 'left' ? 'right' : 'left';
    const targetZone = targetSide === 'left' ? symLeftZone : symRightZone;
    const rect = targetZone.getBoundingClientRect();
    if (e.clientX >= rect.left && e.clientX <= rect.right && e.clientY >= rect.top && e.clientY <= rect.bottom) {
      transposeSymbolicTerm(fromSide, index);
    }
  });

  let activeDrag = null;
  let hoveredMergeTarget = null;
  const dragGhost = document.getElementById('drag-ghost');
  const ghostBox = document.getElementById('ghost-box');
  const ghostLabel = document.getElementById('ghost-label');
  const portalLine = document.getElementById('portal-line');
  const portalPill = document.getElementById('portal-pill');
  const panLeftEl = document.getElementById('pan-left');
  const panRightEl = document.getElementById('pan-right');
  const trashEl = document.getElementById('trash-zone');

  const getDefaultPortalText = () => window.innerWidth <= 900
    ? "⚡ Cruzar '=' cambia pesa ↔ globo"
    : "⚡ Cruzar '=' cambia pesa ↔ globo · Clic derecho separa";

  function clearMergeTargetHighlight() {
    if (hoveredMergeTarget && hoveredMergeTarget.el) {
      hoveredMergeTarget.el.classList.remove('merge-target');
    }
    hoveredMergeTarget = null;
  }

  function updateGhostVisual(item, flipped) {
    const effItem = {
      kind: item.kind,
      num: flipped ? -item.num : item.num,
      den: item.den
    };
    const vis = getItemVisualProps(effItem);
    ghostBox.className = 'box ' + vis.cls;
    ghostBox.textContent = vis.label;
    ghostLabel.style.display = flipped ? 'block' : 'none';
    ghostLabel.textContent = "Cambia signo: " + (effItem.num < 0 ? "🎈" : "⚖️") + vis.label;
  }

  document.addEventListener('pointerdown', e => {
    if (isSubstitutingVisual) return;
    if (e.button === 2) return;
    const box = e.target.closest('.box');
    if (!box) return;
    if (box.closest('#symbolic-arena')) return;
    e.preventDefault(); clearHints();
    activeDrag = {
      el: box,
      kind: box.dataset.kind,
      num: parseInt(box.dataset.num, 10),
      den: parseInt(box.dataset.den, 10) || 1,
      source: box.dataset.source,
      index: box.dataset.index !== undefined ? parseInt(box.dataset.index, 10) : null,
      startX: e.clientX, startY: e.clientY, moved: false
    };
    updateGhostVisual(activeDrag, false);
  });

  window.addEventListener('pointermove', e => {
    if (!activeDrag) return;
    if (Math.hypot(e.clientX - activeDrag.startX, e.clientY - activeDrag.startY) > 6) {
      if (!activeDrag.moved && activeDrag.el && (activeDrag.source === 'left' || activeDrag.source === 'right')) {
        activeDrag.el.classList.add('dragging-source');
      }
      activeDrag.moved = true; dragGhost.style.display = 'block';
    }
    if (!activeDrag.moved) return;
    dragGhost.style.left = e.clientX + 'px'; dragGhost.style.top = e.clientY + 'px';

    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const midX = stageRect.left + stageRect.width / 2;
    const hoveredSide = e.clientX < midX ? 'left' : 'right';
    const isCrossing = (activeDrag.source === 'left' || activeDrag.source === 'right') && hoveredSide !== activeDrag.source;

    updateGhostVisual(activeDrag, isCrossing);
    portalLine.classList.toggle('active', isCrossing);
    portalPill.classList.toggle('flipping', isCrossing);
    portalPill.textContent = isCrossing ? "✨ ¡SOLTAR PARA CAMBIAR SIGNO!" : getDefaultPortalText();

    const pL = panLeftEl.getBoundingClientRect(), pR = panRightEl.getBoundingClientRect(), tr = trashEl.getBoundingClientRect();
    const inL = e.clientX >= pL.left && e.clientX <= pL.right && e.clientY >= pL.top - 45 && e.clientY <= pL.bottom + 20;
    const inR = e.clientX >= pR.left && e.clientX <= pR.right && e.clientY >= pR.top - 45 && e.clientY <= pR.bottom + 20;
    const inTrash = e.clientX >= tr.left && e.clientX <= tr.right && e.clientY >= tr.top && e.clientY <= tr.bottom;

    panLeftEl.classList.toggle('drag-over', inL);
    panRightEl.classList.toggle('drag-over', inR);
    trashEl.classList.toggle('drag-over', inTrash);

    clearMergeTargetHighlight();
    if ((activeDrag.source === 'left' || activeDrag.source === 'right') && !isCrossing && !inTrash) {
      dragGhost.style.visibility = 'hidden';
      const elemUnder = document.elementFromPoint(e.clientX, e.clientY);
      dragGhost.style.visibility = 'visible';
      const targetBox = elemUnder ? elemUnder.closest('#pan-' + activeDrag.source + ' .box') : null;
      if (targetBox && targetBox.dataset.index !== undefined) {
        const targetIdx = parseInt(targetBox.dataset.index, 10);
        if (targetIdx !== activeDrag.index && canCombineTwoItems(activeDrag, state[activeDrag.source][targetIdx])) {
          targetBox.classList.add('merge-target');
          hoveredMergeTarget = { side: activeDrag.source, index: targetIdx, el: targetBox };
          portalPill.textContent = "🔗 ¡Suelta sobre la ficha para unirlas!";
        }
      }
    }
  });

  window.addEventListener('pointerup', e => {
    if (!activeDrag) return;
    const currentDrag = activeDrag;
    if (currentDrag.el) currentDrag.el.classList.remove('dragging-source');
    const mergeCandidate = hoveredMergeTarget;
    activeDrag = null;
    clearMergeTargetHighlight();

    dragGhost.style.display = 'none';
    portalLine.classList.remove('active');
    portalPill.classList.remove('flipping');
    portalPill.textContent = getDefaultPortalText();
    panLeftEl.classList.remove('drag-over');
    panRightEl.classList.remove('drag-over');
    trashEl.classList.remove('drag-over');

    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const tr = trashEl.getBoundingClientRect();
    const inTrash = e.clientX >= tr.left && e.clientX <= tr.right && e.clientY >= tr.top && e.clientY <= tr.bottom;
    const inStage = e.clientX >= stageRect.left && e.clientX <= stageRect.right && e.clientY >= stageRect.top && e.clientY <= stageRect.bottom;
    const dropSide = e.clientX < (stageRect.left + stageRect.width / 2) ? 'left' : 'right';

    if (currentDrag.source === 'dock' && currentDrag.moved && inStage && !inTrash) {
      saveUndoSnapshot(); movesMade++;
      state[dropSide].push({ id: nextId++, kind: currentDrag.kind, num: currentDrag.num, den: currentDrag.den });
      sfx.pop();
      const vis = getItemVisualProps(currentDrag);
      checkZeroPairsAndCombine(dropSide, "Añadido " + vis.label + " al platillo " + (dropSide === 'left' ? 'izquierdo' : 'derecho'));
    } else if (currentDrag.source === 'left' || currentDrag.source === 'right') {
      const fromSide = currentDrag.source;
      const item = state[fromSide][currentDrag.index];
      if (!item) return;

      if (mergeCandidate && mergeCandidate.side === fromSide) {
        if (mergeTwoItemsOnPan(fromSide, currentDrag.index, mergeCandidate.index)) {
          return;
        }
      }

      if (inTrash) {
        saveUndoSnapshot(); movesMade++;
        state[fromSide].splice(currentDrag.index, 1); sfx.pop();
        const vis = getItemVisualProps(item);
        recordStep("⚠️ Quitado " + vis.label + " solo de un lado (desequilibrio)", true);
        showToast("⚠️ ¡Cuidado! Quitar algo de un solo lado desequilibra la ecuación");
        renderAll();
      } else if (!currentDrag.moved || (inStage && dropSide !== fromSide)) {
        saveUndoSnapshot(); movesMade++;
        const toSide = fromSide === 'left' ? 'right' : 'left';
        const flipped = { id: nextId++, kind: item.kind, num: -item.num, den: item.den };
        state[fromSide].splice(currentDrag.index, 1); state[toSide].push(flipped); sfx.flip();
        const pos = getPanRectCenter(toSide);
        spawnParticles(pos.x, pos.y, ['#fbbf24', '#38bdf8', '#34d399'], 18, 5);
        const visOld = getItemVisualProps(item);
        const visNew = getItemVisualProps(flipped);
        checkZeroPairsAndCombine(toSide, "Cruzar " + visOld.label + " → " + visNew.label);
      }
    }
  });

  document.getElementById('btn-undo').addEventListener('click', undoLastAction);
  document.getElementById('btn-mirror').addEventListener('click', mirrorSimplify);
  document.getElementById('btn-flip-all').addEventListener('click', flipAllEquationSigns);
  document.getElementById('btn-hint').addEventListener('click', showSmartHint);
  document.getElementById('btn-solution').addEventListener('click', revealStepByStepSolution);
  document.getElementById('btn-submit-x').addEventListener('click', submitTypedXSolution);
  document.getElementById('solve-x-input').addEventListener('keydown', e => {
    if (e.key === 'Enter') {
      e.preventDefault();
      submitTypedXSolution();
    }
  });
  document.getElementById('btn-reset').addEventListener('click', () => {
    if (currentEquation) applyEquationToBoard(currentEquation);
  });
  document.getElementById('btn-next').addEventListener('click', () => {
    profile.streak = 0;
    saveProfileToStorage();
    updateProfileHUD();
    loadNextEquation();
  });
  document.getElementById('btn-continue').addEventListener('click', () => {
    document.getElementById('victory-overlay').style.display = 'none';
    loadNextEquation();
  });

  document.addEventListener('keydown', e => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (!document.getElementById('splash-screen').classList.contains('hidden')) return;
    if (document.getElementById('custom-modal').style.display === 'flex') return;
    if (document.getElementById('op-dialog-overlay').style.display === 'flex') return;
    const modeCompletedOv = document.getElementById('mode-completed-overlay');
    if (modeCompletedOv && modeCompletedOv.classList.contains('show')) {
      if (e.key === 'Enter') {
        e.preventDefault();
        restartCompletedMode(currentMode === 'traps' ? 'traps' : 'academy');
      }
      return;
    }

    const victoryVisible = document.getElementById('victory-overlay').style.display === 'flex';
    if (victoryVisible) {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        document.getElementById('victory-overlay').style.display = 'none';
        loadNextEquation();
      }
      return;
    }

    const key = e.key.toLowerCase();
    if ((e.ctrlKey || e.metaKey) && key === 'z') { e.preventDefault(); undoLastAction(); }
    else if (key === 's') { e.preventDefault(); mirrorSimplify(); }
    else if (key === 'i') { e.preventDefault(); flipAllEquationSigns(); }
    else if (key === 'd') { e.preventDefault(); openOperationDialog('div'); }
    else if (key === 'm') { e.preventDefault(); openOperationDialog('mul'); }
    else if (key === 'h') { e.preventDefault(); showSmartHint(); }
    else if (key === 'r') { e.preventDefault(); if (currentEquation) applyEquationToBoard(currentEquation); }
    else if (currentMode === 'symbolic' && (key === 'x' || key === 'u')) {
      e.preventDefault();
      const targetKind = key;
      const L = getSymbolicTotals('left');
      const R = getSymbolicTotals('right');
      let prefSide = 'right';
      if (targetKind === 'x') {
        prefSide = fracToFloat(L.xTotal) >= fracToFloat(R.xTotal) ? 'right' : 'left';
      } else {
        prefSide = !isZeroFrac(L.xTotal) ? 'left' : 'right';
      }
      let idx = symbolicState[prefSide].findIndex(t => t.kind === targetKind);
      let sideToUse = prefSide;
      if (idx === -1) {
        const other = prefSide === 'left' ? 'right' : 'left';
        idx = symbolicState[other].findIndex(t => t.kind === targetKind);
        sideToUse = other;
      }
      if (idx !== -1) {
        transposeSymbolicTerm(sideToUse, idx);
      } else {
        showToast(targetKind === 'x' ? "ℹ️ No hay términos con x para mover" : "ℹ️ No hay números sueltos para mover");
      }
    }
    else if (key === 'enter') {
      e.preventDefault();
      const inp = document.getElementById('solve-x-input');
      if (inp) inp.focus();
    }
  });

  function updateGeometry(angleDeg) {
    const stage = document.getElementById('stage');
    const w = stage.clientWidth || document.documentElement.clientWidth || window.innerWidth;
    const h = stage.clientHeight || Math.max(460, window.innerHeight - 170);
    const isMob = w <= 900 || window.innerWidth <= 900;

    const svgEl = document.getElementById('balance-svg');
    if (svgEl) {
      svgEl.setAttribute('viewBox', `0 0 ${w} ${h}`);
    }

    const cx = w / 2;
    const baseBottomY = h - (isMob ? 64 : 70);
    const pivotY = Math.max(isMob ? 215 : 210, Math.min(h * (isMob ? 0.62 : 0.62), baseBottomY - (isMob ? 96 : 130)));
    const maxPanWidth = isMob
      ? Math.max(118, Math.min(144, (w - 32) * 0.44))
      : Math.max(160, Math.min(330, w * 0.45));
    const safeHalfSpan = Math.max(84, (w - maxPanWidth - 20) / 2);
    const halfSpan = isMob
      ? Math.min(w * 0.24, 112, safeHalfSpan)
      : Math.min(w * 0.27, 255);
    const stemLen = Math.max(isMob ? 34 : 46, Math.min(isMob ? 48 : 76, pivotY - (isMob ? 155 : 155)));

    const rad = (angleDeg * Math.PI) / 180;
    const lx = cx - halfSpan * Math.cos(rad);
    const ly = pivotY - halfSpan * Math.sin(rad);
    const rx = cx + halfSpan * Math.cos(rad);
    const ry = pivotY + halfSpan * Math.sin(rad);

    const pillar = document.getElementById('pillar-rod');
    pillar.setAttribute('x', cx - 9); pillar.setAttribute('y', pivotY);
    pillar.setAttribute('height', Math.max(24, baseBottomY - pivotY));

    document.getElementById('pillar-neck').setAttribute('d', `M ${cx - 22} ${baseBottomY - 12} L ${cx + 22} ${baseBottomY - 12} L ${cx + 12} ${baseBottomY - 34} L ${cx - 12} ${baseBottomY - 34} Z`);
    document.getElementById('pillar-base-top').setAttribute('d', `M ${cx - 72} ${baseBottomY} L ${cx + 72} ${baseBottomY} L ${cx + 50} ${baseBottomY - 14} L ${cx - 50} ${baseBottomY - 14} Z`);
    const baseBot = document.getElementById('pillar-base-bottom');
    baseBot.setAttribute('x', cx - 80); baseBot.setAttribute('y', baseBottomY); baseBot.setAttribute('width', 160);

    const beamGroup = document.getElementById('beam-group');
    beamGroup.setAttribute('transform', `translate(${cx}, ${pivotY}) rotate(${angleDeg})`);
    const beamBar = document.getElementById('beam-bar');
    beamBar.setAttribute('x', -halfSpan - 12); beamBar.setAttribute('y', -7); beamBar.setAttribute('width', (halfSpan + 12) * 2);
    document.getElementById('beam-needle').setAttribute('points', `0,-34 -7,-8 7,-8`);
    document.getElementById('left-rivet').setAttribute('cx', -halfSpan); document.getElementById('left-rivet').setAttribute('cy', 0);
    document.getElementById('right-rivet').setAttribute('cx', halfSpan); document.getElementById('right-rivet').setAttribute('cy', 0);

    document.getElementById('pivot-ring').setAttribute('cx', cx); document.getElementById('pivot-ring').setAttribute('cy', pivotY);
    document.getElementById('pivot-core').setAttribute('cx', cx); document.getElementById('pivot-core').setAttribute('cy', pivotY);

    const arcR = 46;
    document.getElementById('angle-arc').setAttribute('d', `M ${cx - arcR * Math.sin(0.32)} ${pivotY - arcR * Math.cos(0.32)} A ${arcR} ${arcR} 0 0 1 ${cx + arcR * Math.sin(0.32)} ${pivotY - arcR * Math.cos(0.32)}`);
    document.getElementById('center-plumb').setAttribute('x1', cx); document.getElementById('center-plumb').setAttribute('y1', pivotY - 56);
    document.getElementById('center-plumb').setAttribute('x2', cx); document.getElementById('center-plumb').setAttribute('y2', pivotY - 22);

    const lTopY = ly - stemLen, rTopY = ry - stemLen;
    ['left-stem-outer', 'left-stem-inner'].forEach(id => {
      const el = document.getElementById(id);
      el.setAttribute('x1', lx); el.setAttribute('y1', ly); el.setAttribute('x2', lx); el.setAttribute('y2', lTopY);
    });
    ['right-stem-outer', 'right-stem-inner'].forEach(id => {
      const el = document.getElementById(id);
      el.setAttribute('x1', rx); el.setAttribute('y1', ry); el.setAttribute('x2', rx); el.setAttribute('y2', rTopY);
    });

    panLeftEl.style.width = maxPanWidth + 'px';
    panRightEl.style.width = maxPanWidth + 'px';

    panLeftEl.style.left = lx + 'px'; panLeftEl.style.top = (lTopY - 2) + 'px';
    panRightEl.style.left = rx + 'px'; panRightEl.style.top = (rTopY - 2) + 'px';
  }

  let physicsRafId = null;
  let lastStageW = 0, lastStageH = 0;

  function wakePhysicsLoop() {
    if (physicsRafId === null) {
      physicsRafId = requestAnimationFrame(physicsLoop);
    }
  }

  function physicsLoop() {
    const stage = document.getElementById('stage');
    const sw = stage.clientWidth || window.innerWidth;
    const sh = stage.clientHeight || window.innerHeight;
    if (sw !== lastStageW || sh !== lastStageH) {
      lastStageW = sw;
      lastStageH = sh;
      fxCanvas.width = sw;
      fxCanvas.height = sh;
      updateGeometry(currentAngle);
    }

    const isSymbolic = currentMode === 'symbolic';
    let needsMoreFrames = false;

    if (!isSymbolic) {
      const diff = getPanWeight('right') - getPanWeight('left');
      targetAngle = Math.max(-17, Math.min(17, diff * 1.45));
      angularVelocity += (targetAngle - currentAngle) * 0.055;
      angularVelocity *= 0.80;
      currentAngle += angularVelocity;

      const isSettled = Math.abs(targetAngle - currentAngle) < 0.015 && Math.abs(angularVelocity) < 0.015;
      if (isSettled) {
        currentAngle = targetAngle;
        angularVelocity = 0;
      } else {
        needsMoreFrames = true;
      }
      updateGeometry(currentAngle);
    }

    if (particles.length > 0) {
      updateParticles();
      needsMoreFrames = true;
    } else if (fxCanvas.width > 0 && fxCanvas.height > 0) {
      fxCtx.clearRect(0, 0, fxCanvas.width, fxCanvas.height);
    }

    if (needsMoreFrames) {
      physicsRafId = requestAnimationFrame(physicsLoop);
    } else {
      physicsRafId = null;
    }
  }

  const levelBadgeEl = document.getElementById('level-badge');
  if (levelBadgeEl) {
    levelBadgeEl.addEventListener('click', (ev) => {
      ev.stopPropagation();
      levelBadgeEl.classList.toggle('show-popup');
    });
    document.addEventListener('click', () => {
      levelBadgeEl.classList.remove('show-popup');
    });
  }

  checkResponsiveUI();
  updateProfileHUD();
  applyEquationToBoard(ACADEMY_LEVELS[0]);
  stopEquationTimer();
  wakePhysicsLoop();
  setTimeout(notifyStreamlitFrameHeight, 120);
  setTimeout(notifyStreamlitFrameHeight, 500);
})();
</script>
</body>
</html>
"""

components.html(html_code, height=960, scrolling=False)
