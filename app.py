import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Golf Tempo Metronome",
    page_icon="⛳",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Trim default Streamlit chrome so the component fills mobile and desktop viewports cleanly
st.markdown(
    """
    <style>
      .block-container {
        padding-top: 1.2rem;
        padding-bottom: 1.5rem;
        max-width: 740px;
      }
      header[data-testid="stHeader"] { background: transparent; }
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_APP = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  :root {
    --bg: #0f141b;
    --surface: #171f29;
    --surface-2: #1f2a37;
    --border: #2b3748;
    --text: #edf2f7;
    --muted: #8b9bb0;
    --accent: #10b981;
    --accent-hover: #059669;
    --stop: #ef4444;
    --stop-hover: #dc2626;
    --blue: #3b82f6;
    --amber: #f59e0b;
  }
  * {
    box-sizing: border-box;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }
  body {
    margin: 0;
    padding: 2px;
    background: transparent;
    color: var(--text);
  }
  .shell {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 20px 22px;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }
  .header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 12px;
    flex-wrap: wrap;
  }
  .title {
    font-size: 20px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin: 0;
  }
  .subtitle {
    font-size: 12px;
    color: var(--muted);
  }

  /* Phase Indicators */
  .phases {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
  }
  .phase {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 12px 8px;
    text-align: center;
    transition: transform 70ms ease, border-color 70ms ease, box-shadow 70ms ease;
  }
  .phase-num {
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
    margin-bottom: 3px;
  }
  .phase-label {
    font-size: 14px;
    font-weight: 600;
  }
  .phase.active-1 {
    border-color: var(--blue);
    box-shadow: 0 0 18px rgba(59, 130, 246, 0.35);
    transform: scale(1.025);
  }
  .phase.active-2 {
    border-color: var(--amber);
    box-shadow: 0 0 18px rgba(245, 158, 11, 0.35);
    transform: scale(1.025);
  }
  .phase.active-3 {
    border-color: var(--accent);
    box-shadow: 0 0 18px rgba(16, 185, 129, 0.42);
    transform: scale(1.025);
  }

  .progress-track {
    width: 100%;
    height: 6px;
    background: var(--surface);
    border-radius: 999px;
    overflow: hidden;
  }
  .progress-fill {
    height: 100%;
    width: 0%;
    background: var(--accent);
  }

  /* Transport Bar */
  .transport {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }
  .btn-group {
    display: flex;
    gap: 8px;
    align-items: center;
  }
  button {
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    color: #fff;
    transition: background 120ms ease, border-color 120ms ease;
  }
  #toggleBtn {
    background: var(--accent);
    min-width: 124px;
  }
  #toggleBtn:hover { background: var(--accent-hover); }
  #toggleBtn.running { background: var(--stop); }
  #toggleBtn.running:hover { background: var(--stop-hover); }

  .btn-secondary {
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--text);
  }
  .btn-secondary:hover { background: var(--surface-2); }

  .status-box {
    text-align: right;
    font-size: 12.5px;
    color: var(--muted);
    line-height: 1.4;
  }
  .status-box strong { color: var(--text); }

  /* Metrics Strip */
  .metrics {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
  }
  .metric {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 9px 10px;
  }
  .metric-k {
    font-size: 10.5px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }
  .metric-v {
    font-size: 16px;
    font-weight: 700;
    margin-top: 2px;
    font-variant-numeric: tabular-nums;
  }

  /* Control Sections */
  .panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }
  .grid-2 {
    display: grid;
    grid-template-columns: 1.25fr 1fr;
    gap: 12px;
  }
  .grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
  }
  label.field-label {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: 6px;
  }
  label.field-label span.val {
    color: var(--text);
    font-variant-numeric: tabular-nums;
  }
  select {
    width: 100%;
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 13.5px;
    outline: none;
  }
  select:focus { border-color: var(--accent); }

  /* Segmented Ratio Control */
  .segmented {
    display: grid;
    grid-template-columns: 1fr 1fr;
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 3px;
    gap: 3px;
  }
  .seg-btn {
    background: transparent;
    color: var(--muted);
    padding: 6px 8px;
    font-size: 13px;
    border-radius: 6px;
  }
  .seg-btn.active {
    background: var(--surface-2);
    color: var(--text);
    box-shadow: inset 0 0 0 1px var(--border);
  }

  /* BPM Slider & Nudge */
  .bpm-row {
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .nudge-btn {
    background: var(--bg);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 5px 10px;
    font-size: 13px;
    border-radius: 7px;
    min-width: 36px;
  }
  .nudge-btn:hover { background: var(--surface-2); }
  input[type="range"] {
    flex: 1;
    accent-color: var(--accent);
    cursor: pointer;
    height: 6px;
  }

  /* Ladder Pills */
  .ladder-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }
  .toggle-inline {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    user-select: none;
  }
  .toggle-inline input {
    accent-color: var(--accent);
    width: 15px;
    height: 15px;
    cursor: pointer;
  }
  .rung-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .rung-pill {
    font-size: 12px;
    font-variant-numeric: tabular-nums;
    padding: 4px 10px;
    border-radius: 999px;
    background: var(--bg);
    border: 1px solid var(--border);
    color: var(--muted);
  }
  .rung-pill.active {
    border-color: var(--accent);
    color: var(--text);
    background: rgba(16, 185, 129, 0.14);
    font-weight: 600;
  }
  .rung-pill.done {
    color: #64748b;
    text-decoration: line-through;
  }
  .ladder-body.disabled {
    opacity: 0.45;
    pointer-events: none;
  }

  .check-row {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    padding-top: 2px;
  }
  .hint {
    font-size: 11.5px;
    color: var(--muted);
  }

  @media (max-width: 600px) {
    .grid-2, .grid-3 { grid-template-columns: 1fr; }
    .metrics { grid-template-columns: repeat(2, 1fr); }
  }
</style>
</head>
<body>
<div class="shell">
  <div class="header">
    <h1 class="title">Golf Tempo Metronome</h1>
    <span class="subtitle">Web Audio Hardware Clock · Live BPM Scrubbing · Background Keep-Alive</span>
  </div>

  <!-- 3-Tone Phase Indicators -->
  <div class="phases">
    <div id="p1" class="phase">
      <div class="phase-num">Tone 1</div>
      <div class="phase-label">Takeaway</div>
    </div>
    <div id="p2" class="phase">
      <div class="phase-num">Tone 2</div>
      <div class="phase-label">Top / Transition</div>
    </div>
    <div id="p3" class="phase">
      <div class="phase-num">Tone 3</div>
      <div class="phase-label">Impact</div>
    </div>
  </div>

  <div class="progress-track">
    <div id="progressFill" class="progress-fill"></div>
  </div>

  <!-- Transport Controls -->
  <div class="transport">
    <div class="btn-group">
      <button id="toggleBtn">Start Loop</button>
      <button id="singleBtn" class="btn-secondary">Single Rep</button>
      <button id="resetRepsBtn" class="btn-secondary" title="Reset rep counter and ladder">Reset</button>
    </div>
    <div class="status-box">
      <div id="statusText">Idle</div>
      <div>Active: <strong id="activeBpmLabel">156 BPM</strong> · Reps: <strong id="repCount">0</strong></div>
    </div>
  </div>

  <!-- Live Timing Metrics -->
  <div class="metrics">
    <div class="metric">
      <div class="metric-k">Backswing</div>
      <div id="mBack" class="metric-v">0.83s</div>
    </div>
    <div class="metric">
      <div class="metric-k">Downswing</div>
      <div id="mDown" class="metric-v">0.28s</div>
    </div>
    <div class="metric">
      <div class="metric-k">Total Swing</div>
      <div id="mTotal" class="metric-v">1.11s</div>
    </div>
    <div class="metric">
      <div class="metric-k">30 fps Equiv.</div>
      <div id="mFrames" class="metric-v">24.9 / 8.3</div>
    </div>
  </div>

  <!-- Primary Tempo Controls (100% Client-Side for Zero-Dropout Scrubbing) -->
  <div class="panel">
    <div class="grid-2">
      <div>
        <label class="field-label" for="proSelect">Pro Golfer / Tour Benchmark</label>
        <select id="proSelect"></select>
      </div>
      <div>
        <label class="field-label">Swing Ratio</label>
        <div class="segmented" role="group" aria-label="Swing Ratio">
          <button type="button" id="ratio3" class="seg-btn active">Driver / Iron (3:1)</button>
          <button type="button" id="ratio2" class="seg-btn">Wedge / Chip (2:1)</button>
        </div>
      </div>
    </div>

    <div>
      <label class="field-label" for="bpmSlider">
        <span>Target Tempo (Live Scrubbable)</span>
        <span id="bpmVal" class="val">156 BPM</span>
      </label>
      <div class="bpm-row">
        <button type="button" class="nudge-btn" id="bpmMinus">-2</button>
        <input type="range" id="bpmSlider" min="100" max="200" step="1" value="156" />
        <button type="button" class="nudge-btn" id="bpmPlus">+2</button>
      </div>
    </div>
  </div>

  <!-- Tempo Ladder Drill -->
  <div class="panel">
    <div class="ladder-header">
      <label class="toggle-inline">
        <input type="checkbox" id="ladderEnable" />
        <span>Tempo Ladder Drill</span>
      </label>
      <span id="ladderStatus" class="hint">Off — holding steady BPM</span>
    </div>

    <div id="ladderBody" class="ladder-body disabled">
      <div class="grid-3">
        <div>
          <label class="field-label" for="ladderPattern">Pattern</label>
          <select id="ladderPattern">
            <option value="bracket">Bracket (-Δ → +Δ → Target)</option>
            <option value="ramp">Ramp Up (5-Step)</option>
            <option value="pyramid">Pyramid (-Δ → Target → +Δ → Target)</option>
          </select>
        </div>
        <div>
          <label class="field-label" for="ladderStep">Step Size (Δ BPM)</label>
          <select id="ladderStep">
            <option value="4">±4 BPM</option>
            <option value="6">±6 BPM</option>
            <option value="8" selected>±8 BPM</option>
            <option value="12">±12 BPM</option>
          </select>
        </div>
        <div>
          <label class="field-label" for="ladderReps">Reps per Rung</label>
          <select id="ladderReps">
            <option value="3">3 swings</option>
            <option value="5" selected>5 swings</option>
            <option value="8">8 swings</option>
            <option value="10">10 swings</option>
          </select>
        </div>
      </div>
      <div id="rungStrip" class="rung-strip" style="margin-top: 10px;"></div>
    </div>
  </div>

  <!-- Audio & Background Settings -->
  <div class="panel">
    <div class="grid-3">
      <div>
        <label class="field-label" for="toneSelect">Tone Profile</label>
        <select id="toneSelect">
          <option value="woodblock" selected>Woodblock (Warm)</option>
          <option value="chime">Soft Chime</option>
          <option value="click">Crisp Click</option>
        </select>
      </div>
      <div>
        <label class="field-label" for="pauseSlider">
          <span>Inter-Swing Pause</span>
          <span id="pauseVal" class="val">3.0s</span>
        </label>
        <input type="range" id="pauseSlider" min="0.5" max="8.0" step="0.5" value="3.0" style="width:100%;" />
      </div>
      <div>
        <label class="field-label" for="volSlider">
          <span>Volume</span>
          <span id="volVal" class="val">75%</span>
        </label>
        <input type="range" id="volSlider" min="0.1" max="1.0" step="0.05" value="0.75" style="width:100%;" />
      </div>
    </div>

    <div class="check-row">
      <label class="toggle-inline">
        <input type="checkbox" id="bgAudioCheck" checked />
        <span>Background Audio Keep-Alive & Lock-Screen Controls</span>
      </label>
      <label class="toggle-inline">
        <input type="checkbox" id="readyCueCheck" />
        <span>0.5s Pre-Cue Before Takeaway</span>
      </label>
      <label class="toggle-inline">
        <input type="checkbox" id="ladderLoopCheck" checked />
        <span>Repeat Ladder</span>
      </label>
    </div>
    <div id="bgStatusHint" class="hint">
      Spacebar toggles Start/Stop. Background mode uses a silent audio session + Web Worker clock + Screen Wake Lock.
    </div>
  </div>
</div>

<!-- Hidden silent keep-alive element for mobile background audio / Media Session -->
<audio id="bgKeepAlive" loop playsinline preload="auto"></audio>

<script>
// Unified base unit: u = 43.2 / BPM seconds
// Aligns Golf BPM tiers (126/144/156/184) and Tour Tempo 30fps brackets (30/10, 27/9, 24/8, 21/7; 18/9, 16/8, 14/7)
const UNIT_NUMERATOR = 43.2;

const PRO_PRESETS = [
  { id: "custom", label: "Custom", bpm: null, ratio: null },
  { id: "morikawa", label: "Collin Morikawa — 126 BPM (30/10 · 3:1)", bpm: 126, ratio: 3 },
  { id: "jt", label: "Justin Thomas — 144 BPM (27/9 · 3:1)", bpm: 144, ratio: 3 },
  { id: "camyoung", label: "Cameron Young — 144 BPM (27/9 · 3:1)", bpm: 144, ratio: 3 },
  { id: "els_tiger", label: "Ernie Els / Tiger Woods (27/9) — 144 BPM (3:1)", bpm: 144, ratio: 3 },
  { id: "scheffler", label: "Scottie Scheffler — 156 BPM (24/8 · 3:1)", bpm: 156, ratio: 3 },
  { id: "rory_156", label: "Rory McIlroy (Golf BPM) — 156 BPM (24/8 · 3:1)", bpm: 156, ratio: 3 },
  { id: "exact_24_8", label: "Tour Benchmark 24/8 — 162 BPM (3:1)", bpm: 162, ratio: 3 },
  { id: "rory_21_7", label: "Rory McIlroy (Fast / 21-7) — 184 BPM (3:1)", bpm: 184, ratio: 3 },
  { id: "aberg", label: "Ludvig Åberg — 184 BPM (21/7 · 3:1)", bpm: 184, ratio: 3 },
  { id: "rahm", label: "Jon Rahm — 184 BPM (21/7 · 3:1)", bpm: 184, ratio: 3 },
  { id: "wedge_18_9", label: "Tour Short Game (18/9 Smooth) — 144 BPM (2:1)", bpm: 144, ratio: 2 },
  { id: "wedge_16_8", label: "Tour Short Game (16/8 Medium) — 162 BPM (2:1)", bpm: 162, ratio: 2 },
  { id: "wedge_14_7", label: "Tour Short Game (14/7 Brisk) — 184 BPM (2:1)", bpm: 184, ratio: 2 },
];

const state = {
  bpm: 156,
  ratio: 3, // 3 for 3:1, 2 for 2:1
  tone: "woodblock",
  pauseSec: 3.0,
  volume: 0.75,
  readyCue: false,
  bgAudio: true,
  ladderEnabled: false,
  ladderPattern: "bracket",
  ladderStep: 8,
  ladderRepsPerRung: 5,
  ladderLoop: true,
  ladderRungIdx: 0,
  ladderRepInRung: 0,
};

// Audio & Scheduler Runtime
let audioCtx = null;
let masterGain = null;
let isRunning = false;
let loopMode = false;
let swingScheduled = false;
let nextSwingTime = 0;
let currentSwing = null;
let lastImpactTime = 0;
let activeNodes = [];
let reps = 0;
let rafId = null;
let worker = null;
let fallbackInterval = null;
let wakeLock = null;
let silentWavUrl = null;

// DOM Refs
const el = {
  p1: document.getElementById("p1"),
  p2: document.getElementById("p2"),
  p3: document.getElementById("p3"),
  progressFill: document.getElementById("progressFill"),
  toggleBtn: document.getElementById("toggleBtn"),
  singleBtn: document.getElementById("singleBtn"),
  resetRepsBtn: document.getElementById("resetRepsBtn"),
  statusText: document.getElementById("statusText"),
  activeBpmLabel: document.getElementById("activeBpmLabel"),
  repCount: document.getElementById("repCount"),
  mBack: document.getElementById("mBack"),
  mDown: document.getElementById("mDown"),
  mTotal: document.getElementById("mTotal"),
  mFrames: document.getElementById("mFrames"),
  proSelect: document.getElementById("proSelect"),
  ratio3: document.getElementById("ratio3"),
  ratio2: document.getElementById("ratio2"),
  bpmSlider: document.getElementById("bpmSlider"),
  bpmVal: document.getElementById("bpmVal"),
  bpmMinus: document.getElementById("bpmMinus"),
  bpmPlus: document.getElementById("bpmPlus"),
  ladderEnable: document.getElementById("ladderEnable"),
  ladderBody: document.getElementById("ladderBody"),
  ladderStatus: document.getElementById("ladderStatus"),
  ladderPattern: document.getElementById("ladderPattern"),
  ladderStep: document.getElementById("ladderStep"),
  ladderReps: document.getElementById("ladderReps"),
  ladderLoopCheck: document.getElementById("ladderLoopCheck"),
  rungStrip: document.getElementById("rungStrip"),
  toneSelect: document.getElementById("toneSelect"),
  pauseSlider: document.getElementById("pauseSlider"),
  pauseVal: document.getElementById("pauseVal"),
  volSlider: document.getElementById("volSlider"),
  volVal: document.getElementById("volVal"),
  bgAudioCheck: document.getElementById("bgAudioCheck"),
  readyCueCheck: document.getElementById("readyCueCheck"),
  bgKeepAlive: document.getElementById("bgKeepAlive"),
  bgStatusHint: document.getElementById("bgStatusHint"),
};

// --- Helpers ---
function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

function getLadderRungs() {
  const b = state.bpm;
  const d = state.ladderStep;
  let offsets;
  if (state.ladderPattern === "bracket") offsets = [-d, d, 0];
  else if (state.ladderPattern === "ramp") offsets = [-2 * d, -d, 0, d, 2 * d];
  else offsets = [-d, 0, d, 0];
  return offsets.map((o) => clamp(b + o, 100, 200));
}

function getEffectiveBpm() {
  if (!state.ladderEnabled) return state.bpm;
  const rungs = getLadderRungs();
  const idx = clamp(state.ladderRungIdx, 0, rungs.length - 1);
  return rungs[idx];
}

function computeTimings(bpm, ratio) {
  const down = UNIT_NUMERATOR / bpm;
  const back = ratio * down;
  return { back, down, total: back + down };
}

function refreshMetricsAndLadderUI() {
  const effBpm = getEffectiveBpm();
  const { back, down, total } = computeTimings(effBpm, state.ratio);

  el.bpmVal.textContent = `${state.bpm} BPM`;
  el.bpmSlider.value = String(state.bpm);
  el.activeBpmLabel.textContent = `${effBpm} BPM (${state.ratio}:1)`;
  el.mBack.textContent = `${back.toFixed(2)}s`;
  el.mDown.textContent = `${down.toFixed(2)}s`;
  el.mTotal.textContent = `${total.toFixed(2)}s`;
  el.mFrames.textContent = `${(back * 30).toFixed(1)} / ${(down * 30).toFixed(1)}`;

  el.ratio3.classList.toggle("active", state.ratio === 3);
  el.ratio2.classList.toggle("active", state.ratio === 2);

  // Render Ladder Rungs
  const rungs = getLadderRungs();
  el.rungStrip.innerHTML = "";
  rungs.forEach((rBpm, idx) => {
    const pill = document.createElement("span");
    pill.className = "rung-pill";
    if (state.ladderEnabled) {
      if (idx === state.ladderRungIdx) pill.classList.add("active");
      else if (idx < state.ladderRungIdx) pill.classList.add("done");
    }
    pill.textContent = `${idx + 1}. ${rBpm} BPM`;
    el.rungStrip.appendChild(pill);
  });

  if (state.ladderEnabled) {
    el.ladderBody.classList.remove("disabled");
    el.ladderStatus.textContent = `Rung ${state.ladderRungIdx + 1}/${rungs.length} · ${effBpm} BPM (Rep ${state.ladderRepInRung}/${state.ladderRepsPerRung})`;
  } else {
    el.ladderBody.classList.add("disabled");
    el.ladderStatus.textContent = "Off — holding steady BPM";
  }

  updateMediaSessionMetadata();
}

// --- Silent WAV Generator for Background Keep-Alive ---
function buildSilentWavUrl() {
  if (silentWavUrl) return silentWavUrl;
  const sampleRate = 8000;
  const numSamples = sampleRate; // 1.0 second of silence
  const buffer = new ArrayBuffer(44 + numSamples * 2);
  const view = new DataView(buffer);
  const writeStr = (off, str) => {
    for (let i = 0; i < str.length; i++) view.setUint8(off + i, str.charCodeAt(i));
  };
  writeStr(0, "RIFF");
  view.setUint32(4, 36 + numSamples * 2, true);
  writeStr(8, "WAVE");
  writeStr(12, "fmt ");
  view.setUint32(16, 16, true);
  view.setUint16(20, 1, true); // PCM
  view.setUint16(22, 1, true); // Mono
  view.setUint32(24, sampleRate, true);
  view.setUint32(28, sampleRate * 2, true);
  view.setUint16(32, 2, true);
  view.setUint16(34, 16, true);
  writeStr(36, "data");
  view.setUint32(40, numSamples * 2, true);
  const blob = new Blob([buffer], { type: "audio/wav" });
  silentWavUrl = URL.createObjectURL(blob);
  return silentWavUrl;
}

function startBackgroundKeepAlive() {
  if (!state.bgAudio) return;
  try {
    if (!el.bgKeepAlive.src) {
      el.bgKeepAlive.src = buildSilentWavUrl();
    }
    el.bgKeepAlive.volume = 0.01;
    const playPromise = el.bgKeepAlive.play();
    if (playPromise && typeof playPromise.catch === "function") {
      playPromise.catch(() => {});
    }
  } catch (e) {}
  updateMediaSessionMetadata();
  if ("mediaSession" in navigator) {
    try {
      navigator.mediaSession.playbackState = "playing";
      navigator.mediaSession.setActionHandler("play", () => {
        if (!isRunning) startEngine(true);
      });
      navigator.mediaSession.setActionHandler("pause", () => {
        if (isRunning) stopEngine(true);
      });
      navigator.mediaSession.setActionHandler("stop", () => {
        if (isRunning) stopEngine(true);
      });
    } catch (e) {}
  }
}

function stopBackgroundKeepAlive() {
  try {
    el.bgKeepAlive.pause();
  } catch (e) {}
  if ("mediaSession" in navigator) {
    try {
      navigator.mediaSession.playbackState = "paused";
    } catch (e) {}
  }
}

function updateMediaSessionMetadata() {
  if (!("mediaSession" in navigator) || typeof MediaMetadata === "undefined") return;
  try {
    const effBpm = getEffectiveBpm();
    navigator.mediaSession.metadata = new MediaMetadata({
      title: `Golf Tempo · ${effBpm} BPM (${state.ratio}:1)`,
      artist: state.ladderEnabled ? "Tempo Ladder Active" : "Steady Tempo Loop",
      album: "Golf Tempo Metronome",
    });
  } catch (e) {}
}

async function acquireWakeLock() {
  if ("wakeLock" in navigator) {
    try {
      wakeLock = await navigator.wakeLock.request("screen");
    } catch (e) {}
  }
}

function releaseWakeLock() {
  if (wakeLock) {
    try { wakeLock.release(); } catch (e) {}
    wakeLock = null;
  }
}

document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible" && isRunning && loopMode) {
    acquireWakeLock();
    if (audioCtx && audioCtx.state === "suspended") {
      audioCtx.resume().catch(() => {});
    }
  }
});

// --- Web Worker Heartbeat (resists background-tab timer throttling) ---
function startClockWorker() {
  stopClockWorker();
  try {
    const workerSrc = `
      let id = null;
      self.onmessage = (e) => {
        if (e.data === "start") {
          clearInterval(id);
          id = setInterval(() => self.postMessage("tick"), 50);
        } else if (e.data === "stop") {
          clearInterval(id);
          id = null;
        }
      };
    `;
    const blob = new Blob([workerSrc], { type: "application/javascript" });
    worker = new Worker(URL.createObjectURL(blob));
    worker.onmessage = () => schedulerTick();
    worker.postMessage("start");
  } catch (e) {
    fallbackInterval = setInterval(() => schedulerTick(), 50);
  }
}

function stopClockWorker() {
  if (worker) {
    try {
      worker.postMessage("stop");
      worker.terminate();
    } catch (e) {}
    worker = null;
  }
  if (fallbackInterval) {
    clearInterval(fallbackInterval);
    fallbackInterval = null;
  }
}

// --- Web Audio Synthesis ---
function initAudio() {
  const AudioCtx = window.AudioContext || window.webkitAudioContext;
  if (!audioCtx || audioCtx.state === "closed") {
    audioCtx = new AudioCtx();
  }
  if (audioCtx.state === "suspended") {
    audioCtx.resume();
  }
  if (!masterGain) {
    masterGain = audioCtx.createGain();
    masterGain.connect(audioCtx.destination);
  }
  masterGain.gain.cancelScheduledValues(audioCtx.currentTime);
  masterGain.gain.setValueAtTime(state.volume, audioCtx.currentTime);
}

function playTone(time, stage) {
  if (!audioCtx || !masterGain || time < audioCtx.currentTime - 0.02) return;
  const gain = audioCtx.createGain();
  gain.connect(masterGain);

  if (state.tone === "woodblock") {
    // Warm marimba/woodblock musical triad (G4 -> B4 -> D5; D4 ready cue)
    const freqs = { ready: 293.66, takeaway: 392.00, top: 493.88, impact: 587.33, rung: 783.99 };
    const freq = freqs[stage];
    const peak = stage === "ready" ? 0.25 : stage === "rung" ? 0.35 : (stage === "impact" ? 1.0 : 0.78);
    const decay = stage === "impact" ? 0.065 : stage === "rung" ? 0.14 : 0.085;

    const filter = audioCtx.createBiquadFilter();
    filter.type = "lowpass";
    filter.frequency.setValueAtTime(2400, time);
    filter.connect(gain);

    const osc1 = audioCtx.createOscillator();
    osc1.type = "sine";
    osc1.frequency.setValueAtTime(freq, time);
    osc1.connect(filter);

    const osc2 = audioCtx.createOscillator();
    osc2.type = "triangle";
    osc2.frequency.setValueAtTime(freq * 2.0, time);
    const overtoneGain = audioCtx.createGain();
    overtoneGain.gain.setValueAtTime(0.15, time);
    osc2.connect(overtoneGain);
    overtoneGain.connect(filter);

    gain.gain.setValueAtTime(0.0001, time);
    gain.gain.linearRampToValueAtTime(peak, time + 0.003);
    gain.gain.exponentialRampToValueAtTime(0.0001, time + decay);

    osc1.start(time);
    osc2.start(time);
    osc1.stop(time + decay + 0.02);
    osc2.stop(time + decay + 0.02);
    activeNodes.push(osc1, osc2);
  } else if (state.tone === "chime") {
    const freqs = { ready: 329.63, takeaway: 440.00, top: 554.37, impact: 659.25, rung: 880.00 };
    const freq = freqs[stage];
    const peak = stage === "ready" ? 0.22 : stage === "rung" ? 0.32 : (stage === "impact" ? 0.95 : 0.72);
    const decay = stage === "impact" ? 0.12 : 0.10;

    const osc = audioCtx.createOscillator();
    osc.type = "sine";
    osc.frequency.setValueAtTime(freq, time);
    osc.connect(gain);

    gain.gain.setValueAtTime(0.0001, time);
    gain.gain.linearRampToValueAtTime(peak, time + 0.005);
    gain.gain.exponentialRampToValueAtTime(0.0001, time + decay);

    osc.start(time);
    osc.stop(time + decay + 0.02);
    activeNodes.push(osc);
  } else {
    // Crisp acoustic metronome click
    const freqs = { ready: 520, takeaway: 780, top: 980, impact: 1240, rung: 1560 };
    const freq = freqs[stage];
    const peak = stage === "ready" ? 0.25 : stage === "rung" ? 0.35 : (stage === "impact" ? 1.0 : 0.76);
    const decay = 0.036;

    const osc = audioCtx.createOscillator();
    osc.type = "sine";
    osc.frequency.setValueAtTime(freq * 1.18, time);
    osc.frequency.exponentialRampToValueAtTime(freq, time + 0.012);
    osc.connect(gain);

    gain.gain.setValueAtTime(0.0001, time);
    gain.gain.linearRampToValueAtTime(peak, time + 0.002);
    gain.gain.exponentialRampToValueAtTime(0.0001, time + decay);

    osc.start(time);
    osc.stop(time + decay + 0.015);
    activeNodes.push(osc);
  }
}

// --- Lookahead Scheduler (Zero-Dropout Live Scrubbing) ---
function schedulerTick() {
  if (!isRunning || !audioCtx) return;
  if (audioCtx.state === "suspended") {
    audioCtx.resume().catch(() => {});
  }

  const now = audioCtx.currentTime;
  const useReady = state.readyCue && state.pauseSec >= 1.0;
  const lookahead = useReady ? 0.65 : 0.20;

  if (!swingScheduled && now + lookahead >= nextSwingTime) {
    const tTakeaway = Math.max(now + (useReady ? 0.55 : 0.05), nextSwingTime);
    const effBpm = getEffectiveBpm();
    const { back, down } = computeTimings(effBpm, state.ratio);
    const tTop = tTakeaway + back;
    const tImpact = tTop + down;

    if (useReady) {
      playTone(tTakeaway - 0.50, "ready");
    }
    playTone(tTakeaway, "takeaway");
    playTone(tTop, "top");
    playTone(tImpact, "impact");

    currentSwing = {
      tTakeaway,
      tTop,
      tImpact,
      bpm: effBpm,
      ratio: state.ratio,
      counted: false,
    };
    swingScheduled = true;

    if (activeNodes.length > 50) {
      activeNodes = activeNodes.slice(-24);
    }
  }

  if (swingScheduled && currentSwing && now >= currentSwing.tImpact + 0.06) {
    if (!currentSwing.counted) {
      currentSwing.counted = true;
      reps += 1;
      el.repCount.textContent = String(reps);
      lastImpactTime = currentSwing.tImpact;

      // Advance Tempo Ladder if enabled
      if (state.ladderEnabled && loopMode) {
        const rungs = getLadderRungs();
        state.ladderRepInRung += 1;
        if (state.ladderRepInRung >= state.ladderRepsPerRung) {
          state.ladderRepInRung = 0;
          if (state.ladderRungIdx + 1 < rungs.length) {
            state.ladderRungIdx += 1;
            playTone(now + 0.22, "rung"); // Subtle rung-advance cue
          } else if (state.ladderLoop) {
            state.ladderRungIdx = 0;
            playTone(now + 0.22, "rung");
          } else {
            refreshMetricsAndLadderUI();
            stopEngine(false);
            el.statusText.textContent = "Ladder Complete";
            return;
          }
        }
        refreshMetricsAndLadderUI();
      }
    }

    if (loopMode) {
      nextSwingTime = lastImpactTime + state.pauseSec;
      swingScheduled = false;
    } else if (now >= currentSwing.tImpact + 0.28) {
      stopEngine(false);
      el.statusText.textContent = "Single Rep Done";
    }
  }
}

// --- Visual Frame Loop ---
function clearHighlights() {
  el.p1.classList.remove("active-1");
  el.p2.classList.remove("active-2");
  el.p3.classList.remove("active-3");
}

function renderFrame() {
  if (!isRunning || !audioCtx) return;
  const now = audioCtx.currentTime;
  clearHighlights();

  if (currentSwing && now >= currentSwing.tTakeaway && now < currentSwing.tImpact + 0.22) {
    const { tTakeaway, tTop, tImpact } = currentSwing;
    const dur = tImpact - tTakeaway;
    if (now < tTop) {
      el.p1.classList.add("active-1");
      el.statusText.textContent = "Backswing";
      el.progressFill.style.width = `${Math.min(100, ((now - tTakeaway) / dur) * 100)}%`;
      el.progressFill.style.backgroundColor = "#3b82f6";
    } else if (now < tImpact) {
      el.p2.classList.add("active-2");
      el.statusText.textContent = "Downswing";
      el.progressFill.style.width = `${Math.min(100, ((now - tTakeaway) / dur) * 100)}%`;
      el.progressFill.style.backgroundColor = "#f59e0b";
    } else {
      el.p3.classList.add("active-3");
      el.statusText.textContent = "Impact";
      el.progressFill.style.width = "100%";
      el.progressFill.style.backgroundColor = "#10b981";
    }
  } else {
    el.progressFill.style.width = "0%";
    const rem = Math.max(0, nextSwingTime - now);
    if (loopMode) {
      el.statusText.textContent = rem > 0.05 ? `Pause (${rem.toFixed(1)}s)` : "Get Ready...";
    } else {
      el.statusText.textContent = "Get Ready...";
    }
  }

  rafId = requestAnimationFrame(renderFrame);
}

// --- Engine Controls ---
function startEngine(loop) {
  stopEngine(false);
  initAudio();
  isRunning = true;
  loopMode = loop;
  swingScheduled = false;
  currentSwing = null;

  if (loop) {
    el.toggleBtn.textContent = "Stop Loop";
    el.toggleBtn.classList.add("running");
    acquireWakeLock();
    startBackgroundKeepAlive();
  }

  const initialDelay = (state.readyCue && state.pauseSec >= 1.0) ? 0.65 : 0.15;
  nextSwingTime = audioCtx.currentTime + initialDelay;
  startClockWorker();
  schedulerTick();
  rafId = requestAnimationFrame(renderFrame);
}

function stopEngine(resetStatus = true) {
  isRunning = false;
  loopMode = false;
  swingScheduled = false;
  stopClockWorker();
  cancelAnimationFrame(rafId);
  releaseWakeLock();
  stopBackgroundKeepAlive();

  if (audioCtx && masterGain && audioCtx.state !== "closed") {
    const now = audioCtx.currentTime;
    try {
      masterGain.gain.cancelScheduledValues(now);
      masterGain.gain.setValueAtTime(masterGain.gain.value, now);
      masterGain.gain.exponentialRampToValueAtTime(0.0001, now + 0.015);
    } catch (e) {}
    activeNodes.forEach((n) => {
      try { n.stop(now + 0.02); } catch (e) {}
    });
  }
  activeNodes = [];
  currentSwing = null;
  clearHighlights();
  el.progressFill.style.width = "0%";
  el.toggleBtn.textContent = "Start Loop";
  el.toggleBtn.classList.remove("running");
  if (resetStatus) el.statusText.textContent = "Idle";
}

// --- Populate Pro Presets & Bind Events ---
PRO_PRESETS.forEach((p) => {
  const opt = document.createElement("option");
  opt.value = p.id;
  opt.textContent = p.label;
  if (p.id === "scheffler") opt.selected = true;
  el.proSelect.appendChild(opt);
});

el.proSelect.addEventListener("change", () => {
  const p = PRO_PRESETS.find((x) => x.id === el.proSelect.value);
  if (p && p.bpm !== null) {
    state.bpm = p.bpm;
    state.ratio = p.ratio;
    refreshMetricsAndLadderUI();
  }
});

function setManualBpm(newBpm) {
  state.bpm = clamp(Math.round(newBpm), 100, 200);
  el.proSelect.value = "custom";
  refreshMetricsAndLadderUI();
}

el.bpmSlider.addEventListener("input", () => setManualBpm(Number(el.bpmSlider.value)));
el.bpmMinus.addEventListener("click", () => setManualBpm(state.bpm - 2));
el.bpmPlus.addEventListener("click", () => setManualBpm(state.bpm + 2));

el.ratio3.addEventListener("click", () => {
  state.ratio = 3;
  el.proSelect.value = "custom";
  refreshMetricsAndLadderUI();
});

el.ratio2.addEventListener("click", () => {
  state.ratio = 2;
  el.proSelect.value = "custom";
  refreshMetricsAndLadderUI();
});

el.toneSelect.addEventListener("change", () => {
  state.tone = el.toneSelect.value;
});

el.pauseSlider.addEventListener("input", () => {
  state.pauseSec = Number(el.pauseSlider.value);
  el.pauseVal.textContent = `${state.pauseSec.toFixed(1)}s`;
  // Dynamically adjust pending wait window if currently pausing between swings
  if (isRunning && loopMode && !swingScheduled && audioCtx && lastImpactTime > 0) {
    nextSwingTime = Math.max(audioCtx.currentTime + 0.25, lastImpactTime + state.pauseSec);
  }
});

el.volSlider.addEventListener("input", () => {
  state.volume = Number(el.volSlider.value);
  el.volVal.textContent = `${Math.round(state.volume * 100)}%`;
  if (audioCtx && masterGain && isRunning) {
    masterGain.gain.setTargetAtTime(state.volume, audioCtx.currentTime, 0.015);
  }
});

el.readyCueCheck.addEventListener("change", () => {
  state.readyCue = el.readyCueCheck.checked;
});

el.bgAudioCheck.addEventListener("change", () => {
  state.bgAudio = el.bgAudioCheck.checked;
  if (isRunning && loopMode) {
    if (state.bgAudio) startBackgroundKeepAlive();
    else stopBackgroundKeepAlive();
  }
});

el.ladderEnable.addEventListener("change", () => {
  state.ladderEnabled = el.ladderEnable.checked;
  state.ladderRungIdx = 0;
  state.ladderRepInRung = 0;
  refreshMetricsAndLadderUI();
});

el.ladderPattern.addEventListener("change", () => {
  state.ladderPattern = el.ladderPattern.value;
  state.ladderRungIdx = 0;
  state.ladderRepInRung = 0;
  refreshMetricsAndLadderUI();
});

el.ladderStep.addEventListener("change", () => {
  state.ladderStep = Number(el.ladderStep.value);
  refreshMetricsAndLadderUI();
});

el.ladderReps.addEventListener("change", () => {
  state.ladderRepsPerRung = Number(el.ladderReps.value);
  state.ladderRepInRung = 0;
  refreshMetricsAndLadderUI();
});

el.ladderLoopCheck.addEventListener("change", () => {
  state.ladderLoop = el.ladderLoopCheck.checked;
});

el.toggleBtn.addEventListener("click", () => {
  if (isRunning && loopMode) stopEngine(true);
  else startEngine(true);
});

el.singleBtn.addEventListener("click", () => {
  startEngine(false);
});

el.resetRepsBtn.addEventListener("click", () => {
  reps = 0;
  el.repCount.textContent = "0";
  state.ladderRungIdx = 0;
  state.ladderRepInRung = 0;
  refreshMetricsAndLadderUI();
});

window.addEventListener("keydown", (e) => {
  if (e.code === "Space" && !["INPUT", "SELECT", "BUTTON"].includes(e.target.tagName)) {
    e.preventDefault();
    if (isRunning && loopMode) stopEngine(true);
    else startEngine(true);
  }
});

refreshMetricsAndLadderUI();
</script>
</body>
</html>
"""

components.html(HTML_APP, height=840, scrolling=False)