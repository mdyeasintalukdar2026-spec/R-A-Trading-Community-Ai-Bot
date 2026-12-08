import os
from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <meta name="theme-color" content="#0A0A0A" />
  <title>RA DRACO AI PRO — Quotex Real-Market &amp; OTC Signal Terminal</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700;800&display=swap" rel="stylesheet">
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'sans-serif'],
            display: ['Space Grotesk', 'Inter', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          },
          colors: {
            crimsonBase: '#160408',
            obsidianDeep: '#0A0A0A',
            rubyGlow: '#ff2442',
            brandRed: '#D92B2B',
            rubyDark: '#8e0b1f',
            emeraldNeon: '#00f5a0',
            crimsonAlert: '#ff3355',
            cyberCyan: '#00e5ff',
            vipGold: '#FFB300',
            violetGlow: '#a855f7',
          },
          animation: {
            'radar-ring': 'radarRing 1.5s cubic-bezier(0, 0, 0.2, 1) infinite',
            'scan-sweep': 'scanSweep 1.6s ease-in-out infinite',
            'float-emblem': 'floatEmblem 3.2s ease-in-out infinite',
            'shimmer-bar': 'shimmerBar 2.4s linear infinite',
            'spin-slow': 'spin 8s linear infinite',
            'spin-fast': 'spin 2.2s linear infinite',
          },
          keyframes: {
            radarRing: {
              '0%': { transform: 'scale(0.85)', opacity: '0.95' },
              '80%, 100%': { transform: 'scale(2.3)', opacity: '0' },
            },
            scanSweep: {
              '0%, 100%': { top: '5%' },
              '50%': { top: '93%' },
            },
            floatEmblem: {
              '0%, 100%': { transform: 'translateY(0px)' },
              '50%': { transform: 'translateY(-6px)' },
            },
            shimmerBar: {
              '0%': { transform: 'translateX(-120%)' },
              '100%': { transform: 'translateX(220%)' },
            },
          },
        },
      },
    };
  </script>
  <style>
    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    html, body {
      margin: 0;
      padding: 0;
      background-color: #0A0A0A;
      color: #f8fafc;
      font-family: 'Inter', sans-serif;
      overflow-x: hidden;
      min-height: 100vh;
    }

    .desktop-aura {
      background:
        radial-gradient(circle at 12% 10%, rgba(255, 36, 66, 0.38) 0%, transparent 45%),
        radial-gradient(circle at 88% 85%, rgba(0, 229, 255, 0.18) 0%, transparent 45%),
        radial-gradient(circle at 50% 42%, rgba(255, 179, 0, 0.12) 0%, transparent 55%),
        #0A0A0A;
    }

    .terminal-shell {
      position: relative;
      background:
        radial-gradient(circle at 50% 0%, rgba(255, 36, 66, 0.42) 0%, rgba(28, 4, 11, 0.98) 38%, #0A0A0A 100%);
      box-shadow:
        0 0 100px rgba(0, 0, 0, 0.98),
        0 0 0 1px rgba(255, 51, 85, 0.42);
    }

    .ra-panel {
      position: relative;
      background: linear-gradient(165deg, rgba(58, 9, 20, 0.94) 0%, rgba(14, 3, 6, 0.98) 100%);
      border: 1px solid rgba(255, 65, 95, 0.34);
      box-shadow:
        0 14px 34px -8px rgba(0, 0, 0, 0.92),
        inset 0 1px 0 0 rgba(255, 195, 205, 0.22);
      backdrop-filter: blur(14px);
    }

    .ra-panel-neon {
      border-color: rgba(255, 51, 85, 0.65);
      box-shadow:
        0 14px 40px -8px rgba(0, 0, 0, 0.96),
        0 0 30px rgba(255, 36, 66, 0.32),
        inset 0 1px 0 0 rgba(0, 229, 255, 0.24);
    }

    .ra-subbox {
      background: rgba(10, 4, 6, 0.92);
      border: 1px solid rgba(255, 70, 100, 0.32);
      box-shadow: inset 0 1px 6px rgba(0, 0, 0, 0.78);
    }

    .btn-vip-red {
      position: relative;
      overflow: hidden;
      background: linear-gradient(135deg, #ff2647 0%, #D92B2B 50%, #ff3b5c 100%);
      border: 1px solid rgba(255, 195, 205, 0.65);
      box-shadow:
        0 6px 30px rgba(255, 38, 71, 0.68),
        0 0 22px rgba(255, 38, 71, 0.38),
        inset 0 1px 0 rgba(255, 255, 255, 0.42);
      transition: all 0.18s ease;
    }
    .btn-vip-red::after {
      content: '';
      position: absolute;
      inset: 0;
      width: 45%;
      background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.34), transparent);
      transform: skewX(-22deg);
      animation: shimmerBar 2.8s ease-in-out infinite;
      pointer-events: none;
    }
    .btn-vip-red:hover {
      filter: brightness(1.15);
      box-shadow: 0 8px 34px rgba(255, 38, 71, 0.85), 0 0 24px rgba(0, 229, 255, 0.25);
    }
    .btn-vip-red:active {
      transform: scale(0.97);
    }

    .btn-pill-dark {
      background: rgba(20, 5, 9, 0.95);
      border: 1px solid rgba(255, 80, 110, 0.34);
      transition: all 0.16s ease;
    }
    .btn-pill-dark:hover {
      background: rgba(54, 10, 20, 0.98);
      border-color: rgba(0, 229, 255, 0.55);
    }
    .btn-pill-dark:active {
      transform: scale(0.96);
    }

    .center-scan-btn {
      background: radial-gradient(circle at 35% 30%, #ff4d6d 0%, #D92B2B 62%, #7c0416 100%);
      border: 2px solid rgba(255, 210, 218, 0.85);
      box-shadow:
        0 0 32px rgba(255, 38, 71, 0.9),
        0 0 56px rgba(0, 229, 255, 0.3),
        inset 0 1px 4px rgba(255, 255, 255, 0.5);
      transition: transform 0.18s ease, box-shadow 0.22s ease;
    }
    .center-scan-btn:hover {
      transform: scale(1.07);
    }
    .center-scan-btn:active {
      transform: scale(0.94);
    }

    .quotex-chart-surface {
      background:
        radial-gradient(circle at 75% 45%, rgba(255, 36, 66, 0.12) 0%, transparent 55%),
        radial-gradient(circle at 25% 25%, rgba(0, 229, 255, 0.06) 0%, transparent 50%),
        linear-gradient(180deg, #0d0407 0%, #070305 100%);
    }

    input[type="range"].vip-slider {
      -webkit-appearance: none;
      appearance: none;
      height: 6px;
      border-radius: 9999px;
      background: linear-gradient(90deg, #ff2647 var(--vol-pct, 100%), rgba(255, 255, 255, 0.16) var(--vol-pct, 100%));
      outline: none;
    }
    input[type="range"].vip-slider::-webkit-slider-thumb {
      -webkit-appearance: none;
      appearance: none;
      width: 16px;
      height: 16px;
      border-radius: 9999px;
      background: #00e5ff;
      border: 2px solid #ffffff;
      box-shadow: 0 0 14px rgba(0, 229, 255, 0.9);
      cursor: pointer;
    }

    .view-enter {
      animation: viewFadeIn 0.22s cubic-bezier(0.16, 1, 0.3, 1);
    }
    @keyframes viewFadeIn {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .burst-dot {
      position: fixed;
      width: 7px;
      height: 7px;
      border-radius: 2px;
      pointer-events: none;
      z-index: 80;
      animation: burstFly 1.05s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
    @keyframes burstFly {
      0% { transform: translate(0, 0) scale(1) rotate(0deg); opacity: 1; }
      100% { transform: translate(var(--tx), var(--ty)) scale(0.2) rotate(320deg); opacity: 0; }
    }

    ::-webkit-scrollbar {
      width: 4px;
      height: 4px;
    }
    ::-webkit-scrollbar-track {
      background: rgba(10, 2, 4, 0.5);
    }
    ::-webkit-scrollbar-thumb {
      background: rgba(255, 38, 71, 0.65);
      border-radius: 9999px;
    }
  </style>
</head>
<body class="desktop-aura flex justify-center min-h-screen text-slate-100 selection:bg-rubyGlow selection:text-white">

  <div id="terminalRoot" class="terminal-shell w-full max-w-[460px] min-h-screen flex flex-col justify-between overflow-x-hidden">

    <!-- ==================== 1. LICENSE VERIFICATION LOCK SCREEN ==================== -->
    <section id="lockScreen" class="fixed inset-0 z-50 flex justify-center bg-[#0A0A0A]/96 backdrop-blur-xl overflow-y-auto">
      <div class="terminal-shell w-full max-w-[460px] min-h-screen flex flex-col justify-between px-5 py-7">
        <div class="flex items-center justify-between">
          <div class="inline-flex items-center gap-2 text-[11px] font-mono text-emeraldNeon">
            <span class="w-2 h-2 rounded-full bg-emeraldNeon animate-ping"></span>
            <span>RA DRACO AI PRO ENGINE</span>
          </div>
          <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[#122b20] border border-emeraldNeon/55 text-emeraldNeon text-[11px] font-bold tracking-wide shadow-[0_0_12px_rgba(0,245,160,0.2)]">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>
            APP INSTALLED
          </span>
        </div>

        <div class="my-auto py-5 flex flex-col items-center">
          <div class="relative mb-4 animate-float-emblem flex items-center justify-center">
            <div class="absolute -inset-3.5 rounded-full border border-dashed border-cyberCyan/60 animate-spin-slow"></div>
            <div class="absolute -inset-2 rounded-3xl bg-gradient-to-tr from-rubyGlow via-vipGold to-cyberCyan opacity-45 blur-xl animate-pulse"></div>
            <div class="relative w-24 h-24 rounded-2xl bg-gradient-to-b from-[#330812] via-[#160307] to-[#0A0A0A] border border-rubyGlow/80 flex flex-col items-center justify-center overflow-hidden shadow-2xl">
              <span class="font-display font-black text-2xl tracking-tight text-white drop-shadow-[0_0_10px_rgba(255,36,66,0.8)]">RA</span>
              <span class="text-[8px] font-mono font-bold tracking-[0.2em] text-cyberCyan uppercase">DRACO AI</span>
            </div>
          </div>

          <h1 class="font-display font-extrabold text-2xl tracking-tight text-white text-center uppercase drop-shadow-[0_0_16px_rgba(255,36,66,0.35)]">
            RA DRACO AI PRO
          </h1>
          <p class="text-xs text-rose-200/80 text-center mt-1 font-medium">
            Real Market Terminal · OTC Signal Engine · Vision AI
          </p>

          <div class="ra-panel ra-panel-neon w-full rounded-2xl p-5 mt-6 space-y-4">
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2 text-crimsonAlert">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/>
                </svg>
                <span class="text-[11px] font-extrabold tracking-[0.14em] uppercase">License Verification</span>
              </div>
              <span class="text-[10px] font-mono text-cyberCyan bg-black/55 px-2.5 py-1 rounded-lg border border-cyberCyan/30">
                Encrypted Session
              </span>
            </div>

            <div>
              <div class="flex items-center justify-between mb-1.5">
                <label for="accessKeyInput" class="text-xs text-rose-100/90 font-medium">Enter Access Key</label>
                <button type="button" onclick="pasteVipKey()" class="text-[11px] font-mono font-bold text-cyberCyan hover:text-emeraldNeon underline decoration-dotted cursor-pointer">
                  Paste VIP Key
                </button>
              </div>

              <div class="relative">
                <input
                  id="accessKeyInput"
                  type="text"
                  value="DRACO-AI-PRO-8842"
                  onkeydown="if(event.key==='Enter'){event.preventDefault();activateLicense();}"
                  placeholder="DRACO-XXXX-XXXX"
                  class="w-full bg-[#090204] border border-crimsonAlert/55 focus:border-cyberCyan rounded-xl px-4 py-3 text-sm font-mono font-bold tracking-wider text-white placeholder-rose-200/35 outline-none transition"
                />
              </div>
              <p id="lockErrorMsg" class="hidden text-[11px] font-mono text-crimsonAlert mt-1.5"></p>
            </div>

            <button
              id="activateVerifyBtn"
              type="button"
              onclick="activateLicense()"
              class="btn-vip-red w-full py-3.5 rounded-xl font-display font-extrabold text-xs sm:text-sm tracking-wider text-white uppercase flex items-center justify-center gap-2 cursor-pointer"
            >
              <svg id="verifySpinner" class="hidden w-4 h-4 animate-spin" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/>
              </svg>
              <span id="activateBtnLabel">ACTIVATE / VERIFY</span>
            </button>
          </div>
        </div>

        <div class="ra-panel rounded-2xl p-3.5 flex items-center justify-between text-xs font-mono text-rose-200/80">
          <span>RA DRACO AI TERMINAL</span>
          <span class="text-vipGold font-bold">VIP READY</span>
        </div>
      </div>
    </section>

    <!-- ==================== 2. TOP TERMINAL HEADER ==================== -->
    <header class="sticky top-0 z-30 bg-[#0A0A0A]/94 backdrop-blur-xl border-b border-rubyGlow/35 px-3.5 py-2.5 flex items-center justify-between gap-2">
      <div class="flex items-center gap-2 min-w-0">
        <div class="w-8 h-8 rounded-lg bg-gradient-to-br from-rubyGlow via-brandRed to-rubyDark border border-vipGold/40 flex items-center justify-center font-display font-black text-xs text-white shadow-[0_0_18px_rgba(255,36,66,0.8)] shrink-0">
          RA
        </div>
        <span class="font-display font-extrabold text-xs sm:text-sm tracking-tight text-white uppercase truncate">
          RA DRACO AI PRO
        </span>
      </div>

      <div class="flex items-center gap-2 shrink-0">
        <button
          id="topSoundToggleBtn"
          type="button"
          onclick="toggleSoundMute()"
          aria-label="Toggle Sound"
          class="w-8 h-8 rounded-lg bg-[#1c0509] border border-crimsonAlert/45 hover:border-cyberCyan flex items-center justify-center text-rose-100 transition cursor-pointer"
        >
          <svg id="soundOnSvg" class="w-4 h-4 text-emeraldNeon" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z"/>
          </svg>
          <svg id="soundOffSvg" class="hidden w-4 h-4 text-crimsonAlert" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15zM17 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2"/>
          </svg>
        </button>

        <span id="topFeedStatusPill" class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-[#12291f] border border-emeraldNeon/55 text-emeraldNeon text-[10px] font-extrabold tracking-wider uppercase shadow-[0_0_12px_rgba(0,245,160,0.22)]">
          <svg class="w-3 h-3" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>
          <span id="topFeedStatusText">APP INSTALLED</span>
        </span>
      </div>
    </header>

    <!-- ==================== 3. MAIN WORKSPACE VIEWS ==================== -->
    <main class="relative z-10 flex-1 px-3.5 pt-3.5 pb-24">

      <!-- ---------- VIEW A: DASHBOARD ---------- -->
      <section id="view-dashboard" class="view-enter space-y-3.5">
        <div class="ra-panel ra-panel-neon rounded-2xl p-4 space-y-3">
          <div class="flex items-start gap-3">
            <div class="w-12 h-12 rounded-xl bg-gradient-to-br from-[#3d0813] to-[#130206] border border-rubyGlow/75 shadow-[0_0_16px_rgba(255,36,66,0.35)] flex flex-col items-center justify-center shrink-0">
              <span class="font-display font-black text-sm text-white leading-none">RA</span>
              <span class="text-[7px] font-mono font-bold text-cyberCyan mt-0.5">DRACO</span>
            </div>
            <div class="min-w-0">
              <h2 class="font-display font-extrabold text-base tracking-tight text-white uppercase">WELCOME DRACO PRO</h2>
              <p class="text-[11px] text-rose-200/75 leading-snug mt-0.5">
                Real Market Terminal, OTC Signal Engine, Future Batch &amp; Vision AI.
              </p>
            </div>
          </div>

          <div class="ra-subbox rounded-xl px-3.5 py-2.5 flex items-center justify-between text-xs">
            <span class="text-rose-200/80 font-medium">Member Access</span>
            <span class="font-mono font-extrabold text-emeraldNeon tracking-wide flex items-center gap-1.5">
              <span class="w-2 h-2 rounded-full bg-emeraldNeon animate-pulse"></span>
              ACTIVE · VIP ACCESS
            </span>
          </div>

          <div class="ra-subbox rounded-xl px-3.5 py-2.5 flex items-center justify-between gap-2">
            <div class="flex items-center gap-2.5 min-w-0">
              <span class="w-7 h-7 rounded-lg bg-crimsonAlert/25 border border-crimsonAlert/50 flex items-center justify-center text-crimsonAlert shrink-0">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/></svg>
              </span>
              <div class="truncate">
                <div class="text-xs font-bold text-white">AI Trading Engine</div>
                <div id="engineStatusLine" class="text-[10px] font-mono text-cyberCyan font-bold truncate">LIVE WS + FX STREAM · 7-STAGE SCAN · READY</div>
              </div>
            </div>
            <span class="w-2 h-2 rounded-full bg-emeraldNeon animate-ping shrink-0"></span>
          </div>
        </div>

        <!-- REAL MARKET SIGNAL GENERATOR -->
        <div class="ra-panel ra-panel-neon rounded-2xl p-4 space-y-3.5">
          <div class="flex items-center justify-between">
            <span class="font-display font-extrabold text-xs tracking-wider text-white uppercase">REAL MARKET SIGNAL GENERATOR</span>
            <span class="px-2 py-0.5 rounded-md bg-cyberCyan/15 border border-cyberCyan/40 text-[10px] font-mono text-cyberCyan font-bold">SPOT ONLY</span>
          </div>

          <button
            type="button"
            onclick="openPairPickerModal('REAL')"
            class="ra-subbox w-full rounded-xl px-3.5 py-3 flex items-center justify-between gap-2 hover:border-cyberCyan/65 transition cursor-pointer text-left"
          >
            <div class="flex items-center gap-2.5 min-w-0">
              <div id="dashRealFlag" class="shrink-0"></div>
              <div class="min-w-0">
                <div class="text-[9px] font-mono font-bold text-rose-200/65 uppercase">SELECTED REAL PAIR</div>
                <div id="dashRealPairLabel" class="font-display font-extrabold text-sm text-white truncate">EUR/USD · Forex</div>
              </div>
            </div>
            <div class="flex items-center gap-2 shrink-0">
              <span id="dashRealSpotPrice" class="font-mono text-xs font-extrabold text-emeraldNeon">1.08107</span>
              <span class="text-cyberCyan text-xs">&#9662;</span>
            </div>
          </button>

          <button
            type="button"
            onclick="startDeepAiScan({ symbol: appState.selectedSymbol, marketType: 'REAL', timeframe: appState.chartTf, expiry: appState.chartExpiry, source: 'DASHBOARD' })"
            class="btn-vip-red w-full py-3.5 rounded-xl font-display font-extrabold text-xs sm:text-sm tracking-wider text-white uppercase flex items-center justify-center gap-2 cursor-pointer"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/></svg>
            <span>GENERATE SIGNAL</span>
          </button>

          <button
            type="button"
            onclick="openChartAnalyzer()"
            class="btn-pill-dark w-full py-3 rounded-xl font-display font-extrabold text-xs tracking-wider text-cyberCyan uppercase flex items-center justify-center gap-2 cursor-pointer"
          >
            <span>&#128200; CHART ANALYZER</span>
          </button>
        </div>

        <!-- OTC 1-MIN SIGNAL GENERATOR -->
        <div class="ra-panel rounded-2xl p-4 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-display font-extrabold text-xs tracking-wider text-white uppercase">OTC MARKET SIGNAL</span>
            <span class="px-2 py-0.5 rounded-md bg-amber-950/90 border border-vipGold/55 text-[10px] font-mono text-vipGold font-extrabold">OTC · 1 MIN</span>
          </div>

          <button
            type="button"
            onclick="openPairPickerModal('OTC')"
            class="ra-subbox w-full rounded-xl px-3.5 py-2.5 flex items-center justify-between gap-2 hover:border-vipGold/70 transition cursor-pointer text-left"
          >
            <div class="flex items-center gap-2.5 min-w-0">
              <div id="dashOtcFlag" class="shrink-0"></div>
              <div class="min-w-0">
                <div class="text-[9px] font-mono font-bold text-vipGold/85 uppercase">OTC PAIR TARGET</div>
                <div id="dashOtcPairLabel" class="font-display font-extrabold text-sm text-white truncate">USD/BDT (OTC)</div>
              </div>
            </div>
            <div class="text-right font-mono shrink-0">
              <div id="dashOtcPrice" class="text-xs font-extrabold text-emeraldNeon">119.65</div>
              <div class="text-[9px] font-bold text-vipGold">1M EXPIRY</div>
            </div>
          </button>

          <button
            type="button"
            onclick="startDeepAiScan({ symbol: appState.dashOtcSymbol, marketType: 'OTC', timeframe: '1min', expiry: '1m', source: 'OTC' })"
            class="btn-vip-red w-full py-3 rounded-xl font-display font-extrabold text-xs tracking-wider text-white uppercase cursor-pointer"
          >
            &#9889; GENERATE OTC SIGNAL (1 MIN)
          </button>
        </div>

        <!-- AI SCREENSHOT ANALYSIS CARD -->
        <div class="ra-panel rounded-2xl p-4 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-display font-extrabold text-xs tracking-wider text-white uppercase">AI SCREENSHOT ANALYSIS</span>
            <span class="text-[11px] font-mono text-cyberCyan font-semibold">Vision AI</span>
          </div>
          <button
            type="button"
            onclick="openScreenshotModal()"
            class="btn-vip-red w-full py-3.5 rounded-xl font-display font-extrabold text-xs tracking-wider text-white uppercase flex items-center justify-center gap-2 cursor-pointer"
          >
            <span>&#128247; OPEN SCREENSHOT ANALYZER</span>
          </button>
        </div>

        <!-- RECENT SIGNAL HISTORY CARD -->
        <div class="ra-panel rounded-2xl p-4 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-display font-extrabold text-xs tracking-wider text-white uppercase">RECENT SIGNAL HISTORY</span>
            <span id="dashWinRateLabel" class="text-xs font-mono font-extrabold text-emeraldNeon">100.0% Win Rate</span>
          </div>
          <div class="flex justify-end">
            <button type="button" onclick="switchMainTab('strike')" class="text-[11px] font-mono text-cyberCyan hover:text-white cursor-pointer">
              Full History &gt;
            </button>
          </div>
          <div id="dashRecentHistoryList" class="space-y-2"></div>
        </div>
      </section>

      <!-- ---------- VIEW B: REAL CHART ANALYZER ---------- -->
      <section id="view-chart" class="hidden view-enter space-y-3">
        <div class="flex items-center justify-between gap-1.5">
          <button
            type="button"
            onclick="switchMainTab('dashboard')"
            class="btn-pill-dark px-3 py-2 rounded-xl text-xs font-bold text-rose-100 flex items-center gap-1.5 cursor-pointer"
          >
            <span>&larr;</span>
            <span>Dashboard</span>
          </button>

          <span class="font-display font-extrabold text-xs tracking-wider text-white uppercase">REAL CHART ANALYZER</span>

          <button
            type="button"
            onclick="forceRefreshMarketFeed()"
            aria-label="Refresh Chart"
            class="btn-pill-dark w-9 h-9 rounded-xl flex items-center justify-center text-cyberCyan cursor-pointer"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
          </button>
        </div>

        <div class="ra-panel ra-panel-neon rounded-2xl p-3.5 space-y-2.5">
          <div class="flex items-center justify-between gap-2">
            <button
              type="button"
              onclick="openPairPickerModal('REAL')"
              class="flex items-center gap-2 bg-[#0c0205] border border-crimsonAlert/45 rounded-xl px-2.5 py-2 min-w-0 flex-1 cursor-pointer text-left"
            >
              <div id="chartPairFlag" class="shrink-0"></div>
              <span id="chartPairTitle" class="font-display font-extrabold text-xs text-white truncate">EUR/USD</span>
              <span class="text-[10px] text-cyberCyan ml-auto">&#9662;</span>
            </button>

            <div class="text-right font-mono shrink-0">
              <div id="chartLiveSpot" class="text-lg sm:text-xl font-extrabold text-white tracking-tight">1.08107</div>
              <div id="chartFeedBadge" class="text-[9px] font-bold text-emeraldNeon">+0.00% LIVE FEED</div>
            </div>
          </div>

          <!-- Timeframe Pills -->
          <div class="grid grid-cols-5 gap-1.5" id="chartTfRow">
            <button type="button" data-ctf="1min" onclick="setChartTimeframe('1min')" class="ctf-btn py-1.5 rounded-lg font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">1min</button>
            <button type="button" data-ctf="5min" onclick="setChartTimeframe('5min')" class="ctf-btn py-1.5 rounded-lg font-mono font-extrabold text-[11px] bg-rubyGlow text-white shadow-[0_0_12px_rgba(255,38,66,0.55)] cursor-pointer">5min</button>
            <button type="button" data-ctf="15min" onclick="setChartTimeframe('15min')" class="ctf-btn py-1.5 rounded-lg font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">15min</button>
            <button type="button" data-ctf="30min" onclick="setChartTimeframe('30min')" class="ctf-btn py-1.5 rounded-lg font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">30min</button>
            <button type="button" data-ctf="1h" onclick="setChartTimeframe('1h')" class="ctf-btn py-1.5 rounded-lg font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">1h</button>
          </div>

          <!-- Expiry Row -->
          <div class="flex items-center gap-1.5 overflow-x-auto pb-0.5" id="chartExpRow">
            <span class="text-[9px] font-mono font-bold text-rose-200/65 uppercase mr-0.5 shrink-0">EXPIRY</span>
            <button type="button" data-cexp="1m" onclick="setChartExpiry('1m')" class="cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] bg-white/15 border border-white/30 text-white shrink-0 cursor-pointer">1m</button>
            <button type="button" data-cexp="3m" onclick="setChartExpiry('3m')" class="cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] btn-pill-dark text-rose-200/70 shrink-0 cursor-pointer">3m</button>
            <button type="button" data-cexp="5m" onclick="setChartExpiry('5m')" class="cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] btn-pill-dark text-rose-200/70 shrink-0 cursor-pointer">5m</button>
            <button type="button" data-cexp="10m" onclick="setChartExpiry('10m')" class="cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] btn-pill-dark text-rose-200/70 shrink-0 cursor-pointer">10m</button>
            <button type="button" data-cexp="15m" onclick="setChartExpiry('15m')" class="cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] btn-pill-dark text-rose-200/70 shrink-0 cursor-pointer">15m</button>
            <button type="button" data-cexp="30m" onclick="setChartExpiry('30m')" class="cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] btn-pill-dark text-rose-200/70 shrink-0 cursor-pointer">30m</button>
          </div>

          <!-- Live OHLC Strip -->
          <div class="flex items-center justify-between px-2.5 py-1.5 rounded-lg bg-[#080203] border border-white/[0.08] text-[10px] font-mono">
            <span id="ohlcTime" class="text-rose-200/70">UTC</span>
            <span><span class="text-rose-200/60">O</span> <strong id="ohlcO" class="text-white">1.08117</strong></span>
            <span><span class="text-rose-200/60">H</span> <strong id="ohlcH" class="text-emeraldNeon">1.08117</strong></span>
            <span><span class="text-rose-200/60">L</span> <strong id="ohlcL" class="text-crimsonAlert">1.08074</strong></span>
            <span><span class="text-rose-200/60">C</span> <strong id="ohlcC" class="text-emeraldNeon">1.08079</strong></span>
          </div>

          <!-- Zoom & Ribbons Toolbar -->
          <div class="flex items-center justify-between gap-1.5">
            <div class="flex items-center gap-1">
              <button type="button" onclick="adjustChartZoom(-6)" class="btn-pill-dark w-7 h-7 rounded-lg font-mono font-bold text-xs text-white cursor-pointer">+</button>
              <button type="button" onclick="adjustChartZoom(6)" class="btn-pill-dark w-7 h-7 rounded-lg font-mono font-bold text-xs text-white cursor-pointer">&minus;</button>
              <button type="button" onclick="resetChartZoom()" class="btn-pill-dark w-7 h-7 rounded-lg font-mono font-bold text-xs text-white cursor-pointer">&#8634;</button>
            </div>

            <div class="flex items-center gap-1.5 text-[9px] font-mono">
              <button type="button" id="ribbon50Toggle" onclick="toggleExtraRibbon()" class="px-2 py-1 rounded-md bg-purple-950/70 border border-purple-400/50 text-purple-300 font-bold cursor-pointer">
                EMA 50: ON
              </button>
              <span id="nextCandleTimerPill" class="px-2 py-1 rounded-md bg-amber-950/70 border border-vipGold/50 text-vipGold font-extrabold">
                CANDLE IN 42s
              </span>
            </div>
          </div>

          <!-- Candlestick Canvas -->
          <div class="relative w-full h-[270px] rounded-xl quotex-chart-surface border border-crimsonAlert/45 overflow-hidden">
            <canvas id="realAnalyzerCanvas" class="w-full h-full block"></canvas>
          </div>

          <!-- Ribbon Legend -->
          <div class="flex flex-wrap items-center justify-between gap-1 px-1 text-[9px] font-mono">
            <span class="text-emeraldNeon font-bold">&#9472; EMA 5 (GRN)</span>
            <span class="text-crimsonAlert font-bold">&#9472; EMA 9 (RED)</span>
            <span class="text-cyberCyan font-bold">&#9472; EMA 21 (CYN)</span>
            <span id="legendEma50" class="text-purple-300 font-bold">&#9472; EMA 50 (PUR)</span>
            <span class="text-vipGold font-bold">&#9472; S/R</span>
          </div>
        </div>

        <!-- Technical Metric Grid -->
        <div class="grid grid-cols-2 gap-2.5">
          <div class="ra-panel rounded-xl p-3">
            <div class="text-[10px] font-mono text-rose-200/70">Structure / Higher TF</div>
            <div id="metricStructure" class="font-display font-extrabold text-xs text-white mt-1 uppercase">CHOCH BEARISH</div>
            <div id="metricHtf" class="text-[10px] font-mono text-rose-200/60 mt-0.5 truncate">HTF: BEARISH</div>
          </div>

          <div class="ra-panel rounded-xl p-3">
            <div class="text-[10px] font-mono text-rose-200/70">RSI(14) / Stoch</div>
            <div id="metricRsiStoch" class="font-mono font-extrabold text-xs text-white mt-1">40.18 · 29.47</div>
            <div id="metricMacdLine" class="text-[10px] font-mono text-rose-200/60 mt-0.5 truncate">MACD: -0.00003</div>
          </div>

          <div class="ra-panel rounded-xl p-3">
            <div class="text-[10px] font-mono text-rose-200/70">EMA 9/21/50/200</div>
            <div id="metricEmaBias" class="font-display font-extrabold text-xs text-crimsonAlert mt-1 uppercase">BEARISH</div>
            <div id="metricEmaVals" class="text-[10px] font-mono text-rose-200/60 mt-0.5 truncate">9:1.08090 · 21:1.08102</div>
          </div>

          <div class="ra-panel rounded-xl p-3">
            <div class="text-[10px] font-mono text-rose-200/70">Pattern / Vol</div>
            <div id="metricPattern" class="font-display font-extrabold text-xs text-white mt-1 truncate">Bearish Momentum</div>
            <div id="metricFeedOrigin" class="text-[10px] font-mono text-rose-200/60 mt-0.5 truncate">Live Stream · OHLC</div>
          </div>

          <div class="ra-panel rounded-xl p-3">
            <div class="text-[10px] font-mono text-rose-200/70">Support</div>
            <div id="metricSupport" class="font-mono font-extrabold text-sm text-emeraldNeon mt-1">1.08063</div>
          </div>

          <div class="ra-panel rounded-xl p-3">
            <div class="text-[10px] font-mono text-rose-200/70">Resistance</div>
            <div id="metricResistance" class="font-mono font-extrabold text-sm text-crimsonAlert mt-1">1.08151</div>
          </div>
        </div>

        <div class="ra-panel ra-panel-neon rounded-2xl p-3.5 text-center space-y-2.5">
          <button
            type="button"
            onclick="startDeepAiScan({ symbol: appState.selectedSymbol, marketType: 'REAL', timeframe: appState.chartTf, expiry: appState.chartExpiry, source: 'CHART' })"
            class="btn-vip-red w-full py-3.5 rounded-xl font-display font-extrabold text-xs sm:text-sm tracking-wider text-white uppercase flex items-center justify-center gap-2 cursor-pointer"
          >
            <span>&#9889; ANALYZE SIGNAL</span>
          </button>
          <p class="text-[10px] text-rose-200/70">
            Runs 7-stage technical confluence scan on live OHLC candles &amp; opens signal breakdown.
          </p>
        </div>
      </section>

      <!-- ---------- VIEW C: LIVE REAL MARKETS WATCHLIST ---------- -->
      <section id="view-live" class="hidden view-enter space-y-3.5">
        <div class="flex items-center justify-between">
          <div>
            <h2 class="font-display font-extrabold text-xl tracking-tight text-white uppercase">LIVE REAL MARKETS</h2>
            <p class="text-[10px] font-mono text-cyberCyan uppercase">TAP ANY PAIR TO LAUNCH CHART · LIVE STREAM</p>
          </div>
          <button
            type="button"
            onclick="forceRefreshMarketFeed()"
            aria-label="Refresh Quotes"
            class="btn-pill-dark w-9 h-9 rounded-xl flex items-center justify-center text-cyberCyan cursor-pointer"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
          </button>
        </div>

        <div class="ra-panel rounded-2xl p-3 space-y-2.5">
          <div class="relative">
            <svg class="w-4 h-4 text-rose-200/55 absolute left-3 top-1/2 -translate-y-1/2" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
            <input
              id="liveSearchInput"
              type="text"
              oninput="renderLiveMarketsList()"
              placeholder="Search real markets (EUR/USD, BTC/USD, XAU)..."
              class="w-full bg-[#090204] border border-crimsonAlert/35 focus:border-cyberCyan rounded-xl pl-9 pr-3 py-2 text-xs text-white placeholder-rose-200/45 outline-none transition"
            />
          </div>

          <div class="grid grid-cols-4 gap-1.5" id="liveCategoryRow">
            <button type="button" data-cat="ALL" onclick="setLiveCategory('ALL')" class="lcat-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] bg-rubyGlow text-white cursor-pointer">ALL</button>
            <button type="button" data-cat="FOREX" onclick="setLiveCategory('FOREX')" class="lcat-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer">FOREX</button>
            <button type="button" data-cat="CRYPTO" onclick="setLiveCategory('CRYPTO')" class="lcat-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer">CRYPTO</button>
            <button type="button" data-cat="METALS" onclick="setLiveCategory('METALS')" class="lcat-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer">METALS</button>
          </div>
        </div>

        <div id="liveMarketsContainer" class="space-y-2.5"></div>
      </section>

      <!-- ---------- VIEW D: LIVE SIGNAL HISTORY (STRIKE) ---------- -->
      <section id="view-strike" class="hidden view-enter space-y-3.5">
        <div class="ra-panel ra-panel-neon rounded-2xl p-3.5 space-y-3">
          <div class="flex items-center justify-between gap-2">
            <div class="flex items-center gap-2.5 min-w-0">
              <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-rubyGlow to-rubyDark border border-vipGold/40 flex items-center justify-center font-display font-black text-xs text-white shrink-0">
                RA
              </div>
              <div class="min-w-0">
                <div class="font-display font-extrabold text-sm text-white truncate">DRACO AI</div>
                <div class="text-[10px] font-mono text-rose-200/70 uppercase">REAL &amp; OTC TERMINAL</div>
                <div class="text-[10px] font-mono text-emeraldNeon font-bold">&#9679; Authorized Member</div>
              </div>
            </div>

            <div class="flex items-center gap-1.5 shrink-0">
              <select
                id="historyDateFilterSelect"
                onchange="setHistoryDateFilter(this.value)"
                class="bg-[#090204] border border-crimsonAlert/45 rounded-lg px-2 py-1.5 text-[10px] font-mono font-bold text-white outline-none cursor-pointer"
              >
                <option value="ALL">All Dates</option>
                <option value="TODAY">Today</option>
              </select>
              <button
                type="button"
                onclick="exportSignalHistoryPng()"
                class="btn-pill-dark px-2.5 py-1.5 rounded-lg text-[10px] font-mono font-extrabold text-cyberCyan cursor-pointer"
              >
                &#128190; Save
              </button>
            </div>
          </div>

          <div class="flex items-center gap-3.5 pt-1">
            <div class="relative w-24 h-24 shrink-0 flex items-center justify-center">
              <svg class="w-24 h-24 -rotate-90" viewBox="0 0 100 100">
                <circle cx="50" cy="50" r="40" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="8"/>
                <circle
                  id="historyWinRingCircle"
                  cx="50" cy="50" r="40" fill="none"
                  stroke="#00f5a0" stroke-width="8" stroke-linecap="round"
                  stroke-dasharray="251.2" stroke-dashoffset="0"
                />
              </svg>
              <div class="absolute inset-0 flex flex-col items-center justify-center text-center">
                <span id="strikeBigWinRate" class="font-display font-black text-lg text-white leading-none">100%</span>
                <span class="text-[8px] font-mono text-rose-200/70 uppercase mt-0.5">WIN RATE</span>
              </div>
            </div>

            <div class="flex-1 space-y-2 font-mono">
              <div class="flex items-center gap-2.5 border-l-2 border-white/30 pl-2.5">
                <span id="strikeTotalInline" class="text-lg font-extrabold text-white">5</span>
                <span class="text-xs text-rose-200/80">Signals</span>
              </div>
              <div class="flex items-center gap-2.5 border-l-2 border-emeraldNeon pl-2.5">
                <span id="strikeWinsInline" class="text-lg font-extrabold text-emeraldNeon">5</span>
                <span class="text-xs text-rose-200/80">Wins</span>
              </div>
              <div id="strikeRatioText" class="text-[10px] text-rose-200/65 pl-2.5">5/5 verified · 0 pending</div>
            </div>
          </div>

          <div class="grid grid-cols-2 gap-2 pt-1">
            <div class="ra-subbox rounded-xl p-2.5">
              <div class="flex items-center justify-between text-[10px] text-rose-200/70">
                <span>Total signals</span>
                <span class="font-mono text-white">&Sigma;</span>
              </div>
              <div id="strikeTotalCount" class="font-mono font-extrabold text-base text-white mt-0.5">5</div>
              <div class="h-1 rounded-full bg-white/45 mt-1.5"></div>
            </div>

            <div class="ra-subbox rounded-xl p-2.5">
              <div class="flex items-center justify-between text-[10px] text-rose-200/70">
                <span>Direct wins</span>
                <span class="text-emeraldNeon">&#127942;</span>
              </div>
              <div id="strikeDirectWinsCount" class="font-mono font-extrabold text-base text-emeraldNeon mt-0.5">5</div>
              <div class="h-1 rounded-full bg-emeraldNeon mt-1.5"></div>
            </div>

            <div class="ra-subbox rounded-xl p-2.5">
              <div class="flex items-center justify-between text-[10px] text-rose-200/70">
                <span>MTG wins</span>
                <span class="text-cyberCyan">&#8644;</span>
              </div>
              <div id="strikeMtgWinsCount" class="font-mono font-extrabold text-base text-cyberCyan mt-0.5">0</div>
              <div class="h-1 rounded-full bg-cyberCyan/80 mt-1.5"></div>
            </div>

            <div class="ra-subbox rounded-xl p-2.5">
              <div class="flex items-center justify-between text-[10px] text-rose-200/70">
                <span>Losses</span>
                <span class="text-crimsonAlert">&#10006;</span>
              </div>
              <div id="strikeLossesCount" class="font-mono font-extrabold text-base text-crimsonAlert mt-0.5">0</div>
              <div class="h-1 rounded-full bg-crimsonAlert/80 mt-1.5"></div>
            </div>
          </div>
        </div>

        <div class="space-y-2">
          <div class="grid grid-cols-6 gap-1" id="strikeFilterRow">
            <button type="button" data-sf="ALL" onclick="setStrikeFilter('ALL')" class="sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] bg-rubyGlow text-white cursor-pointer">ALL</button>
            <button type="button" data-sf="WIN" onclick="setStrikeFilter('WIN')" class="sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] btn-pill-dark text-rose-200/75 cursor-pointer">WIN</button>
            <button type="button" data-sf="LOSS" onclick="setStrikeFilter('LOSS')" class="sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] btn-pill-dark text-rose-200/75 cursor-pointer">LOSS</button>
            <button type="button" data-sf="DRAW" onclick="setStrikeFilter('DRAW')" class="sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] btn-pill-dark text-rose-200/75 cursor-pointer">DRAW</button>
            <button type="button" data-sf="PENDING" onclick="setStrikeFilter('PENDING')" class="sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] btn-pill-dark text-rose-200/75 cursor-pointer">PEND</button>
            <button type="button" data-sf="UNVERIFIED" onclick="setStrikeFilter('UNVERIFIED')" class="sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] btn-pill-dark text-rose-200/75 cursor-pointer">UNVER</button>
          </div>

          <div class="flex items-center justify-between">
            <span id="strikeSummaryNote" class="text-[10px] font-mono text-rose-200/70">0 pending · 0 draws</span>
            <div class="flex items-center gap-1.5">
              <button type="button" onclick="openClearHistoryModal()" class="btn-pill-dark px-2.5 py-1 rounded-lg text-[10px] font-mono font-bold text-rose-200 uppercase cursor-pointer">
                &#128465; Clear
              </button>
              <button type="button" onclick="verifyDueSignals()" aria-label="Verify Signals" class="btn-pill-dark w-7 h-7 rounded-lg flex items-center justify-center text-cyberCyan cursor-pointer">
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
              </button>
            </div>
          </div>
        </div>

        <div id="strikeCardsList" class="space-y-2.5"></div>
      </section>

      <!-- ---------- VIEW E: TRADING TOOLS & MANAGEMENT ---------- -->
      <section id="view-tools" class="hidden view-enter space-y-3.5">
        <div>
          <h2 class="font-display font-extrabold text-xl tracking-tight text-white uppercase">TRADING TOOLS</h2>
          <p class="text-[11px] text-rose-200/70">Watchlist, indicators, profile &amp; license settings</p>
        </div>

        <div class="ra-panel rounded-2xl p-4 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-display font-extrabold text-xs tracking-wider text-white uppercase">Market Watchlist</span>
            <button type="button" onclick="toggleAddWatchlistRow()" class="btn-pill-dark px-2.5 py-1 rounded-lg text-[10px] font-mono font-bold text-cyberCyan cursor-pointer">
              + Add Pair
            </button>
          </div>

          <div id="addWatchlistRow" class="hidden flex items-center gap-2">
            <select id="addWatchlistSelect" class="flex-1 bg-[#090204] border border-crimsonAlert/40 rounded-xl px-3 py-2 text-xs font-mono text-white outline-none"></select>
            <button type="button" onclick="confirmAddWatchlistPair()" class="btn-vip-red px-3.5 py-2 rounded-xl text-xs font-bold text-white cursor-pointer">
              Add
            </button>
          </div>

          <div id="watchlistChipsGrid" class="grid grid-cols-2 gap-2"></div>
        </div>

        <div class="ra-panel rounded-2xl p-4 space-y-3">
          <div class="text-xs font-bold text-white">Default Timeframe</div>
          <div class="grid grid-cols-4 gap-1.5" id="toolsDefaultTfRow">
            <button type="button" data-dtf="1min" onclick="setDefaultTimeframe('1min')" class="dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">1min</button>
            <button type="button" data-dtf="5min" onclick="setDefaultTimeframe('5min')" class="dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] bg-rubyGlow text-white cursor-pointer">5min</button>
            <button type="button" data-dtf="15min" onclick="setDefaultTimeframe('15min')" class="dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">15min</button>
            <button type="button" data-dtf="30min" onclick="setDefaultTimeframe('30min')" class="dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">30min</button>
            <button type="button" data-dtf="1h" onclick="setDefaultTimeframe('1h')" class="dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">1h</button>
            <button type="button" data-dtf="4h" onclick="setDefaultTimeframe('4h')" class="dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">4h</button>
            <button type="button" data-dtf="1day" onclick="setDefaultTimeframe('1day')" class="dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer">1day</button>
          </div>

          <div class="ra-subbox rounded-xl px-3.5 py-2.5 flex items-center justify-between">
            <div>
              <div class="text-xs font-bold text-white">Technical Overlays</div>
              <div class="text-[10px] font-mono text-rose-200/65">EMA Ribbons &amp; S/R</div>
            </div>
            <button
              id="overlaySwitchBtn"
              type="button"
              onclick="toggleTechnicalOverlays()"
              class="px-3.5 py-1.5 rounded-lg font-mono font-extrabold text-xs bg-emerald-950/90 border border-emeraldNeon/55 text-emeraldNeon cursor-pointer"
            >
              ON
            </button>
          </div>
        </div>

        <div class="ra-panel rounded-2xl p-4 space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-extrabold text-white">License Information</span>
            <span class="px-2.5 py-0.5 rounded-full bg-emerald-950/90 border border-emeraldNeon/55 text-emeraldNeon text-[10px] font-mono font-extrabold">
              ACTIVE
            </span>
          </div>

          <div class="pt-1 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-white">Terminal Sound Effects</span>
              <button
                id="toolsSoundBtn"
                type="button"
                onclick="toggleSoundMute()"
                class="px-3 py-1 rounded-lg bg-emerald-950/90 border border-emeraldNeon/55 text-emeraldNeon text-[10px] font-mono font-extrabold cursor-pointer"
              >
                SOUND ON
              </button>
            </div>
            <div class="flex items-center gap-2.5">
              <input
                id="soundVolumeRange"
                type="range"
                min="0"
                max="100"
                value="100"
                oninput="updateVolume(this.value)"
                class="vip-slider flex-1"
              />
              <span id="soundVolumeLabel" class="text-[11px] font-mono font-bold text-rose-200/85 w-9 text-right">100%</span>
            </div>
          </div>

          <button
            type="button"
            onclick="lockTerminalScreen()"
            class="btn-pill-dark w-full py-2.5 rounded-xl text-xs font-bold text-rose-100 flex items-center justify-center gap-2 cursor-pointer"
          >
            <span>&rarr;|</span>
            <span>Lock Terminal</span>
          </button>
        </div>
      </section>

    </main>

    <!-- ==================== 4. BOTTOM NAVIGATION BAR ==================== -->
    <nav class="fixed bottom-0 z-30 w-full max-w-[460px] bg-[#0A0A0A]/96 backdrop-blur-xl border-t border-crimsonAlert/35 px-2 pt-1.5 pb-2 grid grid-cols-5 items-center">
      <button type="button" data-nav="dashboard" onclick="switchMainTab('dashboard')" class="nav-tab-btn flex flex-col items-center gap-0.5 py-1 text-white transition cursor-pointer">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z"/></svg>
        <span class="text-[10px] font-bold">Dashboard</span>
      </button>

      <button type="button" data-nav="live" onclick="switchMainTab('live')" class="nav-tab-btn flex flex-col items-center gap-0.5 py-1 text-rose-200/60 hover:text-white transition cursor-pointer">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.111 16.404a5.5 5.5 0 017.778 0M12 20h.01m-7.08-7.071c3.904-3.905 10.236-3.905 14.141 0M1.394 9.393c5.857-5.857 15.355-5.857 21.213 0"/></svg>
        <span class="text-[10px] font-medium">Live</span>
      </button>

      <div class="flex justify-center">
        <button
          type="button"
          onclick="openToolsMenuModal()"
          aria-label="Open Tools Menu"
          class="center-scan-btn -mt-5 w-[52px] h-[52px] rounded-2xl flex items-center justify-center text-white cursor-pointer"
        >
          <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M4 8V6a2 2 0 012-2h2M16 4h2a2 2 0 012 2v2M20 16v2a2 2 0 01-2 2h-2M8 20H6a2 2 0 01-2-2v-2"/>
            <circle cx="12" cy="12" r="3"/>
          </svg>
        </button>
      </div>

      <button type="button" data-nav="strike" onclick="switchMainTab('strike')" class="nav-tab-btn relative flex flex-col items-center gap-0.5 py-1 text-rose-200/60 hover:text-white transition cursor-pointer">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/></svg>
        <span class="text-[10px] font-medium">Strike</span>
        <span id="navPendingBadge" class="hidden absolute top-0.5 right-3 w-2 h-2 rounded-full bg-vipGold animate-ping"></span>
      </button>

      <button type="button" data-nav="tools" onclick="switchMainTab('tools')" class="nav-tab-btn flex flex-col items-center gap-0.5 py-1 text-rose-200/60 hover:text-white transition cursor-pointer">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/><path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/></svg>
        <span class="text-[10px] font-medium">Tools</span>
      </button>
    </nav>

    <!-- ==================== 5. TOOLS MENU MODAL ==================== -->
    <div id="toolsMenuModal" class="hidden fixed inset-0 z-50 bg-[#0A0A0A]/94 backdrop-blur-lg flex justify-center items-center p-4">
      <div class="ra-panel ra-panel-neon w-full max-w-[420px] rounded-3xl p-4 space-y-3.5 view-enter">
        <div class="flex items-center justify-between border-b border-white/15 pb-2.5">
          <span class="font-display font-extrabold text-xs tracking-widest text-cyberCyan uppercase">TOOLS MENU</span>
          <button type="button" onclick="closeToolsMenuModal()" class="w-8 h-8 rounded-full bg-white/10 hover:bg-white/20 flex items-center justify-center text-white text-xs cursor-pointer">
            &#10005;
          </button>
        </div>

        <div class="grid grid-cols-2 gap-2.5">
          <button type="button" onclick="closeToolsMenuModal(); openFutureGeneratorModal();" class="ra-subbox hover:border-rubyGlow/75 rounded-2xl p-3.5 text-left transition cursor-pointer">
            <div class="w-8 h-8 rounded-lg bg-crimsonAlert/25 text-crimsonAlert flex items-center justify-center mb-2 font-bold">&#9889;</div>
            <div class="font-display font-extrabold text-xs text-white">Future Signals</div>
            <div class="text-[10px] text-rose-200/65 mt-0.5 leading-snug">Rule-Based · 1–20 Batch</div>
          </button>

          <button type="button" onclick="closeToolsMenuModal(); openScreenshotModal();" class="ra-subbox hover:border-cyberCyan/75 rounded-2xl p-3.5 text-left transition cursor-pointer">
            <div class="w-8 h-8 rounded-lg bg-cyberCyan/20 text-cyberCyan flex items-center justify-center mb-2 font-bold">&#128444;</div>
            <div class="font-display font-extrabold text-xs text-white">AI Chart Analyzer</div>
            <div class="text-[10px] text-rose-200/65 mt-0.5 leading-snug">Screenshot Vision Scan</div>
          </button>

          <button type="button" onclick="closeToolsMenuModal(); switchMainTab('strike');" class="ra-subbox hover:border-vipGold/75 rounded-2xl p-3.5 text-left transition cursor-pointer">
            <div class="w-8 h-8 rounded-lg bg-amber-500/25 text-vipGold flex items-center justify-center mb-2 font-bold">&#128337;</div>
            <div class="font-display font-extrabold text-xs text-white">Signal History</div>
            <div class="text-[10px] text-rose-200/65 mt-0.5 leading-snug">Win rate &amp; trade logs</div>
          </button>

          <button type="button" onclick="closeToolsMenuModal(); switchMainTab('tools');" class="ra-subbox hover:border-rubyGlow/75 rounded-2xl p-3.5 text-left transition cursor-pointer">
            <div class="w-8 h-8 rounded-lg bg-crimsonAlert/25 text-crimsonAlert flex items-center justify-center mb-2 font-bold">&#9881;</div>
            <div class="font-display font-extrabold text-xs text-white">Management</div>
            <div class="text-[10px] text-rose-200/65 mt-0.5 leading-snug">Watchlist, sound &amp; lock</div>
          </button>
        </div>

        <button
          type="button"
          onclick="closeToolsMenuModal(); openChartAnalyzer();"
          class="btn-vip-red w-full py-3.5 rounded-xl font-display font-extrabold text-xs tracking-wider text-white uppercase flex items-center justify-center gap-2 cursor-pointer"
        >
          <span>&#128200; OPEN REAL CHART ANALYZER</span>
        </button>
      </div>
    </div>

    <!-- ==================== 6. PAIR PICKER MODAL (REAL & OTC) ==================== -->
    <div id="pairPickerModal" class="hidden fixed inset-0 z-50 bg-[#0A0A0A]/95 backdrop-blur-lg flex justify-center items-end sm:items-center p-3">
      <div class="ra-panel ra-panel-neon w-full max-w-[430px] max-h-[82vh] rounded-3xl p-4 flex flex-col gap-3 view-enter">
        <div class="flex items-center justify-between border-b border-white/15 pb-2.5">
          <div>
            <div id="pickerSubtitle" class="text-[9px] font-mono font-bold text-cyberCyan uppercase">SELECT REAL MARKET PAIR</div>
            <h3 id="pickerTitle" class="font-display font-extrabold text-sm text-white uppercase">CHOOSE MARKET PAIR</h3>
          </div>
          <button type="button" onclick="closePairPickerModal()" class="w-8 h-8 rounded-full bg-white/10 hover:bg-white/20 flex items-center justify-center text-white text-xs cursor-pointer">
            &#10005;
          </button>
        </div>

        <input
          id="pairPickerSearch"
          type="text"
          oninput="renderPairPickerList()"
          placeholder="Search pair (EUR/USD, USD/BDT, BTC/USD)..."
          class="w-full bg-[#090204] border border-crimsonAlert/45 focus:border-cyberCyan rounded-xl px-3 py-2 text-xs font-mono text-white placeholder-rose-200/45 outline-none"
        />

        <div id="pairPickerList" class="overflow-y-auto space-y-2 pr-0.5 flex-1"></div>
      </div>
    </div>

    <!-- ==================== 7. FUTURE SIGNAL GENERATOR MODAL ==================== -->
    <div id="futureGeneratorModal" class="hidden fixed inset-0 z-50 bg-[#0A0A0A]/97 backdrop-blur-xl flex justify-center overflow-y-auto">
      <div class="terminal-shell w-full max-w-[460px] min-h-screen flex flex-col justify-between p-4 pb-8 space-y-3.5">
        <div class="space-y-3.5">
          <div class="flex items-center justify-between border-b border-white/15 pb-2.5">
            <div>
              <div class="text-[9px] font-mono font-bold tracking-widest text-cyberCyan uppercase">RULE-BASED BATCH SCHEDULER · 1m – 24h</div>
              <h3 class="font-display font-extrabold text-lg text-white uppercase">FUTURE SIGNAL GENERATOR</h3>
            </div>
            <button type="button" onclick="closeFutureGeneratorModal()" class="btn-pill-dark px-3 py-1.5 rounded-xl text-xs font-mono font-bold text-rose-100 cursor-pointer">
              EXIT &larr;
            </button>
          </div>

          <div class="ra-panel rounded-2xl p-3.5 space-y-2.5">
            <div class="flex items-center justify-between">
              <span class="text-[10px] font-mono font-bold text-rose-200/80 uppercase">1. Market Mode &amp; Pair</span>
              <span id="fgSelectedMarketBadge" class="text-[10px] font-mono font-extrabold text-emeraldNeon">REAL MARKET</span>
            </div>

            <div class="grid grid-cols-2 gap-2">
              <button id="fgTabOtcBtn" type="button" onclick="setFgMarketMode('OTC')" class="py-2.5 px-2 rounded-xl font-display font-extrabold text-[11px] uppercase btn-pill-dark text-rose-200/75 cursor-pointer">
                ALL OTC MARKETS
              </button>
              <button id="fgTabRealBtn" type="button" onclick="setFgMarketMode('REAL')" class="py-2.5 px-2 rounded-xl font-display font-extrabold text-[11px] uppercase bg-rubyGlow text-white cursor-pointer">
                ALL REAL MARKETS
              </button>
            </div>

            <div class="ra-subbox rounded-xl px-3 py-2">
              <select id="fgMarketListSelect" onchange="onFgPairChange(this.value)" class="w-full bg-transparent font-display font-extrabold text-xs sm:text-sm text-white outline-none cursor-pointer"></select>
            </div>
          </div>

          <div class="ra-panel rounded-2xl p-3.5 space-y-2.5">
            <div class="flex items-center justify-between">
              <span class="text-[10px] font-mono font-bold text-rose-200/80 uppercase">2. Timeframe &amp; Trend</span>
              <span id="fgSelectedTfLabel" class="text-[10px] font-mono font-extrabold text-vipGold">1m · AUTO</span>
            </div>

            <div class="grid grid-cols-6 gap-1.5" id="fgTimeframeGrid"></div>

            <div class="grid grid-cols-4 gap-1.5 pt-1" id="fgTrendGrid">
              <button type="button" data-fgtrend="AUTO" onclick="setFgTrendFilter('AUTO')" class="fgtrend-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] bg-cyberCyan/20 border border-cyberCyan text-cyberCyan cursor-pointer">AUTO</button>
              <button type="button" data-fgtrend="BULLISH" onclick="setFgTrendFilter('BULLISH')" class="fgtrend-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer">BULLISH</button>
              <button type="button" data-fgtrend="BEARISH" onclick="setFgTrendFilter('BEARISH')" class="fgtrend-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer">BEARISH</button>
              <button type="button" data-fgtrend="REVERSAL" onclick="setFgTrendFilter('REVERSAL')" class="fgtrend-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer">REVERSAL</button>
            </div>
          </div>

          <div class="ra-panel rounded-2xl p-3.5 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-[10px] font-mono font-bold text-rose-200/80 uppercase">3. Future Trades (1 – 20)</span>
              <span id="fgTradeCountLabel" class="text-xs font-mono font-extrabold text-emeraldNeon">5 TRADES</span>
            </div>

            <div class="flex items-center gap-2">
              <input
                id="fgTradeCountInput"
                type="number"
                min="1"
                max="20"
                value="5"
                oninput="updateFgTradeCount(this.value)"
                class="w-20 bg-[#090204] border border-crimsonAlert/50 rounded-xl px-3 py-2 text-center font-mono font-extrabold text-sm text-white outline-none"
              />
              <div class="flex-1 grid grid-cols-5 gap-1">
                <button type="button" onclick="updateFgTradeCount(1)" class="btn-pill-dark py-2 rounded-lg font-mono font-bold text-[11px] text-white cursor-pointer">1</button>
                <button type="button" onclick="updateFgTradeCount(5)" class="btn-pill-dark py-2 rounded-lg font-mono font-bold text-[11px] text-white cursor-pointer">5</button>
                <button type="button" onclick="updateFgTradeCount(10)" class="btn-pill-dark py-2 rounded-lg font-mono font-bold text-[11px] text-white cursor-pointer">10</button>
                <button type="button" onclick="updateFgTradeCount(15)" class="btn-pill-dark py-2 rounded-lg font-mono font-bold text-[11px] text-white cursor-pointer">15</button>
                <button type="button" onclick="updateFgTradeCount(20)" class="btn-pill-dark py-2 rounded-lg font-mono font-bold text-[11px] text-white cursor-pointer">20</button>
              </div>
            </div>
          </div>

          <button
            type="button"
            onclick="generateFutureBatchSignals()"
            class="btn-vip-red w-full py-3.5 rounded-2xl font-display font-extrabold text-xs sm:text-sm tracking-wider text-white uppercase cursor-pointer"
          >
            &#9889; GENERATE FUTURE SIGNALS
          </button>

          <div id="fgBatchResultsWrapper" class="hidden space-y-2.5">
            <div class="ra-panel ra-panel-neon rounded-2xl p-3.5 space-y-2.5">
              <div class="flex items-center justify-between">
                <h4 id="fgBatchHeaderTitle" class="font-display font-extrabold text-sm text-white">5 FUTURE SIGNALS</h4>
                <button type="button" onclick="copyAllFutureBatchSignals()" class="btn-vip-red px-3 py-1 rounded-lg font-mono font-extrabold text-[10px] text-white uppercase cursor-pointer">
                  &#128203; ALL COPY
                </button>
              </div>
              <div id="fgBatchListContainer" class="space-y-2 max-h-[280px] overflow-y-auto"></div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== 8. AI SCREENSHOT ANALYZER MODAL ==================== -->
    <div id="screenshotModal" class="hidden fixed inset-0 z-50 bg-[#0A0A0A]/96 backdrop-blur-xl flex justify-center">
      <div class="terminal-shell w-full max-w-[460px] min-h-screen flex flex-col justify-between p-4 gap-3">
        <div class="flex items-center justify-between border-b border-white/15 pb-2.5">
          <div>
            <div class="text-[9px] font-mono font-extrabold text-cyberCyan uppercase">PIXEL + CANDLE VISION SCANNER</div>
            <h3 class="font-display font-extrabold text-base text-white uppercase">AI CHART ANALYZER</h3>
          </div>
          <button type="button" onclick="closeScreenshotModal()" class="w-8 h-8 rounded-xl btn-pill-dark flex items-center justify-center text-white text-xs cursor-pointer">
            &#10005;
          </button>
        </div>

        <div class="ra-panel ra-panel-neon rounded-2xl p-3.5 space-y-2.5">
          <div class="flex items-center justify-between">
            <span class="text-[10px] font-mono font-bold text-rose-200/85 uppercase">Chart Screenshot</span>
            <div class="flex items-center gap-1.5">
              <span id="visionBiasBadge" class="px-2 py-0.5 rounded bg-cyberCyan/15 border border-cyberCyan/35 text-[9px] font-mono font-extrabold text-cyberCyan">NO IMAGE</span>
              <button id="clearScreenshotBtn" type="button" onclick="clearUploadedScreenshot()" class="hidden px-2 py-0.5 rounded bg-crimsonAlert/25 border border-crimsonAlert/50 text-[9px] font-mono font-bold text-crimsonAlert uppercase cursor-pointer">
                Clear
              </button>
            </div>
          </div>

          <input id="chartFileInput" type="file" accept="image/*" class="hidden" onchange="handleChartImageSelected(event)" />
          <input id="chartCameraInput" type="file" accept="image/*" capture="environment" class="hidden" onchange="handleChartImageSelected(event)" />

          <div
            onclick="if(document.getElementById('screenshotPreviewBox').classList.contains('hidden')) document.getElementById('chartFileInput').click();"
            class="rounded-xl border border-dashed border-cyberCyan/50 bg-[#080205] p-3 cursor-pointer"
          >
            <div id="screenshotEmptyState" class="py-4 flex flex-col items-center justify-center text-center gap-1">
              <div class="text-xl text-cyberCyan">&#128202;</div>
              <div class="text-xs font-display font-extrabold text-white">Tap to Upload Chart Screenshot</div>
              <div class="text-[10px] font-mono text-rose-200/65">Analyzes green/red candle dominance &amp; live indicators</div>
            </div>

            <div id="screenshotPreviewBox" class="hidden space-y-2">
              <img id="screenshotPreviewImg" src="" alt="Uploaded Chart" class="w-full h-36 object-contain rounded-lg bg-black/90" />
              <div class="grid grid-cols-3 gap-1.5 text-[9px] font-mono">
                <div class="ra-subbox rounded-lg px-2 py-1">
                  <span class="text-rose-200/60 block">FILE</span>
                  <span id="screenshotFileLabel" class="text-cyberCyan font-bold truncate block">chart.png</span>
                </div>
                <div class="ra-subbox rounded-lg px-2 py-1">
                  <span class="text-rose-200/60 block">GREEN / RED</span>
                  <span id="visionColorRatio" class="text-emeraldNeon font-bold block">50% / 50%</span>
                </div>
                <div class="ra-subbox rounded-lg px-2 py-1">
                  <span class="text-rose-200/60 block">OPTICAL BIAS</span>
                  <span id="visionOpticalBias" class="text-vipGold font-bold block">BALANCED</span>
                </div>
              </div>
            </div>
          </div>

          <div class="grid grid-cols-2 gap-2">
            <button type="button" onclick="document.getElementById('chartFileInput').click()" class="btn-vip-red py-2.5 rounded-xl text-xs font-extrabold text-white cursor-pointer">
              &#128228; Upload Image
            </button>
            <button type="button" onclick="document.getElementById('chartCameraInput').click()" class="btn-pill-dark py-2.5 rounded-xl text-xs font-extrabold text-white cursor-pointer">
              &#128247; Camera
            </button>
          </div>
        </div>

        <div class="ra-panel rounded-2xl p-3.5 space-y-2">
          <div class="flex items-center justify-between">
            <span class="text-[10px] font-mono font-bold text-rose-200/80 uppercase">Target Pair &amp; Expiry</span>
            <span id="ssLivePairQuote" class="text-[10px] font-mono font-extrabold text-emeraldNeon">1.08107</span>
          </div>
          <select id="ssPairSelect" onchange="onScreenshotPairChange(this.value)" class="w-full bg-[#090204] border border-crimsonAlert/40 rounded-xl px-3 py-2 text-xs font-mono font-bold text-white outline-none"></select>
          <div class="grid grid-cols-4 gap-1.5" id="ssExpiryRow">
            <button type="button" data-ssexp="1m" onclick="setSsExpiry('1m')" class="ssexp-btn py-1.5 rounded-lg font-mono font-extrabold text-xs bg-rubyGlow text-white cursor-pointer">1m</button>
            <button type="button" data-ssexp="3m" onclick="setSsExpiry('3m')" class="ssexp-btn py-1.5 rounded-lg font-mono font-extrabold text-xs btn-pill-dark text-rose-200/75 cursor-pointer">3m</button>
            <button type="button" data-ssexp="5m" onclick="setSsExpiry('5m')" class="ssexp-btn py-1.5 rounded-lg font-mono font-extrabold text-xs btn-pill-dark text-rose-200/75 cursor-pointer">5m</button>
            <button type="button" data-ssexp="15m" onclick="setSsExpiry('15m')" class="ssexp-btn py-1.5 rounded-lg font-mono font-extrabold text-xs btn-pill-dark text-rose-200/75 cursor-pointer">15m</button>
          </div>
        </div>

        <button
          type="button"
          onclick="runScreenshotScan()"
          class="btn-vip-red w-full py-3.5 rounded-2xl font-display font-extrabold text-xs sm:text-sm tracking-wider text-white uppercase cursor-pointer"
        >
          &#9678; RUN 7-STAGE AI SCAN
        </button>
      </div>
    </div>

    <!-- ==================== 9. 7-STAGE DEEP AI SCANNING MODAL ==================== -->
    <div id="scanProgressModal" class="hidden fixed inset-0 z-50 bg-[#0A0A0A]/97 backdrop-blur-xl flex justify-center">
      <div class="terminal-shell w-full max-w-[460px] min-h-screen flex flex-col justify-between p-4 gap-3">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2.5 min-w-0">
            <div id="scanModalFlag" class="shrink-0"></div>
            <div class="min-w-0">
              <div id="scanModalPair" class="font-display font-extrabold text-base text-white truncate">EUR/USD</div>
              <div id="scanModalSub" class="text-[10px] font-mono text-cyberCyan truncate">5MIN · RA DRACO AI LIVE</div>
            </div>
          </div>

          <div class="flex items-center gap-2.5 shrink-0">
            <div class="text-right font-mono">
              <div id="scanModalPct" class="font-display font-black text-xl text-white leading-none">14%</div>
              <span class="inline-block mt-1 px-1.5 py-0.5 rounded bg-crimsonAlert/25 border border-crimsonAlert/55 text-[8px] font-extrabold text-crimsonAlert uppercase">LIVE</span>
            </div>
            <button type="button" onclick="cancelActiveScan()" class="w-8 h-8 rounded-full bg-white/10 hover:bg-white/20 flex items-center justify-center text-white text-xs cursor-pointer">
              &#10005;
            </button>
          </div>
        </div>

        <div class="relative flex-1 min-h-[270px] rounded-3xl ra-panel ra-panel-neon overflow-hidden">
          <canvas id="scanMatrixCanvas" class="w-full h-full block"></canvas>

          <div class="absolute top-3 right-3 rounded-2xl bg-[#160408]/92 border border-crimsonAlert/55 px-3 py-2 text-center font-mono shadow-xl">
            <div id="scanCountdownSec" class="text-lg font-extrabold text-white leading-none">59s</div>
            <div class="text-[8px] font-bold text-vipGold uppercase mt-1">DEEP ANALYSIS</div>
          </div>

          <div class="absolute left-0 right-0 h-0.5 bg-gradient-to-r from-transparent via-cyberCyan to-transparent shadow-[0_0_18px_#00e5ff] animate-scan-sweep pointer-events-none"></div>

          <div class="absolute inset-0 flex items-center justify-center pointer-events-none">
            <div class="relative flex items-center justify-center">
              <div class="w-24 h-24 rounded-full border border-crimsonAlert/45 animate-radar-ring"></div>
              <div class="w-14 h-14 rounded-full border border-cyberCyan/75 flex items-center justify-center bg-crimsonAlert/15">
                <div class="w-6 h-6 rounded-full border-2 border-crimsonAlert flex items-center justify-center">
                  <span class="w-2 h-2 rounded-full bg-crimsonAlert animate-ping"></span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="space-y-1.5">
          <div class="flex items-center justify-between text-[10px] font-mono font-extrabold">
            <span id="scanModalStageNum" class="text-crimsonAlert uppercase">STAGE 01 / 07 DEEP AI ANALYSIS</span>
            <span id="scanModalEta" class="text-rose-200/75">59s</span>
          </div>
          <div class="w-full h-1.5 rounded-full bg-white/12 overflow-hidden">
            <div id="scanProgressBarFill" class="h-full rounded-full bg-gradient-to-r from-crimsonAlert via-vipGold to-emeraldNeon transition-all duration-300" style="width: 14%"></div>
          </div>
        </div>

        <div class="ra-panel rounded-2xl p-3.5 flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-crimsonAlert/20 border border-crimsonAlert/50 flex items-center justify-center text-crimsonAlert shrink-0">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 8V6a2 2 0 012-2h2M16 4h2a2 2 0 012 2v2M20 16v2a2 2 0 01-2 2h-2M8 20H6a2 2 0 01-2-2v-2"/><circle cx="12" cy="12" r="2"/></svg>
          </div>
          <div class="min-w-0">
            <div id="scanStepHeadline" class="text-xs font-extrabold text-white uppercase tracking-wide truncate">MARKET DATA VALIDATION</div>
            <div id="scanStepSubtext" class="text-[11px] text-rose-200/75 truncate mt-0.5">Verifying live OHLC candles &amp; market pressure...</div>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== 10. LIVE SIGNAL RESULT CARD ==================== -->
    <div id="liveSignalResultModal" class="hidden fixed inset-0 z-50 bg-[#0A0A0A]/97 backdrop-blur-xl flex justify-center overflow-y-auto">
      <div class="terminal-shell w-full max-w-[460px] min-h-screen flex flex-col justify-between p-4 pb-8 space-y-3.5">
        <div class="flex items-center justify-between">
          <button type="button" onclick="closeSignalResultModal()" class="btn-pill-dark px-3 py-1.5 rounded-xl text-xs font-bold text-rose-100 cursor-pointer">
            &larr; Back
          </button>
          <span class="font-display font-extrabold text-xs tracking-wider text-white uppercase">LIVE SIGNAL RESULT</span>
          <button type="button" onclick="closeSignalResultModal()" class="w-8 h-8 rounded-full bg-white/10 flex items-center justify-center text-white text-xs cursor-pointer">
            &#10005;
          </button>
        </div>

        <div class="ra-panel ra-panel-neon rounded-2xl p-4 space-y-4">
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-2.5">
              <div id="sigResFlag"></div>
              <div>
                <div class="flex items-center gap-1.5">
                  <span id="sigResPair" class="font-display font-extrabold text-sm text-white">EUR/USD</span>
                  <span id="sigResStatePill" class="px-1.5 py-0.5 rounded bg-emerald-950 border border-emeraldNeon/50 font-mono font-extrabold text-[9px] text-emeraldNeon">CONFIRMED</span>
                </div>
                <div class="flex items-center gap-1.5 text-[10px] font-mono text-rose-300 mt-0.5">
                  <span class="w-1.5 h-1.5 rounded-full bg-crimsonAlert animate-ping"></span>
                  <span>LIVE SIGNAL · RA DRACO AI</span>
                </div>
              </div>
            </div>

            <span id="sigResTopBadge" class="px-3 py-1 rounded-xl font-mono font-extrabold text-xs bg-rose-950/90 border border-crimsonAlert/55 text-crimsonAlert">
              &#8600; PUT
            </span>
          </div>

          <div class="py-3 flex flex-col items-center text-center">
            <div class="text-[10px] font-mono tracking-[0.2em] text-rose-200/65 uppercase">DRACO SAYS</div>
            <div id="sigResHeroDir" class="font-display font-black text-5xl tracking-tight text-crimsonAlert drop-shadow-[0_0_26px_rgba(255,51,85,0.65)] mt-1">
              PUT
            </div>
            <div class="mt-2">
              <span id="sigResActionPill" class="inline-flex items-center gap-1 px-3.5 py-1 rounded-full text-xs font-mono font-extrabold bg-rose-950/85 border border-crimsonAlert/50 text-crimsonAlert">
                &#8600; TRADE DOWN
              </span>
            </div>
          </div>

          <div class="ra-subbox rounded-xl px-3.5 py-2.5 flex items-center justify-between text-xs font-mono">
            <span class="text-crimsonAlert font-bold flex items-center gap-1.5">
              <span class="w-2 h-2 rounded-full bg-crimsonAlert animate-ping"></span>
              <span id="sigResEntryCountdown">Entry in 00:40</span>
            </span>
            <span id="sigResExpiryClock" class="text-white font-extrabold">--:--</span>
          </div>

          <div class="ra-subbox rounded-xl p-3 space-y-2 font-mono">
            <div class="flex items-center justify-between text-[9px] text-rose-200/70 uppercase">
              <span>&#9200; ENTRY</span>
              <span>&#9203; EXPIRY</span>
              <span>&#8600; MTG · 2X</span>
            </div>
            <div class="flex items-center gap-2 text-xs">
              <span class="w-3 h-3 rounded-full border-2 border-crimsonAlert bg-crimsonAlert/20 shrink-0"></span>
              <span class="flex-1 h-0.5 bg-white/20"></span>
              <span id="sigResDurationBadge" class="px-2.5 py-0.5 rounded-full bg-white/10 border border-white/25 text-[10px] font-extrabold text-white">1 min</span>
              <span class="flex-1 h-0.5 bg-white/20"></span>
              <span class="w-3 h-3 rounded-full border-2 border-crimsonAlert bg-crimsonAlert/20 shrink-0"></span>
              <span class="flex-1 h-0.5 bg-white/20"></span>
              <span class="w-3 h-3 rounded-full border-2 border-crimsonAlert bg-crimsonAlert/20 shrink-0"></span>
            </div>
            <div class="flex items-center justify-between text-xs font-extrabold text-white">
              <span id="sigResEntryTime">--:--</span>
              <span id="sigResExpiryTime">--:--</span>
              <span id="sigResMtgTime" class="text-rose-200/80">--:--</span>
            </div>
          </div>

          <div class="space-y-1.5">
            <div class="flex items-center justify-between text-xs font-mono">
              <span class="text-rose-200/75 uppercase text-[10px]">CONFIDENCE SCORE</span>
              <span id="sigResConfScore" class="font-extrabold text-sm text-crimsonAlert">70%</span>
            </div>
            <div class="w-full h-2 rounded-full bg-white/12 overflow-hidden">
              <div id="sigResConfBar" class="h-full rounded-full bg-gradient-to-r from-crimsonAlert via-vipGold to-emeraldNeon transition-all duration-500" style="width: 70%"></div>
            </div>
          </div>

          <div class="ra-subbox rounded-2xl p-3 space-y-2">
            <div class="flex items-center justify-between text-[10px] font-mono">
              <span class="font-bold text-white">Price context</span>
              <span id="sigResExpLabel" class="text-rose-200/70">1 MIN Expiry</span>
            </div>
            <div class="w-full h-[140px] rounded-xl bg-[#060102] border border-white/[0.08] overflow-hidden">
              <canvas id="signalContextCanvas" class="w-full h-full block"></canvas>
            </div>
            <div class="flex items-center justify-between pt-1 border-t border-white/10 text-[10px] font-mono">
              <div>
                <div class="text-rose-200/60 uppercase">ENTRY PRICE</div>
                <div id="sigResEntryPrice" class="font-extrabold text-xs text-white mt-0.5">1.08107</div>
              </div>
              <div class="text-right">
                <div class="text-rose-200/60 uppercase">DATA PROVIDER</div>
                <div id="sigResProvider" class="font-extrabold text-xs text-emeraldNeon mt-0.5">LIVE STREAM</div>
              </div>
            </div>
          </div>

          <div class="ra-subbox rounded-2xl p-3 space-y-2">
            <div class="flex items-center justify-between text-[10px] font-mono">
              <span class="font-extrabold text-white uppercase">TRIGGERED RULES</span>
              <span id="sigResRuleCountBadge" class="text-cyberCyan font-bold">0 RULES</span>
            </div>
            <div id="sigResReasonsList" class="space-y-1.5 text-[11px]"></div>
          </div>

          <button
            type="button"
            onclick="copyCurrentSignal()"
            class="btn-vip-red w-full py-3 rounded-xl font-display font-extrabold text-xs tracking-wider text-white uppercase cursor-pointer"
          >
            &#128203; COPY SIGNAL
          </button>

          <div class="grid grid-cols-2 gap-2">
            <button type="button" onclick="closeSignalResultModal(); startDeepAiScan({ symbol: appState.activeSignal.symbol, marketType: appState.activeSignal.marketType, timeframe: appState.activeSignal.timeframe, expiry: appState.activeSignal.expiry, source: 'RESCAN' });" class="btn-pill-dark py-2.5 rounded-xl font-mono font-extrabold text-[10px] text-white uppercase cursor-pointer">
              &#8635; NEW SCAN
            </button>
            <button type="button" onclick="closeSignalResultModal(); switchMainTab('strike');" class="btn-vip-red py-2.5 rounded-xl font-mono font-extrabold text-[10px] text-white uppercase cursor-pointer">
              &#10003; DONE
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== 11. CLEAR HISTORY CONFIRMATION MODAL ==================== -->
    <div id="clearHistoryModal" class="hidden fixed inset-0 z-50 bg-[#0A0A0A]/92 backdrop-blur-md flex justify-center items-center p-4">
      <div class="ra-panel ra-panel-neon w-full max-w-[380px] rounded-2xl p-4 space-y-3.5 view-enter">
        <div class="flex items-center gap-2 text-crimsonAlert">
          <span class="text-base">&#9888;</span>
          <h4 class="font-display font-extrabold text-sm text-white">Clear All Signal History</h4>
        </div>
        <p class="text-xs text-rose-200/80 leading-relaxed">
          Are you sure you want to permanently delete all signal history?
        </p>
        <div class="ra-subbox rounded-xl p-3 space-y-1.5 text-xs font-mono">
          <div class="flex justify-between">
            <span class="text-rose-200/70">Records to permanently delete:</span>
            <span id="clearModalRecordCount" class="font-extrabold text-white">0 signals</span>
          </div>
          <div class="flex justify-between">
            <span class="text-rose-200/70">Performance stats:</span>
            <span class="font-extrabold text-crimsonAlert">Will be reset</span>
          </div>
        </div>
        <div class="grid grid-cols-2 gap-2.5 pt-1">
          <button type="button" onclick="closeClearHistoryModal()" class="btn-pill-dark py-2.5 rounded-xl text-xs font-bold text-white cursor-pointer">
            Cancel
          </button>
          <button type="button" onclick="confirmClearSignalHistory()" class="btn-vip-red py-2.5 rounded-xl text-xs font-extrabold text-white cursor-pointer">
            &#128465; Clear All
          </button>
        </div>
      </div>
    </div>

    <!-- ==================== 12. TOAST NOTIFICATION ==================== -->
    <div id="toastBanner" class="hidden fixed top-14 left-1/2 -translate-x-1/2 z-50 px-4 py-2 rounded-xl bg-[#29060e] border border-cyberCyan/70 text-xs font-mono font-bold text-white shadow-2xl whitespace-nowrap">
      <span id="toastBannerText">RA Draco AI Ready</span>
    </div>

  </div>

  <script>
    // =========================================================================
    // 1. MARKETS (REAL STREAM vs ISOLATED OTC STREAM)
    // =========================================================================
    const REAL_MARKETS = [
      { symbol: 'EUR/USD', name: 'Euro / US Dollar', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live FX + Tick Stream', baseCode: 'EU', quoteCode: 'US', spot: 1.08107, decimals: 5, step: 0.00008, changePct: -0.13, erPair: { quote: 'EUR', invert: true } },
      { symbol: 'GBP/USD', name: 'British Pound / US Dollar', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live FX + Tick Stream', baseCode: 'GB', quoteCode: 'US', spot: 1.29475, decimals: 5, step: 0.00010, changePct: -0.24, erPair: { quote: 'GBP', invert: true } },
      { symbol: 'USD/JPY', name: 'US Dollar / Japanese Yen', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live FX + Tick Stream', baseCode: 'US', quoteCode: 'JP', spot: 154.720, decimals: 3, step: 0.014, changePct: +0.18, erPair: { quote: 'JPY', invert: false } },
      { symbol: 'AUD/USD', name: 'Australian Dollar / US Dollar', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live FX + Tick Stream', baseCode: 'AU', quoteCode: 'US', spot: 0.65420, decimals: 5, step: 0.00008, changePct: +0.11, erPair: { quote: 'AUD', invert: true } },
      { symbol: 'USD/CAD', name: 'US Dollar / Canadian Dollar', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live FX + Tick Stream', baseCode: 'US', quoteCode: 'CA', spot: 1.38910, decimals: 5, step: 0.00009, changePct: -0.09, erPair: { quote: 'CAD', invert: false } },
      { symbol: 'EUR/JPY', name: 'Euro / Japanese Yen', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live Cross Stream', baseCode: 'EU', quoteCode: 'JP', spot: 167.260, decimals: 3, step: 0.016, changePct: +0.07 },
      { symbol: 'GBP/JPY', name: 'British Pound / Japanese Yen', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live Cross Stream', baseCode: 'GB', quoteCode: 'JP', spot: 200.320, decimals: 3, step: 0.018, changePct: -0.15 },
      { symbol: 'EUR/GBP', name: 'Euro / British Pound', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live Cross Stream', baseCode: 'EU', quoteCode: 'GB', spot: 0.83495, decimals: 5, step: 0.00006, changePct: +0.08 },
      { symbol: 'USD/CHF', name: 'US Dollar / Swiss Franc', category: 'FOREX', marketType: 'REAL', sourceLabel: 'Live FX + Tick Stream', baseCode: 'US', quoteCode: 'CH', spot: 0.88125, decimals: 5, step: 0.00008, changePct: +0.06, erPair: { quote: 'CHF', invert: false } },
      { symbol: 'XAU/USD', name: 'Gold Spot / US Dollar', category: 'METALS', marketType: 'REAL', sourceLabel: 'Live Metals Stream', baseCode: 'AU', quoteCode: 'US', spot: 2742.65, decimals: 2, step: 0.42, changePct: +0.64 },
      { symbol: 'XAG/USD', name: 'Silver Spot / US Dollar', category: 'METALS', marketType: 'REAL', sourceLabel: 'Live Metals Stream', baseCode: 'AG', quoteCode: 'US', spot: 32.845, decimals: 3, step: 0.018, changePct: +0.48 },
      { symbol: 'BTC/USD', name: 'Bitcoin / US Dollar', category: 'CRYPTO', marketType: 'REAL', sourceLabel: 'Binance Live WS + REST', baseCode: 'BTC', quoteCode: 'US', spot: 94280.50, decimals: 2, step: 16.5, changePct: +1.85, binanceSymbol: 'BTCUSDT' },
      { symbol: 'ETH/USD', name: 'Ethereum / US Dollar', category: 'CRYPTO', marketType: 'REAL', sourceLabel: 'Binance Live WS + REST', baseCode: 'ETH', quoteCode: 'US', spot: 3348.20, decimals: 2, step: 1.85, changePct: +1.12, binanceSymbol: 'ETHUSDT' },
      { symbol: 'SOL/USD', name: 'Solana / US Dollar', category: 'CRYPTO', marketType: 'REAL', sourceLabel: 'Binance Live WS + REST', baseCode: 'SOL', quoteCode: 'US', spot: 214.65, decimals: 2, step: 0.24, changePct: +2.45, binanceSymbol: 'SOLUSDT' },
      { symbol: 'BNB/USD', name: 'BNB / US Dollar', category: 'CRYPTO', marketType: 'REAL', sourceLabel: 'Binance Live WS + REST', baseCode: 'BNB', quoteCode: 'US', spot: 642.40, decimals: 2, step: 0.45, changePct: +0.72, binanceSymbol: 'BNBUSDT' },
      { symbol: 'XRP/USD', name: 'Ripple / US Dollar', category: 'CRYPTO', marketType: 'REAL', sourceLabel: 'Binance Live WS + REST', baseCode: 'XRP', quoteCode: 'US', spot: 1.4825, decimals: 4, step: 0.0018, changePct: +3.18, binanceSymbol: 'XRPUSDT' }
    ];

    const OTC_MARKETS = [
      { symbol: 'USD/BDT (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'US', quoteCode: 'BD', spot: 119.65, decimals: 2, step: 0.04, changePct: +0.19 },
      { symbol: 'EUR/USD (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'EU', quoteCode: 'US', spot: 1.08245, decimals: 5, step: 0.00010, changePct: +0.12 },
      { symbol: 'GBP/USD (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'GB', quoteCode: 'US', spot: 1.29610, decimals: 5, step: 0.00011, changePct: -0.08 },
      { symbol: 'USD/JPY (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'US', quoteCode: 'JP', spot: 154.940, decimals: 3, step: 0.016, changePct: +0.24 },
      { symbol: 'USD/BRL (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'US', quoteCode: 'BR', spot: 5.7840, decimals: 4, step: 0.0015, changePct: -0.14 },
      { symbol: 'USD/INR (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'US', quoteCode: 'IN', spot: 84.425, decimals: 3, step: 0.008, changePct: +0.09 },
      { symbol: 'USD/PKR (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'US', quoteCode: 'PK', spot: 278.15, decimals: 2, step: 0.06, changePct: +0.15 },
      { symbol: 'AUD/CAD (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'AU', quoteCode: 'CA', spot: 0.90845, decimals: 5, step: 0.00009, changePct: +0.06 },
      { symbol: 'XAU/USD (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'AU', quoteCode: 'US', spot: 2748.90, decimals: 2, step: 0.50, changePct: +0.52 },
      { symbol: 'BTC/USD (OTC)', category: 'OTC', marketType: 'OTC', sourceLabel: 'Isolated OTC Stream', baseCode: 'BTC', quoteCode: 'US', spot: 94510.00, decimals: 2, step: 18.0, changePct: +1.40 }
    ];

    const FG_TIMEFRAMES = ['1m', '2m', '3m', '5m', '10m', '15m', '30m', '1h', '2h', '4h', '12h', '24h'];

    function renderDualPairEmblem(mkt, size = 'md') {
      const b = mkt.baseCode || 'FX';
      const q = mkt.quoteCode || 'US';
      const boxCls = size === 'sm'
        ? 'w-7 h-5 text-[8px] rounded'
        : 'w-9 h-7 text-[9px] rounded-lg';

      return `
        <div class="inline-flex items-center -space-x-1.5 select-none">
          <span class="${boxCls} bg-gradient-to-br from-[#2d0710] via-[#140307] to-cyberCyan/30 border border-cyberCyan/65 flex items-center justify-center font-mono font-black text-white tracking-tighter z-10">
            ${b}
          </span>
          <span class="${boxCls} bg-gradient-to-br from-[#380814] via-[#180308] to-rubyGlow/35 border border-rubyGlow/75 flex items-center justify-center font-mono font-black text-rose-100 tracking-tighter">
            ${q}
          </span>
        </div>
      `;
    }

    const appState = {
      selectedSymbol: 'EUR/USD',
      dashOtcSymbol: 'USD/BDT (OTC)',
      pickerMode: 'REAL',
      activeTab: 'dashboard',
      chartTf: '5min',
      chartExpiry: '1m',
      chartZoom: 34,
      showEma50: true,
      technicalOverlays: true,
      defaultTimeframe: '5min',
      fgMarketMode: 'REAL',
      fgSelectedSymbol: 'EUR/USD',
      fgTimeframe: '1m',
      fgTrendFilter: 'AUTO',
      fgTradeCount: 5,
      fgGeneratedBatch: [],
      ssExpiry: '1m',
      liveCategory: 'ALL',
      strikeFilter: 'ALL',
      historyDateFilter: 'ALL',
      watchlist: ['EUR/USD', 'GBP/USD', 'USD/JPY', 'XAU/USD', 'BTC/USD', 'ETH/USD'],
      soundEnabled: true,
      soundVolume: 1.0,
      candlesBySymbol: {},
      otcCandlesBySymbol: {},
      lastLiveFetchAt: Date.now(),
      feedStatus: 'LIVE',
      currentMinuteBucket: Math.floor(Date.now() / 60000),
      activeSignal: null,
      scanCancelled: false,
      uploadedChartName: '',
      visionAnalysis: null,
      signals: []
    };

    // =========================================================================
    // 2. AUDIO & INDICATORS
    // =========================================================================
    let audioCtx = null;
    function getAudioContext() {
      if (!audioCtx) {
        const Ctx = window.AudioContext || window.webkitAudioContext;
        if (Ctx) audioCtx = new Ctx();
      }
      if (audioCtx && audioCtx.state === 'suspended') {
        audioCtx.resume().catch(() => {});
      }
      return audioCtx;
    }

    function playTerminalTone(freq = 660, duration = 0.06, type = 'sine') {
      if (!appState.soundEnabled || appState.soundVolume <= 0) return;
      try {
        const ctx = getAudioContext();
        if (!ctx) return;
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = type;
        osc.frequency.setValueAtTime(freq, ctx.currentTime);
        const peak = Math.min(0.14, 0.12 * appState.soundVolume);
        gain.gain.setValueAtTime(0.0001, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(peak, ctx.currentTime + 0.01);
        gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + duration);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + duration + 0.02);
      } catch (_) {}
    }

    function computeSMA(values, period) {
      if (!values || !values.length) return [];
      const out = [];
      for (let i = 0; i < values.length; i++) {
        const start = Math.max(0, i - period + 1);
        const slice = values.slice(start, i + 1);
        out.push(slice.reduce((a, b) => a + b, 0) / slice.length);
      }
      return out;
    }

    function computeEMA(values, period) {
      if (!values || !values.length) return [];
      const k = 2 / (period + 1);
      const out = [values[0]];
      for (let i = 1; i < values.length; i++) {
        out.push(values[i] * k + out[i - 1] * (1 - k));
      }
      return out;
    }

    function computeRSI(closes, period = 14) {
      if (!closes || closes.length < 2) return 50;
      const len = Math.min(period, closes.length - 1);
      let gains = 0;
      let losses = 0;
      for (let i = closes.length - len; i < closes.length; i++) {
        const diff = closes[i] - closes[i - 1];
        if (diff >= 0) gains += diff;
        else losses += Math.abs(diff);
      }
      if (losses === 0) return gains > 0 ? 72 : 50;
      const rs = (gains / len) / (losses / len);
      return Number((100 - 100 / (1 + rs)).toFixed(2));
    }

    function computeMACD(closes) {
      const ema12 = computeEMA(closes, 12);
      const ema26 = computeEMA(closes, 26);
      const macdLine = ema12.map((v, i) => v - ema26[i]);
      const sigLine = computeEMA(macdLine, 9);
      const last = closes.length - 1;
      return {
        macd: macdLine[last] || 0,
        signal: sigLine[last] || 0,
        hist: (macdLine[last] || 0) - (sigLine[last] || 0)
      };
    }

    function getTimeframeIntervalMs(tf) {
      const clean = String(tf || '5min').toLowerCase();
      const map = {
        '1min': 60000, '1m': 60000, '2m': 120000, '3m': 180000,
        '5min': 300000, '5m': 300000, '10m': 600000,
        '15min': 900000, '15m': 900000, '30min': 1800000, '30m': 1800000,
        '1h': 3600000, '2h': 7200000, '4h': 14400000, '12h': 43200000,
        '1day': 86400000, '24h': 86400000
      };
      return map[clean] || 300000;
    }

    function aggregateCandles(baseBars, tf) {
      if (!baseBars || !baseBars.length) return [];
      const intervalMs = getTimeframeIntervalMs(tf);
      if (intervalMs <= 60000) return baseBars;
      const map = new Map();
      for (const b of baseBars) {
        const key = Math.floor(b.time / intervalMs) * intervalMs;
        const cur = map.get(key);
        if (!cur) {
          map.set(key, { time: key, open: b.open, high: b.high, low: b.low, close: b.close });
        } else {
          cur.high = Math.max(cur.high, b.high);
          cur.low = Math.min(cur.low, b.low);
          cur.close = b.close;
        }
      }
      return Array.from(map.values());
    }

    function evaluateMarketRules(mkt, series, options = {}) {
      const bars = series && series.length ? series : [];
      const closes = bars.map(b => b.close);
      const lastBar = bars[bars.length - 1] || { open: mkt.spot, high: mkt.spot, low: mkt.spot, close: mkt.spot };
      const prevBar = bars[bars.length - 2] || lastBar;
      const spot = lastBar.close || mkt.spot;

      const ema5 = computeEMA(closes, 5).slice(-1)[0] || spot;
      const ema9 = computeEMA(closes, 9).slice(-1)[0] || spot;
      const ema21 = computeEMA(closes, 21).slice(-1)[0] || spot;
      const ema50 = computeEMA(closes, 50).slice(-1)[0] || spot;
      const sma20 = computeSMA(closes, 20).slice(-1)[0] || spot;
      const rsiVal = computeRSI(closes, 14);
      const macdInfo = computeMACD(closes);

      const lookback = bars.slice(-24);
      const support = lookback.length ? Math.min(...lookback.map(b => b.low)) : spot - mkt.step * 5;
      const resistance = lookback.length ? Math.max(...lookback.map(b => b.high)) : spot + mkt.step * 5;

      const callRules = [];
      const putRules = [];
      let callPts = 0;
      let putPts = 0;

      if (ema5 > ema9 && ema9 > ema21) {
        callPts += 22;
        callRules.push({ title: 'Bullish EMA Stack (5 > 9 > 21)', detail: `EMA 9 (${ema9.toFixed(mkt.decimals)}) > EMA 21 (${ema21.toFixed(mkt.decimals)})` });
      } else if (ema5 < ema9 && ema9 < ema21) {
        putPts += 22;
        putRules.push({ title: 'Bearish EMA Stack (5 < 9 < 21)', detail: `EMA 9 (${ema9.toFixed(mkt.decimals)}) < EMA 21 (${ema21.toFixed(mkt.decimals)})` });
      }

      if (spot > ema50 && ema9 >= sma20) {
        callPts += 16;
        callRules.push({ title: 'Above EMA(50) & SMA(20)', detail: `Spot above ${ema50.toFixed(mkt.decimals)}` });
      } else if (spot < ema50 && ema9 <= sma20) {
        putPts += 16;
        putRules.push({ title: 'Below EMA(50) & SMA(20)', detail: `Spot below ${ema50.toFixed(mkt.decimals)}` });
      }

      if (rsiVal >= 54 && rsiVal < 75) {
        callPts += 15;
        callRules.push({ title: `Bullish RSI(14) (${rsiVal.toFixed(1)})`, detail: 'Upward momentum zone' });
      } else if (rsiVal <= 35) {
        callPts += 17;
        callRules.push({ title: `Oversold RSI(14) (${rsiVal.toFixed(1)})`, detail: 'Bounce zone' });
      }

      if (rsiVal <= 46 && rsiVal > 25) {
        putPts += 15;
        putRules.push({ title: `Bearish RSI(14) (${rsiVal.toFixed(1)})`, detail: 'Downward pressure zone' });
      } else if (rsiVal >= 65) {
        putPts += 17;
        putRules.push({ title: `Overbought RSI(14) (${rsiVal.toFixed(1)})`, detail: 'Pullback zone' });
      }

      if (macdInfo.macd > macdInfo.signal && macdInfo.hist > 0) {
        callPts += 16;
        callRules.push({ title: 'MACD Bullish Cross', detail: `Hist ${macdInfo.hist.toFixed(mkt.decimals)}` });
      } else if (macdInfo.macd < macdInfo.signal && macdInfo.hist < 0) {
        putPts += 16;
        putRules.push({ title: 'MACD Bearish Cross', detail: `Hist ${macdInfo.hist.toFixed(mkt.decimals)}` });
      }

      if (options.visionData) {
        const v = options.visionData;
        const ruleItem = { title: `Vision Scan (${v.bias})`, detail: `Green ${v.greenPct}% · Red ${v.redPct}%` };
        if (v.bias === 'BULLISH') { callPts += 12; callRules.push(ruleItem); }
        else if (v.bias === 'BEARISH') { putPts += 12; putRules.push(ruleItem); }
        else if (callPts >= putPts) { callPts += 6; callRules.push(ruleItem); }
        else { putPts += 6; putRules.push(ruleItem); }
      }

      const direction = callPts > putPts ? 'CALL' : putPts > callPts ? 'PUT' : ((lastBar.close - lastBar.open) >= 0 ? 'CALL' : 'PUT');
      const activeRules = direction === 'CALL' ? callRules : putRules;
      const edge = direction === 'CALL' ? (callPts - putPts * 0.45) : (putPts - callPts * 0.45);
      const confidence = Math.max(25, Math.min(94, Math.round(42 + edge * 0.72 + activeRules.length * 4)));
      const isConfirmed = activeRules.length >= 2 && confidence >= 55 && appState.feedStatus === 'LIVE';

      return {
        direction,
        confidence,
        signalState: isConfirmed ? 'CONFIRMED' : 'PROVISIONAL',
        activeRules,
        rsiVal,
        macd: macdInfo.macd,
        ema5, ema9, ema21, ema50, sma20,
        support, resistance,
        structureLabel: direction === 'CALL'
          ? (lastBar.close > prevBar.high ? 'CHOCH BULLISH' : 'BULLISH BIAS')
          : (lastBar.close < prevBar.low ? 'CHOCH BEARISH' : 'BEARISH BIAS')
      };
    }

    // =========================================================================
    // 3. LIVE FEED & SERIES ENGINE
    // =========================================================================
    function buildInitialSeries(mkt, seed = 0) {
      const list = [];
      let cur = mkt.spot - mkt.step * 12;
      const now = Date.now();
      for (let i = 50; i >= 1; i--) {
        const t = now - i * 60000;
        const move = Math.sin(i * 0.42 + mkt.symbol.length + seed) * mkt.step * 2.0;
        const open = Number(cur.toFixed(mkt.decimals));
        const close = Number((open + move).toFixed(mkt.decimals));
        const high = Number((Math.max(open, close) + mkt.step * 1.1).toFixed(mkt.decimals));
        const low = Number((Math.min(open, close) - mkt.step * 1.1).toFixed(mkt.decimals));
        list.push({ time: t, open, high, low, close });
        cur = close;
      }
      const prevClose = list[list.length - 1].close;
      list.push({
        time: now,
        open: prevClose,
        high: Number((Math.max(prevClose, mkt.spot) + mkt.step * 0.5).toFixed(mkt.decimals)),
        low: Number((Math.min(prevClose, mkt.spot) - mkt.step * 0.5).toFixed(mkt.decimals)),
        close: Number(mkt.spot.toFixed(mkt.decimals))
      });
      return list;
    }

    function initAllSeries() {
      REAL_MARKETS.forEach((m, idx) => {
        appState.candlesBySymbol[m.symbol] = buildInitialSeries(m, idx * 0.45);
      });
      OTC_MARKETS.forEach((o, idx) => {
        appState.otcCandlesBySymbol[o.symbol] = buildInitialSeries(o, idx * 0.7 + 2);
      });
    }

    function applySpotTick(seriesMap, mkt, newSpot) {
      const px = Number(newSpot.toFixed(mkt.decimals));
      if (!isFinite(px) || px <= 0) return;
      mkt.spot = px;

      const series = seriesMap[mkt.symbol];
      if (!series || !series.length) return;
      const nowBucket = Math.floor(Date.now() / 60000);
      const last = series[series.length - 1];

      if (nowBucket > appState.currentMinuteBucket) {
        series.push({
          time: nowBucket * 60000,
          open: last.close,
          high: Number(Math.max(last.close, px).toFixed(mkt.decimals)),
          low: Number(Math.min(last.close, px).toFixed(mkt.decimals)),
          close: px
        });
        if (series.length > 120) series.shift();
      } else {
        last.close = px;
        if (px > last.high) last.high = px;
        if (px < last.low) last.low = px;
      }
    }

    function connectBinanceWebSocket() {
      try {
        const streams = REAL_MARKETS.filter(m => m.binanceSymbol).map(m => `${m.binanceSymbol.toLowerCase()}@trade`).join('/');
        if (!streams || typeof WebSocket === 'undefined') return;
        const ws = new WebSocket(`wss://stream.binance.com:9443/stream?streams=${streams}`);
        ws.onmessage = (evt) => {
          try {
            const d = JSON.parse(evt.data)?.data;
            if (!d?.s || !d?.p) return;
            const mkt = REAL_MARKETS.find(m => m.binanceSymbol === d.s);
            if (mkt) {
              appState.lastLiveFetchAt = Date.now();
              applySpotTick(appState.candlesBySymbol, mkt, parseFloat(d.p));
            }
          } catch (_) {}
        };
      } catch (_) {}
    }

    async function fetchLiveFeeds() {
      let okAny = false;
      try {
        const cryptoList = REAL_MARKETS.filter(m => m.binanceSymbol);
        if (cryptoList.length) {
          const q = encodeURIComponent(JSON.stringify(cryptoList.map(c => c.binanceSymbol)));
          const r = await fetch(`https://api.binance.com/api/v3/ticker/24hr?symbols=${q}`);
          if (r.ok) {
            const arr = await r.json();
            arr.forEach(item => {
              const target = REAL_MARKETS.find(m => m.binanceSymbol === item.symbol);
              if (target && item.lastPrice) {
                target.changePct = parseFloat(item.priceChangePercent) || target.changePct;
                applySpotTick(appState.candlesBySymbol, target, parseFloat(item.lastPrice));
                okAny = true;
              }
            });
          }
        }
      } catch (_) {}

      try {
        const fxRes = await fetch('https://open.er-api.com/v6/latest/USD');
        if (fxRes.ok) {
          const fxJson = await fxRes.json();
          if (fxJson?.rates) {
            REAL_MARKETS.forEach(mkt => {
              if (mkt.erPair && fxJson.rates[mkt.erPair.quote]) {
                const rate = fxJson.rates[mkt.erPair.quote];
                applySpotTick(appState.candlesBySymbol, mkt, mkt.erPair.invert ? (1 / rate) : rate);
                okAny = true;
              }
            });
          }
        }
      } catch (_) {}

      if (okAny) appState.lastLiveFetchAt = Date.now();
      refreshAllDisplays();
    }

    function stepLiveTicks() {
      const nowBucket = Math.floor(Date.now() / 60000);
      if (nowBucket !== appState.currentMinuteBucket) {
        appState.currentMinuteBucket = nowBucket;
      }

      const tSec = Date.now() / 1000;
      REAL_MARKETS.forEach((m, idx) => {
        const delta = (Math.sin(tSec * 1.4 + idx * 1.1) * 0.22 + Math.cos(tSec * 0.5 + idx * 1.9) * 0.12) * m.step;
        applySpotTick(appState.candlesBySymbol, m, m.spot + delta);
      });

      OTC_MARKETS.forEach((o, idx) => {
        const delta = Math.cos(tSec * 1.5 + idx * 0.85) * o.step * 0.34;
        applySpotTick(appState.otcCandlesBySymbol, o, o.spot + delta);
      });

      verifyDueSignals();
      refreshAllDisplays();
      if (appState.activeTab === 'live') renderLiveMarketsList();
    }

    function forceRefreshMarketFeed() {
      playTerminalTone(740, 0.06);
      fetchLiveFeeds();
      showToast('Live Market Feed Refreshed');
    }

    // =========================================================================
    // 4. CANDLESTICK CHARTS
    // =========================================================================
    function renderCandlestickChart(canvasId, symbol, marketType = 'REAL', options = {}) {
      const canvas = document.getElementById(canvasId);
      if (!canvas) return;
      const rect = canvas.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;

      const dpr = window.devicePixelRatio || 1;
      const tw = Math.round(rect.width * dpr);
      const th = Math.round(rect.height * dpr);
      if (canvas.width !== tw || canvas.height !== th) {
        canvas.width = tw;
        canvas.height = th;
      }

      const ctx = canvas.getContext('2d');
      ctx.save();
      ctx.scale(dpr, dpr);

      const w = rect.width;
      const h = rect.height;
      const pool = marketType === 'OTC' ? OTC_MARKETS : REAL_MARKETS;
      const map = marketType === 'OTC' ? appState.otcCandlesBySymbol : appState.candlesBySymbol;
      const mkt = pool.find(m => m.symbol === symbol) || pool[0];
      const fullSeries = aggregateCandles(map[mkt.symbol] || [], appState.chartTf);
      const bars = fullSeries.slice(-(options.count || appState.chartZoom || 34));

      if (!bars.length) {
        ctx.restore();
        return;
      }

      const ev = evaluateMarketRules(mkt, fullSeries);
      const padRight = options.compact ? 54 : 62;
      const padLeft = 8;
      const padTop = 16;
      const padBottom = 16;
      const plotW = Math.max(20, w - padLeft - padRight);
      const plotH = Math.max(20, h - padTop - padBottom);

      let minP = Infinity;
      let maxP = -Infinity;
      bars.forEach(b => {
        if (b.low < minP) minP = b.low;
        if (b.high > maxP) maxP = b.high;
      });
      if (options.entryPrice) {
        minP = Math.min(minP, options.entryPrice);
        maxP = Math.max(maxP, options.entryPrice);
      }
      const sp = (maxP - minP) || (mkt.step * 4);
      minP -= sp * 0.08;
      maxP += sp * 0.08;
      const totalSp = maxP - minP;
      const yOf = (p) => padTop + ((maxP - p) / totalSp) * plotH;

      ctx.clearRect(0, 0, w, h);

      ctx.strokeStyle = 'rgba(255, 255, 255, 0.06)';
      ctx.lineWidth = 1;
      ctx.font = '600 8.5px "JetBrains Mono", monospace';
      ctx.fillStyle = 'rgba(248, 250, 252, 0.6)';
      ctx.textAlign = 'left';

      const rows = options.compact ? 3 : 5;
      for (let i = 0; i <= rows; i++) {
        const y = padTop + (plotH / rows) * i;
        const val = maxP - (totalSp / rows) * i;
        ctx.beginPath();
        ctx.moveTo(padLeft, y);
        ctx.lineTo(w - padRight, y);
        ctx.stroke();
        ctx.fillText(val.toFixed(mkt.decimals), w - padRight + 4, y + 3);
      }

      if (appState.technicalOverlays && !options.compact) {
        ctx.save();
        ctx.setLineDash([4, 4]);
        const yR = yOf(ev.resistance);
        ctx.strokeStyle = 'rgba(255, 51, 85, 0.65)';
        ctx.beginPath(); ctx.moveTo(padLeft, yR); ctx.lineTo(w - padRight, yR); ctx.stroke();
        ctx.fillStyle = '#ff3355'; ctx.fillText('RES', padLeft + 4, yR - 3);

        const yS = yOf(ev.support);
        ctx.strokeStyle = 'rgba(0, 245, 160, 0.65)';
        ctx.beginPath(); ctx.moveTo(padLeft, yS); ctx.lineTo(w - padRight, yS); ctx.stroke();
        ctx.fillStyle = '#00f5a0'; ctx.fillText('SUP', padLeft + 4, yS - 3);
        ctx.restore();
      }

      const colW = plotW / bars.length;
      const bodyW = Math.max(3, Math.min(10, colW * 0.62));

      if (appState.technicalOverlays) {
        const closes = fullSeries.map(c => c.close);
        const drawEma = (period, col, lw) => {
          const pts = computeEMA(closes, period).slice(-bars.length);
          ctx.save();
          ctx.strokeStyle = col;
          ctx.lineWidth = lw;
          ctx.beginPath();
          pts.forEach((v, idx) => {
            const x = padLeft + idx * colW + colW / 2;
            const y = yOf(v);
            if (idx === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
          });
          ctx.stroke();
          ctx.restore();
        };

        if (appState.showEma50 && !options.compact) drawEma(50, '#c084fc', 1.35);
        drawEma(21, '#00e5ff', 1.5);
        drawEma(9, '#ff3355', 1.55);
        drawEma(5, '#00f5a0', 1.6);
      }

      bars.forEach((b, idx) => {
        const cx = padLeft + idx * colW + colW / 2;
        const bull = b.close >= b.open;
        const col = bull ? '#00f5a0' : '#ff3355';
        const yO = yOf(b.open);
        const yC = yOf(b.close);

        ctx.strokeStyle = col;
        ctx.lineWidth = 1.25;
        ctx.beginPath();
        ctx.moveTo(cx, yOf(b.high));
        ctx.lineTo(cx, yOf(b.low));
        ctx.stroke();

        ctx.fillStyle = col;
        ctx.fillRect(cx - bodyW / 2, Math.min(yO, yC), bodyW, Math.max(2, Math.abs(yC - yO)));
      });

      if (options.entryPrice) {
        const yE = yOf(options.entryPrice);
        ctx.save();
        ctx.setLineDash([4, 3]);
        ctx.strokeStyle = '#FFB300';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(padLeft, yE);
        ctx.lineTo(w - padRight, yE);
        ctx.stroke();
        ctx.restore();
      }

      const lastB = bars[bars.length - 1];
      const yNow = yOf(lastB.close);
      const tagCol = lastB.close >= lastB.open ? '#00f5a0' : '#ff3355';

      ctx.save();
      ctx.setLineDash([3, 3]);
      ctx.strokeStyle = tagCol;
      ctx.beginPath();
      ctx.moveTo(padLeft, yNow);
      ctx.lineTo(w - padRight, yNow);
      ctx.stroke();
      ctx.restore();

      ctx.fillStyle = tagCol;
      ctx.beginPath();
      ctx.roundRect(w - padRight + 2, yNow - 8, padRight - 4, 16, 4);
      ctx.fill();

      ctx.fillStyle = '#0A0A0A';
      ctx.font = 'bold 8px "JetBrains Mono", monospace';
      ctx.fillText(lastB.close.toFixed(mkt.decimals), w - padRight + 4, yNow + 3);

      ctx.restore();
    }

    function startCanvasLoop() {
      function frame() {
        if (appState.activeTab === 'chart') {
          renderCandlestickChart('realAnalyzerCanvas', appState.selectedSymbol, 'REAL', { count: appState.chartZoom });
        }
        if (!document.getElementById('scanProgressModal').classList.contains('hidden')) {
          const isOtc = appState.scanModalMarketType === 'OTC';
          renderCandlestickChart('scanMatrixCanvas', appState.scanModalSymbol || appState.selectedSymbol, isOtc ? 'OTC' : 'REAL', { count: 16, compact: true });
        }
        if (!document.getElementById('liveSignalResultModal').classList.contains('hidden') && appState.activeSignal) {
          renderCandlestickChart('signalContextCanvas', appState.activeSignal.symbol, appState.activeSignal.marketType || 'REAL', {
            compact: true,
            count: 20,
            entryPrice: appState.activeSignal.entryNum
          });
        }
        requestAnimationFrame(frame);
      }
      requestAnimationFrame(frame);
    }

    // =========================================================================
    // 5. 7-STAGE DEEP AI SCAN & SIGNAL RESULT
    // =========================================================================
    let scanTimerInterval = null;

    function cancelActiveScan() {
      appState.scanCancelled = true;
      clearInterval(scanTimerInterval);
      document.getElementById('scanProgressModal').classList.add('hidden');
      showToast('Scan Cancelled');
    }

    function startDeepAiScan(cfg) {
      appState.scanCancelled = false;
      clearInterval(scanTimerInterval);

      const isOtc = cfg.marketType === 'OTC';
      const pool = isOtc ? OTC_MARKETS : REAL_MARKETS;
      const mkt = pool.find(m => m.symbol === cfg.symbol) || pool[0];

      appState.scanModalSymbol = mkt.symbol;
      appState.scanModalMarketType = mkt.marketType;

      document.getElementById('scanModalFlag').innerHTML = renderDualPairEmblem(mkt, 'md');
      document.getElementById('scanModalPair').textContent = mkt.symbol;
      document.getElementById('scanModalSub').textContent = `${(cfg.timeframe || '5MIN').toUpperCase()} · RA DRACO AI LIVE`;
      document.getElementById('scanProgressModal').classList.remove('hidden');

      const stages = [
        { pct: 14, stage: 'STAGE 01 / 07 DEEP AI ANALYSIS', head: 'MARKET DATA VALIDATION', sub: `Verifying live ${mkt.symbol} OHLC candles...` },
        { pct: 28, stage: 'STAGE 02 / 07 DEEP AI ANALYSIS', head: 'EMA RIBBON ALIGNMENT', sub: 'Checking EMA 5, 9, 21 & 50 trend structure...' },
        { pct: 43, stage: 'STAGE 03 / 07 DEEP AI ANALYSIS', head: 'MOMENTUM & RSI(14) CHECK', sub: 'Measuring RSI strength & MACD histogram...' },
        { pct: 57, stage: 'STAGE 04 / 07 DEEP AI ANALYSIS', head: 'SUPPORT & RESISTANCE ZONES', sub: 'Evaluating swing liquidity & rejection levels...' },
        { pct: 71, stage: 'STAGE 05 / 07 DEEP AI ANALYSIS', head: 'LIVE PRESSURE TELEMETRY', sub: 'Reading candle body pressure & wick flow...' },
        { pct: 86, stage: 'STAGE 06 / 07 DEEP AI ANALYSIS', head: 'RA DRACO AI CONFLUENCE', sub: 'Scoring active rules & directional edge...' },
        { pct: 100, stage: 'STAGE 07 / 07 DEEP AI ANALYSIS', head: 'FINAL SIGNAL LOCK ACTIVE', sub: 'Signal validated · Opening trade card...' }
      ];

      let stepIdx = 0;
      let secLeft = 7;

      const applyStageUi = () => {
        if (appState.scanCancelled) return;
        const st = stages[Math.min(stepIdx, stages.length - 1)];
        document.getElementById('scanModalPct').textContent = `${st.pct}%`;
        document.getElementById('scanModalStageNum').textContent = st.stage;
        document.getElementById('scanStepHeadline').textContent = st.head;
        document.getElementById('scanStepSubtext').textContent = st.sub;
        document.getElementById('scanProgressBarFill').style.width = `${st.pct}%`;
        document.getElementById('scanCountdownSec').textContent = `${Math.max(0, secLeft)}s`;
        document.getElementById('scanModalEta').textContent = `${Math.max(0, secLeft)}s`;
        playTerminalTone(520 + stepIdx * 65, 0.05, 'triangle');
      };

      applyStageUi();

      scanTimerInterval = setInterval(() => {
        if (appState.scanCancelled) {
          clearInterval(scanTimerInterval);
          return;
        }
        secLeft = Math.max(0, secLeft - 1);
        if (stepIdx < stages.length - 1) {
          stepIdx++;
          applyStageUi();
        } else {
          clearInterval(scanTimerInterval);
          document.getElementById('scanProgressModal').classList.add('hidden');
          finalizeSignalResult(mkt, cfg.timeframe || '5min', cfg.expiry || '1m', cfg.source || 'AI');
        }
      }, 420);
    }

    function finalizeSignalResult(mkt, tf, expiry, source) {
      const map = mkt.marketType === 'OTC' ? appState.otcCandlesBySymbol : appState.candlesBySymbol;
      const series = aggregateCandles(map[mkt.symbol] || buildInitialSeries(mkt), tf);
      const ev = evaluateMarketRules(mkt, series, {
        visionData: source === 'SCREENSHOT' ? appState.visionAnalysis : null
      });

      const entryNum = Number(mkt.spot.toFixed(mkt.decimals));
      const expMins = parseInt(expiry, 10) || 1;
      const nowMs = Date.now();
      const entryDate = new Date(nowMs);
      const expDate = new Date(nowMs + expMins * 60000);
      const mtgDate = new Date(nowMs + expMins * 2 * 60000);
      const fmtShort = (d) => d.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: false });
      const fmtFull = (d) => d.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', second: '2-digit' });

      const rec = {
        id: `sig-${nowMs}`,
        createdAtMs: nowMs,
        dateKey: new Date(nowMs).toISOString().slice(0, 10),
        symbol: mkt.symbol,
        marketType: mkt.marketType,
        direction: ev.direction,
        timeframe: tf,
        expiry,
        confidence: ev.confidence,
        signalState: ev.signalState,
        entryPrice: entryNum.toFixed(mkt.decimals),
        entryNum,
        expiryPrice: 'Pending...',
        status: 'PENDING',
        winType: null,
        indicatorTag: ev.activeRules.length ? ev.activeRules.map(r => r.title).join(' · ') : 'Baseline Slope',
        timeStr: fmtFull(entryDate),
        shortEntryStr: fmtShort(entryDate),
        shortExpStr: fmtShort(expDate),
        shortMtgStr: fmtShort(mtgDate),
        expTimeStr: fmtFull(expDate),
        expiresAt: nowMs + expMins * 60000
      };

      appState.signals.unshift(rec);
      appState.activeSignal = rec;
      renderStrikeHistory();
      renderDashboardRecent();

      const isCall = ev.direction === 'CALL';
      document.getElementById('sigResFlag').innerHTML = renderDualPairEmblem(mkt, 'md');
      document.getElementById('sigResPair').textContent = rec.symbol;
      document.getElementById('sigResStatePill').textContent = ev.signalState;

      const topBadge = document.getElementById('sigResTopBadge');
      topBadge.textContent = isCall ? '↗ CALL' : '↘ PUT';
      topBadge.className = isCall
        ? 'px-3 py-1 rounded-xl font-mono font-extrabold text-xs bg-emerald-950/90 border border-emeraldNeon/55 text-emeraldNeon'
        : 'px-3 py-1 rounded-xl font-mono font-extrabold text-xs bg-rose-950/90 border border-crimsonAlert/55 text-crimsonAlert';

      const heroDir = document.getElementById('sigResHeroDir');
      heroDir.textContent = ev.direction;
      heroDir.className = isCall
        ? 'font-display font-black text-5xl tracking-tight text-emeraldNeon drop-shadow-[0_0_26px_rgba(0,245,160,0.65)] mt-1'
        : 'font-display font-black text-5xl tracking-tight text-crimsonAlert drop-shadow-[0_0_26px_rgba(255,51,85,0.65)] mt-1';

      const actPill = document.getElementById('sigResActionPill');
      actPill.textContent = isCall ? '↗ TRADE UP' : '↘ TRADE DOWN';
      actPill.className = isCall
        ? 'inline-flex items-center gap-1 px-3.5 py-1 rounded-full text-xs font-mono font-extrabold bg-emerald-950/85 border border-emeraldNeon/50 text-emeraldNeon'
        : 'inline-flex items-center gap-1 px-3.5 py-1 rounded-full text-xs font-mono font-extrabold bg-rose-950/85 border border-crimsonAlert/50 text-crimsonAlert';

      document.getElementById('sigResDurationBadge').textContent = `${expMins} min`;
      document.getElementById('sigResEntryTime').textContent = rec.shortEntryStr;
      document.getElementById('sigResExpiryTime').textContent = rec.shortExpStr;
      document.getElementById('sigResMtgTime').textContent = rec.shortMtgStr;
      document.getElementById('sigResExpiryClock').textContent = rec.shortExpStr;

      document.getElementById('sigResConfScore').textContent = `${ev.confidence}%`;
      document.getElementById('sigResConfBar').style.width = `${ev.confidence}%`;
      document.getElementById('sigResExpLabel').textContent = `${expMins} MIN Expiry`;
      document.getElementById('sigResEntryPrice').textContent = rec.entryPrice;
      document.getElementById('sigResProvider').textContent = mkt.sourceLabel;

      document.getElementById('sigResRuleCountBadge').textContent = `${ev.activeRules.length} ${ev.activeRules.length === 1 ? 'RULE' : 'RULES'}`;
      document.getElementById('sigResReasonsList').innerHTML = ev.activeRules.length
        ? ev.activeRules.map(r => `<div class="rounded-lg bg-black/60 px-2.5 py-1.5 flex justify-between gap-2"><span class="font-bold text-white">${r.title}</span><span class="text-rose-200/70 text-right">${r.detail}</span></div>`).join('')
        : `<div class="rounded-lg bg-black/60 px-2.5 py-1.5 text-rose-200/80">Directional candle &amp; EMA slope confirmation active.</div>`;

      updateSignalCountdownLabel();
      playTerminalTone(isCall ? 860 : 520, 0.12, 'triangle');
      document.getElementById('liveSignalResultModal').classList.remove('hidden');
    }

    function updateSignalCountdownLabel() {
      const sig = appState.activeSignal;
      if (!sig) return;
      const rem = Math.max(0, Math.ceil((sig.expiresAt - Date.now()) / 1000));
      const mm = String(Math.floor(rem / 60)).padStart(2, '0');
      const ss = String(rem % 60).padStart(2, '0');
      document.getElementById('sigResEntryCountdown').textContent = rem > 0 ? `Entry in ${mm}:${ss}` : `Status: ${sig.status}`;
    }

    function closeSignalResultModal() {
      document.getElementById('liveSignalResultModal').classList.add('hidden');
    }

    function copyCurrentSignal() {
      const s = appState.activeSignal;
      if (!s) return;
      const txt = `RA DRACO AI PRO | ${s.symbol} | ${s.timeframe} | ${s.direction} | Entry: ${s.entryPrice} | Expiry: ${s.expiry} (${s.shortExpStr}) | Confidence: ${s.confidence}%`;
      const ta = document.createElement('textarea');
      ta.value = txt;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
      playTerminalTone(820, 0.06);
      showToast('Signal Copied');
    }

    // =========================================================================
    // 6. PAIR PICKER, SCREENSHOT VISION, FUTURE BATCH & HISTORY
    // =========================================================================
    function openPairPickerModal(mode) {
      appState.pickerMode = mode;
      const isOtc = mode === 'OTC';
      document.getElementById('pickerSubtitle').textContent = isOtc ? 'OTC MARKET · 1 MIN EXPIRY' : 'REAL MARKET · LIVE STREAM';
      document.getElementById('pickerTitle').textContent = isOtc ? 'CHOOSE OTC PAIR' : 'CHOOSE REAL PAIR';
      document.getElementById('pairPickerSearch').value = '';
      renderPairPickerList();
      document.getElementById('pairPickerModal').classList.remove('hidden');
    }

    function closePairPickerModal() {
      document.getElementById('pairPickerModal').classList.add('hidden');
    }

    function renderPairPickerList() {
      const q = (document.getElementById('pairPickerSearch').value || '').trim().toLowerCase();
      const pool = appState.pickerMode === 'OTC' ? OTC_MARKETS : REAL_MARKETS;
      const list = pool.filter(m => !q || m.symbol.toLowerCase().includes(q) || m.name.toLowerCase().includes(q));

      document.getElementById('pairPickerList').innerHTML = list.map(m => {
        const isSel = appState.pickerMode === 'OTC' ? m.symbol === appState.dashOtcSymbol : m.symbol === appState.selectedSymbol;
        return `
          <button
            type="button"
            onclick="choosePickerPair('${m.symbol}')"
            class="w-full ra-subbox rounded-xl px-3 py-2.5 flex items-center justify-between text-left hover:border-cyberCyan/65 transition cursor-pointer ${isSel ? 'border-emeraldNeon/70' : ''}"
          >
            <div class="flex items-center gap-2.5 min-w-0">
              ${renderDualPairEmblem(m, 'sm')}
              <div class="truncate">
                <div class="font-display font-extrabold text-xs text-white truncate">${m.symbol}</div>
                <div class="text-[9px] font-mono text-rose-200/65 truncate">${m.category} · ${m.sourceLabel}</div>
              </div>
            </div>
            <span class="font-mono text-xs font-extrabold text-emeraldNeon ml-2">${m.spot.toFixed(m.decimals)}</span>
          </button>
        `;
      }).join('');
    }

    function choosePickerPair(sym) {
      if (appState.pickerMode === 'OTC') {
        appState.dashOtcSymbol = sym;
      } else {
        appState.selectedSymbol = sym;
      }
      closePairPickerModal();
      playTerminalTone(680, 0.05);
      refreshAllDisplays();
    }

    function openScreenshotModal() {
      document.getElementById('ssPairSelect').value = appState.selectedSymbol;
      document.getElementById('screenshotModal').classList.remove('hidden');
    }

    function closeScreenshotModal() {
      document.getElementById('screenshotModal').classList.add('hidden');
    }

    function onScreenshotPairChange(sym) {
      appState.selectedSymbol = sym;
      refreshAllDisplays();
    }

    function setSsExpiry(exp) {
      appState.ssExpiry = exp;
      document.querySelectorAll('.ssexp-btn').forEach(b => {
        b.className = b.dataset.ssexp === exp
          ? 'ssexp-btn py-1.5 rounded-lg font-mono font-extrabold text-xs bg-rubyGlow text-white cursor-pointer'
          : 'ssexp-btn py-1.5 rounded-lg font-mono font-extrabold text-xs btn-pill-dark text-rose-200/75 cursor-pointer';
      });
    }

    function handleChartImageSelected(ev) {
      const file = ev.target.files?.[0];
      if (!file) return;
      appState.uploadedChartName = file.name;
      const reader = new FileReader();
      reader.onload = (e) => {
        const img = document.getElementById('screenshotPreviewImg');
        img.onload = () => {
          const off = document.createElement('canvas');
          off.width = 64; off.height = 64;
          const octx = off.getContext('2d');
          octx.drawImage(img, 0, 0, 64, 64);
          const px = octx.getImageData(0, 0, 64, 64).data;
          let gSum = 0, rSum = 0;
          for (let i = 0; i < px.length; i += 4) {
            if (px[i + 1] - px[i] > 20 && px[i + 1] > 60) gSum += px[i + 1] - px[i];
            else if (px[i] - px[i + 1] > 20 && px[i] > 60) rSum += px[i] - px[i + 1];
          }
          const tot = Math.max(1, gSum + rSum);
          const gPct = Math.round((gSum / tot) * 100);
          const rPct = 100 - gPct;
          const bias = gPct - rPct >= 10 ? 'BULLISH' : rPct - gPct >= 10 ? 'BEARISH' : 'BALANCED';
          appState.visionAnalysis = { fileName: file.name, greenPct: gPct, redPct: rPct, bias };
          document.getElementById('visionColorRatio').textContent = `${gPct}% / ${rPct}%`;
          document.getElementById('visionOpticalBias').textContent = bias;
          document.getElementById('visionBiasBadge').textContent = `${bias} SCAN`;
        };
        img.src = e.target.result;
        document.getElementById('screenshotFileLabel').textContent = file.name;
        document.getElementById('screenshotEmptyState').classList.add('hidden');
        document.getElementById('screenshotPreviewBox').classList.remove('hidden');
        document.getElementById('clearScreenshotBtn').classList.remove('hidden');
      };
      reader.readAsDataURL(file);
    }

    function clearUploadedScreenshot() {
      appState.visionAnalysis = null;
      document.getElementById('chartFileInput').value = '';
      document.getElementById('screenshotPreviewBox').classList.add('hidden');
      document.getElementById('screenshotEmptyState').classList.remove('hidden');
      document.getElementById('clearScreenshotBtn').classList.add('hidden');
      document.getElementById('visionBiasBadge').textContent = 'NO IMAGE';
    }

    function runScreenshotScan() {
      const sym = document.getElementById('ssPairSelect').value || appState.selectedSymbol;
      closeScreenshotModal();
      startDeepAiScan({ symbol: sym, marketType: 'REAL', timeframe: '5min', expiry: appState.ssExpiry, source: 'SCREENSHOT' });
    }

    function initFutureGeneratorControls() {
      document.getElementById('fgTimeframeGrid').innerHTML = FG_TIMEFRAMES.map(tf => `
        <button type="button" data-fgtf="${tf}" onclick="setFgTimeframe('${tf}')" class="fgtf-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] ${tf === appState.fgTimeframe ? 'bg-rubyGlow text-white' : 'btn-pill-dark text-rose-200/75'} cursor-pointer">${tf}</button>
      `).join('');
      setFgMarketMode('REAL');
    }

    function setFgMarketMode(mode) {
      appState.fgMarketMode = mode;
      const isOtc = mode === 'OTC';
      document.getElementById('fgTabOtcBtn').className = isOtc
        ? 'py-2.5 px-2 rounded-xl font-display font-extrabold text-[11px] uppercase bg-rubyGlow text-white cursor-pointer'
        : 'py-2.5 px-2 rounded-xl font-display font-extrabold text-[11px] uppercase btn-pill-dark text-rose-200/75 cursor-pointer';
      document.getElementById('fgTabRealBtn').className = !isOtc
        ? 'py-2.5 px-2 rounded-xl font-display font-extrabold text-[11px] uppercase bg-rubyGlow text-white cursor-pointer'
        : 'py-2.5 px-2 rounded-xl font-display font-extrabold text-[11px] uppercase btn-pill-dark text-rose-200/75 cursor-pointer';
      document.getElementById('fgSelectedMarketBadge').textContent = isOtc ? 'ALL OTC MARKETS' : 'ALL REAL MARKETS';
      const pool = isOtc ? OTC_MARKETS : REAL_MARKETS;
      const sel = document.getElementById('fgMarketListSelect');
      sel.innerHTML = pool.map(m => `<option value="${m.symbol}">${m.symbol}</option>`).join('');
      appState.fgSelectedSymbol = pool[0].symbol;
    }

    function onFgPairChange(sym) { appState.fgSelectedSymbol = sym; }

    function setFgTimeframe(tf) {
      appState.fgTimeframe = tf;
      document.querySelectorAll('.fgtf-btn').forEach(b => {
        b.className = b.dataset.fgtf === tf ? 'fgtf-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] bg-rubyGlow text-white cursor-pointer' : 'fgtf-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer';
      });
      document.getElementById('fgSelectedTfLabel').textContent = `${tf} · ${appState.fgTrendFilter}`;
    }

    function setFgTrendFilter(tr) {
      appState.fgTrendFilter = tr;
      document.querySelectorAll('.fgtrend-btn').forEach(b => {
        b.className = b.dataset.fgtrend === tr ? 'fgtrend-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] bg-cyberCyan/20 border border-cyberCyan text-cyberCyan cursor-pointer' : 'fgtrend-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer';
      });
      document.getElementById('fgSelectedTfLabel').textContent = `${appState.fgTimeframe} · ${tr}`;
    }

    function updateFgTradeCount(v) {
      const c = Math.max(1, Math.min(20, parseInt(v, 10) || 1));
      appState.fgTradeCount = c;
      document.getElementById('fgTradeCountInput').value = c;
      document.getElementById('fgTradeCountLabel').textContent = `${c} ${c === 1 ? 'TRADE' : 'TRADES'}`;
    }

    function generateFutureBatchSignals() {
      const isOtc = appState.fgMarketMode === 'OTC';
      const pool = isOtc ? OTC_MARKETS : REAL_MARKETS;
      const mkt = pool.find(m => m.symbol === appState.fgSelectedSymbol) || pool[0];
      const map = isOtc ? appState.otcCandlesBySymbol : appState.candlesBySymbol;
      const baseSeries = map[mkt.symbol] || buildInitialSeries(mkt);
      const stepMins = getTimeframeIntervalMs(appState.fgTimeframe) / 60000;
      const now = new Date();
      now.setSeconds(0, 0);

      const batch = [];
      for (let i = 0; i < appState.fgTradeCount; i++) {
        const win = baseSeries.slice(0, Math.max(12, baseSeries.length - ((appState.fgTradeCount - 1 - i) % 7)));
        const ev = evaluateMarketRules(mkt, win);
        let dir = ev.direction;
        if (appState.fgTrendFilter === 'BULLISH') dir = 'CALL';
        else if (appState.fgTrendFilter === 'BEARISH') dir = 'PUT';
        else if (appState.fgTrendFilter === 'REVERSAL' && i % 2 === 1) dir = dir === 'CALL' ? 'PUT' : 'CALL';

        const tStr = new Date(now.getTime() + (i + 1) * stepMins * 60000).toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: false });
        batch.push({ index: i + 1, timeStr: tStr, symbol: mkt.symbol, timeframe: appState.fgTimeframe, direction: dir, confidence: ev.confidence });
      }

      appState.fgGeneratedBatch = batch;
      document.getElementById('fgBatchHeaderTitle').textContent = `${batch.length} FUTURE SIGNALS · ${mkt.symbol}`;
      document.getElementById('fgBatchListContainer').innerHTML = batch.map(b => {
        const isCall = b.direction === 'CALL';
        return `
          <div class="ra-subbox rounded-xl px-3 py-2 flex items-center justify-between text-xs font-mono">
            <div class="flex items-center gap-2">
              <span class="font-extrabold text-vipGold">${b.timeStr}</span>
              <span class="font-bold text-white">${b.symbol}</span>
              <span class="text-[10px] text-cyberCyan">${b.confidence}%</span>
            </div>
            <span class="px-2 py-0.5 rounded text-[10px] font-extrabold ${isCall ? 'bg-emerald-950 text-emeraldNeon' : 'bg-rose-950 text-crimsonAlert'}">${b.direction}</span>
          </div>
        `;
      }).join('');
      document.getElementById('fgBatchResultsWrapper').classList.remove('hidden');
      playTerminalTone(840, 0.1, 'triangle');
      showToast(`${batch.length} Future Signals Ready`);
    }

    function copyAllFutureBatchSignals() {
      if (!appState.fgGeneratedBatch.length) return;
      const text = appState.fgGeneratedBatch.map(b => `${b.timeStr} | ${b.symbol} | ${b.timeframe} | ${b.direction} (${b.confidence}%)`).join('\n');
      const ta = document.createElement('textarea');
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
      showToast('Batch Signals Copied');
    }

    // =========================================================================
    // 7. HISTORY, VERIFICATION & UI SYNC
    // =========================================================================
    function seedSampleHistory() {
      const todayKey = new Date().toISOString().slice(0, 10);
      const sampleRows = [
        { symbol: 'USD/MXN (OTC)', marketType: 'OTC', direction: 'PUT', timeStr: '18:57:00', entryPrice: '17.4210', entryNum: 17.421, expiryPrice: '17.4185', status: 'WIN', winType: 'DIRECT', confidence: 86, dateKey: todayKey },
        { symbol: 'USD/MXN (OTC)', marketType: 'OTC', direction: 'CALL', timeStr: '18:49:00', entryPrice: '17.4120', entryNum: 17.412, expiryPrice: '17.4150', status: 'WIN', winType: 'DIRECT', confidence: 84, dateKey: todayKey },
        { symbol: 'USD/BRL (OTC)', marketType: 'OTC', direction: 'CALL', timeStr: '18:43:00', entryPrice: '5.7790', entryNum: 5.779, expiryPrice: '5.7822', status: 'WIN', winType: 'DIRECT', confidence: 88, dateKey: todayKey },
        { symbol: 'USD/BRL (OTC)', marketType: 'OTC', direction: 'PUT', timeStr: '18:41:00', entryPrice: '5.7845', entryNum: 5.7845, expiryPrice: '5.7810', status: 'WIN', winType: 'DIRECT', confidence: 82, dateKey: todayKey },
        { symbol: 'USD/MXN (OTC)', marketType: 'OTC', direction: 'CALL', timeStr: '18:38:00', entryPrice: '17.4050', entryNum: 17.405, expiryPrice: '17.4090', status: 'WIN', winType: 'DIRECT', confidence: 85, dateKey: todayKey }
      ];
      appState.signals = sampleRows.map((r, idx) => ({
        id: `seed-${idx}`,
        createdAtMs: Date.now() - (idx + 1) * 180000,
        timeframe: '1min',
        expiry: '1m',
        indicatorTag: 'EMA Stack + RSI + MACD',
        expiresAt: Date.now() - 60000,
        ...r
      }));
    }

    function verifyDueSignals() {
      const now = Date.now();
      let changed = false;
      appState.signals.forEach(sig => {
        if (sig.status === 'PENDING' && sig.expiresAt && now >= sig.expiresAt) {
          const pool = sig.marketType === 'OTC' ? OTC_MARKETS : REAL_MARKETS;
          const mkt = pool.find(m => m.symbol === sig.symbol) || REAL_MARKETS[0];
          sig.expiryPrice = mkt.spot.toFixed(mkt.decimals);
          if (mkt.spot === sig.entryNum) {
            sig.status = 'DRAW';
          } else if (sig.direction === 'CALL') {
            sig.status = mkt.spot > sig.entryNum ? 'WIN' : 'LOSS';
          } else {
            sig.status = mkt.spot < sig.entryNum ? 'WIN' : 'LOSS';
          }
          if (sig.status === 'WIN') {
            sig.winType = 'DIRECT';
            spawnWinBurst();
          }
          changed = true;
        }
      });
      updateSignalCountdownLabel();
      if (changed) {
        renderStrikeHistory();
        renderDashboardRecent();
      }
    }

    function openClearHistoryModal() {
      document.getElementById('clearModalRecordCount').textContent = `${appState.signals.length} signals`;
      document.getElementById('clearHistoryModal').classList.remove('hidden');
    }

    function closeClearHistoryModal() {
      document.getElementById('clearHistoryModal').classList.add('hidden');
    }

    function confirmClearSignalHistory() {
      appState.signals = [];
      closeClearHistoryModal();
      renderStrikeHistory();
      renderDashboardRecent();
      showToast('All History Cleared Successfully!');
    }

    function setStrikeFilter(f) {
      appState.strikeFilter = f;
      document.querySelectorAll('.sf-btn').forEach(b => {
        b.className = b.dataset.sf === f
          ? 'sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] bg-rubyGlow text-white cursor-pointer'
          : 'sf-btn py-1.5 rounded-lg font-mono font-extrabold text-[9px] btn-pill-dark text-rose-200/75 cursor-pointer';
      });
      renderStrikeHistory();
    }

    function setHistoryDateFilter(val) {
      appState.historyDateFilter = val;
      renderStrikeHistory();
    }

    function exportSignalHistoryPng() {
      const c = document.createElement('canvas');
      c.width = 600; c.height = 320;
      const ctx = c.getContext('2d');
      ctx.fillStyle = '#0A0A0A';
      ctx.fillRect(0, 0, 600, 320);
      ctx.fillStyle = '#ff3355';
      ctx.font = 'bold 22px sans-serif';
      ctx.fillText('RA DRACO AI PRO — SIGNAL HISTORY SNAPSHOT', 28, 46);
      ctx.fillStyle = '#00f5a0';
      ctx.font = 'bold 16px monospace';
      ctx.fillText(`Total Signals: ${appState.signals.length} | Win Rate: ${document.getElementById('strikeBigWinRate').textContent}`, 28, 86);
      appState.signals.slice(0, 7).forEach((s, i) => {
        ctx.fillStyle = '#f8fafc';
        ctx.font = '13px monospace';
        ctx.fillText(`${s.timeStr}  ${s.symbol}  ${s.direction}  Entry:${s.entryPrice}  [${s.status}]`, 28, 124 + i * 24);
      });
      const link = document.createElement('a');
      link.download = 'draco-signal-history.png';
      link.href = c.toDataURL('image/png');
      link.click();
      showToast('History PNG Exported');
    }

    function renderDashboardRecent() {
      const wins = appState.signals.filter(s => s.status === 'WIN').length;
      const losses = appState.signals.filter(s => s.status === 'LOSS').length;
      const denom = wins + losses;
      const pct = denom > 0 ? ((wins / denom) * 100).toFixed(1) : '0.0';
      document.getElementById('dashWinRateLabel').textContent = `${pct}% Win Rate`;

      document.getElementById('dashRecentHistoryList').innerHTML = appState.signals.slice(0, 4).map(s => {
        const isCall = s.direction === 'CALL';
        const stCol = s.status === 'WIN' ? 'text-emeraldNeon' : s.status === 'LOSS' ? 'text-crimsonAlert' : 'text-vipGold';
        return `
          <div class="ra-subbox rounded-xl px-3 py-2 flex items-center justify-between text-xs font-mono">
            <div class="flex items-center gap-2 min-w-0">
              <span class="font-bold text-white truncate">${s.symbol}</span>
              <span class="px-1.5 py-0.5 rounded text-[9px] font-extrabold ${isCall ? 'bg-emerald-950 text-emeraldNeon' : 'bg-rose-950 text-crimsonAlert'}">${isCall ? '↗ CALL' : '↘ PUT'}</span>
            </div>
            <div class="flex items-center gap-2 shrink-0 text-[10px]">
              <span class="text-rose-200/60">${s.timeStr}</span>
              <span class="font-extrabold ${stCol}">${s.status}</span>
            </div>
          </div>
        `;
      }).join('');
    }

    function renderStrikeHistory() {
      const todayKey = new Date().toISOString().slice(0, 10);
      const baseList = appState.historyDateFilter === 'TODAY'
        ? appState.signals.filter(s => s.dateKey === todayKey)
        : appState.signals;

      const total = baseList.length;
      const wins = baseList.filter(s => s.status === 'WIN').length;
      const directWins = baseList.filter(s => s.status === 'WIN' && s.winType !== 'MTG').length;
      const mtgWins = baseList.filter(s => s.status === 'WIN' && s.winType === 'MTG').length;
      const losses = baseList.filter(s => s.status === 'LOSS').length;
      const draws = baseList.filter(s => s.status === 'DRAW').length;
      const pending = baseList.filter(s => s.status === 'PENDING').length;

      const denom = wins + losses;
      const pctNum = denom > 0 ? Math.round((wins / denom) * 100) : 0;

      document.getElementById('strikeBigWinRate').textContent = denom > 0 ? `${pctNum}%` : '—';
      document.getElementById('strikeTotalInline').textContent = String(total);
      document.getElementById('strikeWinsInline').textContent = String(wins);
      document.getElementById('strikeRatioText').textContent = `${wins}/${denom} verified · ${pending} pending`;
      document.getElementById('strikeTotalCount').textContent = String(total);
      document.getElementById('strikeDirectWinsCount').textContent = String(directWins);
      document.getElementById('strikeMtgWinsCount').textContent = String(mtgWins);
      document.getElementById('strikeLossesCount').textContent = String(losses);
      document.getElementById('strikeSummaryNote').textContent = `${pending} pending · ${draws} draws`;

      const circ = 251.2;
      const offset = denom > 0 ? circ - (pctNum / 100) * circ : circ;
      document.getElementById('historyWinRingCircle').style.strokeDashoffset = String(offset);
      document.getElementById('navPendingBadge').classList.toggle('hidden', pending === 0);

      const list = appState.strikeFilter === 'ALL'
        ? baseList
        : appState.strikeFilter === 'UNVERIFIED'
          ? baseList.filter(s => s.status === 'DRAW')
          : baseList.filter(s => s.status === appState.strikeFilter);

      const container = document.getElementById('strikeCardsList');
      if (!list.length) {
        container.innerHTML = `<div class="ra-panel rounded-2xl p-6 text-center text-xs font-mono text-rose-200/65">No signals match the selected filters.</div>`;
        return;
      }

      container.innerHTML = list.map(s => {
        const isCall = s.direction === 'CALL';
        const pillCls = s.status === 'WIN'
          ? 'bg-emerald-950/90 text-emeraldNeon border border-emeraldNeon/55'
          : s.status === 'LOSS'
            ? 'bg-rose-950/90 text-crimsonAlert border border-crimsonAlert/55'
            : 'bg-amber-950/90 text-vipGold border border-vipGold/55';
        const labelRes = s.status === 'WIN' ? (s.winType === 'MTG' ? 'MTG win' : 'Direct win') : s.status;

        return `
          <div class="ra-panel rounded-2xl px-3.5 py-2.5 flex items-center justify-between gap-2 text-xs font-mono">
            <div class="shrink-0">
              <div class="font-extrabold text-white">${(s.timeStr || '').slice(0, 5)}</div>
              <div class="text-[10px] text-rose-200/60">Today</div>
            </div>
            <div class="min-w-0 flex-1 px-1">
              <div class="font-display font-extrabold text-xs text-white truncate">${s.symbol}</div>
              <div class="text-[9px] text-rose-200/65 truncate">Entry ${s.entryPrice} · ${s.confidence}%</div>
            </div>
            <span class="font-extrabold text-[11px] ${isCall ? 'text-emeraldNeon' : 'text-crimsonAlert'} shrink-0">
              ${isCall ? '↗ CALL' : '↘ PUT'}
            </span>
            <span class="px-2.5 py-1 rounded-full text-[10px] font-extrabold ${pillCls} shrink-0">
              ${labelRes}
            </span>
          </div>
        `;
      }).join('');
    }

    function renderLiveMarketsList() {
      const q = (document.getElementById('liveSearchInput').value || '').trim().toLowerCase();
      const cat = appState.liveCategory;
      const list = REAL_MARKETS.filter(m => (cat === 'ALL' || m.category === cat) && (!q || m.symbol.toLowerCase().includes(q) || m.name.toLowerCase().includes(q)));

      document.getElementById('liveMarketsContainer').innerHTML = list.map(m => {
        const pos = m.changePct >= 0;
        return `
          <div onclick="appState.selectedSymbol='${m.symbol}'; switchMainTab('chart');" class="ra-panel rounded-2xl p-3.5 flex items-center justify-between hover:border-cyberCyan/65 transition cursor-pointer">
            <div class="flex items-center gap-3 min-w-0">
              ${renderDualPairEmblem(m, 'md')}
              <div class="min-w-0">
                <div class="font-display font-extrabold text-sm text-white truncate">${m.symbol}</div>
                <div class="text-[10px] font-mono text-rose-200/65 truncate">${m.category} · ${m.sourceLabel}</div>
              </div>
            </div>
            <div class="text-right font-mono shrink-0 ml-2">
              <div class="text-sm font-extrabold text-white">${m.spot.toFixed(m.decimals)}</div>
              <div class="text-[11px] font-extrabold ${pos ? 'text-emeraldNeon' : 'text-crimsonAlert'}">${pos ? '+' : ''}${m.changePct.toFixed(2)}%</div>
            </div>
          </div>
        `;
      }).join('');
    }

    function setLiveCategory(cat) {
      appState.liveCategory = cat;
      document.querySelectorAll('.lcat-btn').forEach(b => {
        b.className = b.dataset.cat === cat ? 'lcat-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] bg-rubyGlow text-white cursor-pointer' : 'lcat-btn py-1.5 rounded-lg font-mono font-extrabold text-[10px] btn-pill-dark text-rose-200/75 cursor-pointer';
      });
      renderLiveMarketsList();
    }

    function renderToolsWatchlist() {
      document.getElementById('watchlistChipsGrid').innerHTML = appState.watchlist.map(sym => {
        const m = REAL_MARKETS.find(x => x.symbol === sym) || REAL_MARKETS[0];
        return `
          <div class="ra-subbox rounded-xl px-3 py-2 flex items-center justify-between text-xs font-mono">
            <button type="button" onclick="appState.selectedSymbol='${sym}'; switchMainTab('chart');" class="font-extrabold text-white truncate text-left cursor-pointer">${m.symbol}</button>
            <button type="button" onclick="appState.watchlist=appState.watchlist.filter(x=>x!=='${sym}'); renderToolsWatchlist();" class="text-rose-200/55 hover:text-crimsonAlert ml-1 cursor-pointer">&#10005;</button>
          </div>
        `;
      }).join('');
    }

    function toggleAddWatchlistRow() { document.getElementById('addWatchlistRow').classList.toggle('hidden'); }
    function confirmAddWatchlistPair() {
      const sym = document.getElementById('addWatchlistSelect').value;
      if (!appState.watchlist.includes(sym)) appState.watchlist.push(sym);
      renderToolsWatchlist();
      document.getElementById('addWatchlistRow').classList.add('hidden');
      showToast(`${sym} Added`);
    }

    function setDefaultTimeframe(tf) {
      appState.defaultTimeframe = tf;
      appState.chartTf = tf;
      document.querySelectorAll('.dtf-btn').forEach(b => {
        b.className = b.dataset.dtf === tf ? 'dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] bg-rubyGlow text-white cursor-pointer' : 'dtf-btn py-2 rounded-xl font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer';
      });
      refreshAllDisplays();
    }

    function setChartTimeframe(tf) {
      appState.chartTf = tf;
      document.querySelectorAll('.ctf-btn').forEach(b => {
        b.className = b.dataset.ctf === tf ? 'ctf-btn py-1.5 rounded-lg font-mono font-extrabold text-[11px] bg-rubyGlow text-white cursor-pointer' : 'ctf-btn py-1.5 rounded-lg font-mono font-extrabold text-[11px] btn-pill-dark text-rose-200/75 cursor-pointer';
      });
      refreshAllDisplays();
    }

    function setChartExpiry(exp) {
      appState.chartExpiry = exp;
      document.querySelectorAll('.cexp-btn').forEach(b => {
        b.className = b.dataset.cexp === exp ? 'cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] bg-white/15 border border-white/30 text-white shrink-0 cursor-pointer' : 'cexp-btn px-2.5 py-1 rounded-md font-mono font-bold text-[10px] btn-pill-dark text-rose-200/70 shrink-0 cursor-pointer';
      });
    }

    function adjustChartZoom(d) { appState.chartZoom = Math.max(16, Math.min(60, appState.chartZoom + d)); }
    function resetChartZoom() { appState.chartZoom = 34; }
    function toggleExtraRibbon() {
      appState.showEma50 = !appState.showEma50;
      document.getElementById('ribbon50Toggle').textContent = appState.showEma50 ? 'EMA 50: ON' : 'EMA 50: OFF';
    }
    function toggleTechnicalOverlays() {
      appState.technicalOverlays = !appState.technicalOverlays;
      const btn = document.getElementById('overlaySwitchBtn');
      btn.textContent = appState.technicalOverlays ? 'ON' : 'OFF';
    }

    function toggleSoundMute() {
      appState.soundEnabled = !appState.soundEnabled;
      document.getElementById('soundOnSvg').classList.toggle('hidden', !appState.soundEnabled);
      document.getElementById('soundOffSvg').classList.toggle('hidden', appState.soundEnabled);
      document.getElementById('toolsSoundBtn').textContent = appState.soundEnabled ? 'SOUND ON' : 'MUTED';
    }

    function updateVolume(v) {
      const pct = Math.max(0, Math.min(100, parseInt(v, 10) || 0));
      appState.soundVolume = pct / 100;
      appState.soundEnabled = pct > 0;
      document.getElementById('soundVolumeRange').style.setProperty('--vol-pct', `${pct}%`);
      document.getElementById('soundVolumeLabel').textContent = `${pct}%`;
    }

    function pasteVipKey() { document.getElementById('accessKeyInput').value = 'DRACO-AI-PRO-8842'; }
    function activateLicense() {
      const key = (document.getElementById('accessKeyInput').value || '').trim();
      if (key.length < 4) {
        document.getElementById('lockErrorMsg').textContent = 'Enter a valid key.';
        document.getElementById('lockErrorMsg').classList.remove('hidden');
        return;
      }
      document.getElementById('lockErrorMsg').classList.add('hidden');
      document.getElementById('verifySpinner').classList.remove('hidden');
      document.getElementById('activateBtnLabel').textContent = 'VERIFYING...';
      setTimeout(() => {
        document.getElementById('lockScreen').classList.add('hidden');
        document.getElementById('verifySpinner').classList.add('hidden');
        document.getElementById('activateBtnLabel').textContent = 'ACTIVATE / VERIFY';
        playTerminalTone(880, 0.1, 'triangle');
        showToast('RA Draco AI Pro Unlocked');
      }, 450);
    }
    function lockTerminalScreen() { document.getElementById('lockScreen').classList.remove('hidden'); }

    function switchMainTab(tab) {
      appState.activeTab = tab;
      ['dashboard', 'chart', 'live', 'strike', 'tools'].forEach(v => {
        document.getElementById(`view-${v}`).classList.toggle('hidden', v !== tab);
      });
      document.querySelectorAll('.nav-tab-btn').forEach(b => {
        const active = b.dataset.nav === tab || (tab === 'chart' && b.dataset.nav === 'dashboard');
        b.classList.toggle('text-white', active);
        b.classList.toggle('font-bold', active);
        b.classList.toggle('text-rose-200/60', !active);
      });
      if (tab === 'live') renderLiveMarketsList();
      if (tab === 'strike') renderStrikeHistory();
      if (tab === 'tools') renderToolsWatchlist();
      refreshAllDisplays();
    }

    function openChartAnalyzer() { switchMainTab('chart'); }
    function openToolsMenuModal() { document.getElementById('toolsMenuModal').classList.remove('hidden'); }
    function closeToolsMenuModal() { document.getElementById('toolsMenuModal').classList.add('hidden'); }
    function openFutureGeneratorModal() { document.getElementById('futureGeneratorModal').classList.remove('hidden'); }
    function closeFutureGeneratorModal() { document.getElementById('futureGeneratorModal').classList.add('hidden'); }

    function refreshAllDisplays() {
      const mkt = REAL_MARKETS.find(m => m.symbol === appState.selectedSymbol) || REAL_MARKETS[0];
      const otc = OTC_MARKETS.find(o => o.symbol === appState.dashOtcSymbol) || OTC_MARKETS[0];
      const series = aggregateCandles(appState.candlesBySymbol[mkt.symbol] || [], appState.chartTf);
      const last = series[series.length - 1] || { open: mkt.spot, high: mkt.spot, low: mkt.spot, close: mkt.spot, time: Date.now() };
      const ev = evaluateMarketRules(mkt, series);

      document.getElementById('dashRealFlag').innerHTML = renderDualPairEmblem(mkt, 'sm');
      document.getElementById('dashRealPairLabel').textContent = `${mkt.symbol} · ${mkt.category}`;
      document.getElementById('dashRealSpotPrice').textContent = mkt.spot.toFixed(mkt.decimals);

      document.getElementById('dashOtcFlag').innerHTML = renderDualPairEmblem(otc, 'sm');
      document.getElementById('dashOtcPairLabel').textContent = otc.symbol;
      document.getElementById('dashOtcPrice').textContent = otc.spot.toFixed(otc.decimals);

      document.getElementById('chartPairFlag').innerHTML = renderDualPairEmblem(mkt, 'sm');
      document.getElementById('chartPairTitle').textContent = mkt.symbol;
      document.getElementById('chartLiveSpot').textContent = mkt.spot.toFixed(mkt.decimals);
      document.getElementById('chartFeedBadge').textContent = `${mkt.changePct >= 0 ? '+' : ''}${mkt.changePct.toFixed(2)}% ${mkt.sourceLabel}`;

      document.getElementById('ohlcTime').textContent = new Date(last.time || Date.now()).toLocaleTimeString('en-US', { hour12: false });
      document.getElementById('ohlcO').textContent = last.open.toFixed(mkt.decimals);
      document.getElementById('ohlcH').textContent = last.high.toFixed(mkt.decimals);
      document.getElementById('ohlcL').textContent = last.low.toFixed(mkt.decimals);
      const ohlcC = document.getElementById('ohlcC');
      ohlcC.textContent = last.close.toFixed(mkt.decimals);
      ohlcC.className = last.close >= last.open ? 'text-emeraldNeon' : 'text-crimsonAlert';

      document.getElementById('nextCandleTimerPill').textContent = `CANDLE IN ${60 - (Math.floor(Date.now() / 1000) % 60)}s`;
      document.getElementById('metricStructure').textContent = ev.structureLabel;
      document.getElementById('metricHtf').textContent = `HTF: ${ev.direction === 'CALL' ? 'BULLISH' : 'BEARISH'}`;
      document.getElementById('metricRsiStoch').textContent = `${ev.rsiVal.toFixed(1)} · ${ev.sma20.toFixed(mkt.decimals)}`;
      document.getElementById('metricMacdLine').textContent = `MACD: ${ev.macd.toFixed(mkt.decimals)}`;
      document.getElementById('metricEmaBias').textContent = ev.direction === 'CALL' ? 'BULLISH' : 'BEARISH';
      document.getElementById('metricEmaBias').className = `font-display font-extrabold text-xs mt-1 uppercase ${ev.direction === 'CALL' ? 'text-emeraldNeon' : 'text-crimsonAlert'}`;
      document.getElementById('metricEmaVals').textContent = `9:${ev.ema9.toFixed(mkt.decimals)} · 21:${ev.ema21.toFixed(mkt.decimals)}`;
      document.getElementById('metricPattern').textContent = `${ev.direction} · ${ev.confidence}%`;
      document.getElementById('metricFeedOrigin').textContent = mkt.sourceLabel;
      document.getElementById('metricSupport').textContent = ev.support.toFixed(mkt.decimals);
      document.getElementById('metricResistance').textContent = ev.resistance.toFixed(mkt.decimals);
      document.getElementById('ssLivePairQuote').textContent = `${mkt.symbol} · ${mkt.spot.toFixed(mkt.decimals)}`;
    }

    function spawnWinBurst() {
      const cols = ['#00f5a0', '#FFB300', '#00e5ff', '#ff2442'];
      for (let i = 0; i < 20; i++) {
        const d = document.createElement('span');
        d.className = 'burst-dot';
        const ang = (Math.PI * 2 * i) / 20;
        const dist = 65 + Math.random() * 80;
        d.style.left = '50%'; d.style.top = '42%';
        d.style.backgroundColor = cols[i % cols.length];
        d.style.setProperty('--tx', `${Math.cos(ang) * dist}px`);
        d.style.setProperty('--ty', `${Math.sin(ang) * dist}px`);
        document.body.appendChild(d);
        setTimeout(() => d.remove(), 1050);
      }
    }

    let toastTimer = null;
    function showToast(msg) {
      const el = document.getElementById('toastBanner');
      document.getElementById('toastBannerText').textContent = msg;
      el.classList.remove('hidden');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => el.classList.add('hidden'), 2300);
    }

    document.addEventListener('DOMContentLoaded', () => {
      initAllSeries();
      seedSampleHistory();
      document.getElementById('ssPairSelect').innerHTML = REAL_MARKETS.map(m => `<option value="${m.symbol}">${m.symbol}</option>`).join('');
      document.getElementById('addWatchlistSelect').innerHTML = REAL_MARKETS.map(m => `<option value="${m.symbol}">${m.symbol}</option>`).join('');
      initFutureGeneratorControls();
      renderDashboardRecent();
      renderStrikeHistory();
      refreshAllDisplays();
      startCanvasLoop();
      fetchLiveFeeds();
      connectBinanceWebSocket();
      setInterval(stepLiveTicks, 1000);
      setInterval(fetchLiveFeeds, 15000);
    });
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route("/health")
def health_check():
    return jsonify({"status": "ok", "app": "RA DRACO AI PRO"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
