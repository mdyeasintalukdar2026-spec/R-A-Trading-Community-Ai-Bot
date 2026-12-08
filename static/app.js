let latestSignal = null;

function setBadge(text, stateClass) {
  const badge = document.getElementById("server-badge");
  badge.textContent = text;
  badge.className = "badge";
  if (stateClass) badge.classList.add(stateClass);
}

function renderPosts(posts) {
  const list = document.getElementById("posts-list");
  if (!posts || !posts.length) {
    list.innerHTML = '<li class="muted">No signals posted yet in this session.</li>';
    return;
  }

  list.innerHTML = posts
    .map(
      (p) => `
      <li class="post-item">
        <strong>${p.symbol}</strong> • <strong>${p.direction}</strong> • Confidence: ${p.confidence}%
        <div class="muted">${p.popupStyle} • ${p.status}</div>
      </li>
    `
    )
    .join("");
}

function openSignalModal(signal) {
  document.getElementById("modal-popup-name").textContent = signal.popupStyle;
  document.getElementById("modal-title").textContent = `${signal.symbol} — ${signal.direction} Signal`;
  document.getElementById("modal-body").textContent =
    `Stage: ${signal.activeScanStage} | Confidence: ${signal.confidenceScore}% | Timeframe: ${signal.timeframe}`;
  document.getElementById("signal-modal").classList.remove("hidden");
}

function closeSignalModal() {
  document.getElementById("signal-modal").classList.add("hidden");
}

async function checkHealth() {
  setBadge("CHECKING", "");
  try {
    const res = await fetch("/api/health");
    const data = await res.json();
    if (data.ok) {
      setBadge("ONLINE", "online");
      const activeKeys = Object.entries(data.providers || {})
        .filter(([, v]) => v)
        .map(([k]) => k)
        .join(", ");
      document.getElementById("signal-box").innerHTML =
        `<strong>System Online:</strong> ${data.brand} (${data.mode})<br/>` +
        `<strong>Active Env Providers:</strong> ${activeKeys || "None detected yet"}`;
    } else {
      setBadge("ERROR", "offline");
    }
  } catch (err) {
    setBadge("OFFLINE", "offline");
    document.getElementById("signal-box").textContent =
      "Unable to reach server. Please check Render deployment status.";
  }
}

async function runHighScan() {
  const symbol = document.getElementById("symbol-input").value || "EUR/USD";
  const timeframe = document.getElementById("timeframe-select").value || "1M";
  const box = document.getElementById("signal-box");

  box.textContent = `Running 15-stage scan for ${symbol} (${timeframe})...`;

  try {
    const res = await fetch(
      `/api/scan?symbol=${encodeURIComponent(symbol)}&timeframe=${encodeURIComponent(timeframe)}`
    );
    const data = await res.json();
    latestSignal = data;
    setBadge("ONLINE", "online");

    box.innerHTML = `
      <div><strong>Pair:</strong> ${data.symbol} (${data.timeframe})</div>
      <div><strong>Direction:</strong> ${data.direction} (Mode: ${data.directionMode})</div>
      <div><strong>Confidence Score:</strong> ${data.confidenceScore}%</div>
      <div><strong>Scan Stage:</strong> ${data.activeScanStage}</div>
      <div><strong>Popup Template:</strong> ${data.popupStyle}</div>
      <div class="muted">${data.note}</div>
    `;

    openSignalModal(data);
  } catch (err) {
    setBadge("OFFLINE", "offline");
    box.textContent = "Scan failed. Please try again.";
  }
}

async function postSignal() {
  const symbol = document.getElementById("symbol-input").value || "EUR/USD";
  const payload = latestSignal
    ? {
        symbol: latestSignal.symbol,
        direction: latestSignal.direction,
        confidence: latestSignal.confidenceScore,
        popupStyle: latestSignal.popupStyle,
      }
    : { symbol, direction: "UP", confidence: 82 };

  try {
    const res = await fetch("/api/post", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (data.ok) {
      renderPosts(data.recentPosts);
      closeSignalModal();
    }
  } catch (err) {
    document.getElementById("signal-box").textContent = "Failed to post signal.";
  }
}

document.getElementById("scan-btn").addEventListener("click", runHighScan);
document.getElementById("post-btn").addEventListener("click", postSignal);
document.getElementById("health-btn").addEventListener("click", checkHealth);
document.getElementById("modal-post-btn").addEventListener("click", postSignal);
document.getElementById("modal-dismiss-btn").addEventListener("click", closeSignalModal);
document.getElementById("close-modal-btn").addEventListener("click", closeSignalModal);

checkHealth();
