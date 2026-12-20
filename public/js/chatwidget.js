(function () {
  const API_URL = "http://127.0.0.1:8000/chat";

  // --- Styles ---
  const style = document.createElement("style");
  style.textContent = `
    @keyframes wl-pulse {
      0%   { transform: scale(1); box-shadow: 0 0 0 0 rgba(240, 138, 36, .45); }
      70%  { transform: scale(1.05); box-shadow: 0 0 0 16px rgba(240, 138, 36, 0); }
      100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(240, 138, 36, 0); }
    }
    @keyframes wl-spin { to { transform: rotate(360deg); } }
    @keyframes wl-in { from { opacity: 0; transform: translateY(8px); } }
    @keyframes wl-typing { 0%,60%,100% { transform: translateY(0); opacity:.4 } 30% { transform: translateY(-4px); opacity:1 } }

    .wl-chat-btn {
      position: fixed; bottom: 24px; right: 24px; width: 58px; height: 58px;
      border-radius: 50%; border: none; cursor: pointer; z-index: 9999;
      background: linear-gradient(135deg, #f7b538 0%, #e07b1f 100%);
      box-shadow: 0 8px 24px rgba(224, 123, 31, .4);
      animation: wl-pulse 2.8s ease-out infinite;
      transition: transform .2s ease, box-shadow .2s ease;
      display: flex; align-items: center; justify-content: center;
    }
    .wl-chat-btn:hover { transform: scale(1.08); box-shadow: 0 10px 30px rgba(224, 123, 31, .55); }
    .wl-chat-btn svg { width: 26px; height: 26px; fill: #fff; }

    .wl-chat-box {
      position: fixed; bottom: 96px; right: 24px; width: 380px; max-width: calc(100vw - 40px);
      height: 520px; background: #ffffff; border-radius: 16px;
      box-shadow: 0 20px 60px rgba(60, 40, 10, .22), 0 2px 8px rgba(60, 40, 10, .08);
      display: none; flex-direction: column; overflow: hidden; z-index: 9999;
      font-family: 'Poppins', -apple-system, sans-serif;
    }
    .wl-chat-box.open { display: flex; animation: wl-in .25s ease; }

       .wl-chat-head {
      background: linear-gradient(120deg, #ff8000bc 0%, #de6d04 100%);
      color: #fff; padding: 16px 18px;
      display: flex; align-items: center; gap: 12px;
    }

    .wl-avatar {
      width: 36px; height: 36px; border-radius: 50%; flex-shrink: 0;
      background: rgba(255, 255, 255, .2);
      display: flex; align-items: center; justify-content: center;
      border: 1.5px solid rgba(255, 255, 255, .4);
    }
    .wl-avatar svg { width: 18px; height: 18px; fill: #fff; }
    .wl-head-text { display: flex; flex-direction: column; }
    .wl-head-title { font-size: 15px; font-weight: 600; letter-spacing: .2px; }
    .wl-head-sub {
      font-size: 11px; font-weight: 400; opacity: .85;
      display: flex; align-items: center; gap: 5px;
    }
    .wl-head-sub::before {
      content: ""; width: 7px; height: 7px; border-radius: 50%;
      background: #7CFC9B; box-shadow: 0 0 6px #7CFC9B;
    }
    .wl-chat-close {
      margin-left: auto; background: transparent; color: rgba(255,255,255,.9);
      border: none; font-size: 22px; line-height: 1; cursor: pointer;
      padding: 4px 6px; font-family: Arial, sans-serif; font-weight: 300;
      border-radius: 6px; transition: background .15s, color .15s;
    }
    .wl-chat-close:hover { background: rgba(255,255,255,.15); color: #fff; }

    .wl-chat-body {
      flex: 1; overflow-y: auto; padding: 18px 16px;
      background: #faf9f6;
      display: flex; flex-direction: column;
    }
    .wl-chat-body::-webkit-scrollbar { width: 5px; }
    .wl-chat-body::-webkit-scrollbar-track { background: transparent; }
    .wl-chat-body::-webkit-scrollbar-thumb { background: #e0d6c4; border-radius: 3px; }

    .wl-msg {
      margin: 5px 0; padding: 11px 15px; border-radius: 14px; max-width: 82%;
      font-size: 13.5px; line-height: 1.55;
      word-wrap: break-word; animation: wl-in .22s ease;
    }
    .wl-user {
      background: linear-gradient(135deg, #e8891c, #d96f12);
      color: #fff; align-self: flex-end;
      border-bottom-right-radius: 4px;
      box-shadow: 0 2px 6px rgba(217, 111, 18, .25);
      white-space: pre-wrap;
    }
    .wl-bot {
      background: #ffffff; color: #3d3325; align-self: flex-start;
      border: 1px solid #eee5d4; border-bottom-left-radius: 4px;
      box-shadow: 0 1px 3px rgba(60, 40, 10, .05);
      overflow-x: auto;
    }

    /* --- Markdown rendering styles for bot messages --- */
    .wl-bot h1, .wl-bot h2, .wl-bot h3, .wl-bot h4 {
      margin: 0.6em 0 0.3em; line-height: 1.3; color: #2d2617;
    }
    .wl-bot h1 { font-size: 1.15em; }
    .wl-bot h2 { font-size: 1.08em; }
    .wl-bot h3, .wl-bot h4 { font-size: 1em; }
    .wl-bot h1:first-child, .wl-bot h2:first-child, .wl-bot h3:first-child,
    .wl-bot p:first-child { margin-top: 0; }
    .wl-bot p { margin: 0.45em 0; }
    .wl-bot ul, .wl-bot ol { margin: 0.45em 0; padding-left: 1.3em; }
    .wl-bot li { margin: 0.2em 0; }
    .wl-bot strong { color: #d96f12; }
    .wl-bot a { color: #e8891c; }
    .wl-bot hr { border: none; border-top: 1px solid #eee5d4; margin: 0.7em 0; }
    .wl-bot blockquote {
      margin: 0.5em 0; padding: 4px 12px; border-left: 3px solid #e8891c;
      background: #faf6ee; color: #6b5d45;
    }
    .wl-bot code {
      background: #f4efe4; padding: 1px 5px; border-radius: 4px;
      font-size: 0.9em;
    }
    .wl-bot pre {
      background: #2d2617; color: #f5efe0; padding: 10px 12px;
      border-radius: 8px; overflow-x: auto; font-size: 0.85em;
    }
    .wl-bot pre code { background: transparent; padding: 0; }
    .wl-bot table {
      border-collapse: collapse; width: 100%; margin: 0.6em 0;
      font-size: 0.85em;
    }
    .wl-bot th, .wl-bot td {
      border: 1px solid #e8e0d0; padding: 6px 8px;
      text-align: left; vertical-align: top;
    }
    .wl-bot th {
      background: #faf3e3; font-weight: 600; color: #2d2617;
    }
    .wl-bot tr:nth-child(even) { background: #fcfaf5; }

    .wl-typing-dots { display: inline-flex; gap: 4px; padding: 4px 2px; }
    .wl-typing-dots span {
      width: 7px; height: 7px; border-radius: 50%; background: #d96f12;
      animation: wl-typing 1.2s infinite;
    }
    .wl-typing-dots span:nth-child(2) { animation-delay: .15s; }
    .wl-typing-dots span:nth-child(3) { animation-delay: .3s; }

    .wl-chat-foot {
      display: flex; padding: 12px 14px; background: #ffffff;
      border-top: 1px solid #f0ead9; gap: 10px; align-items: center;
    }
    .wl-chat-foot input {
      flex: 1; padding: 12px 18px; border: 1.5px solid #e8e0d0; border-radius: 24px;
      outline: none; font-size: 13.5px; font-family: inherit; background: #faf9f6;
      transition: border-color .2s, background .2s; color: #3d3325;
    }
    .wl-chat-foot input::placeholder { color: #b0a68f; }
    .wl-chat-foot input:focus { border-color: #e8891c; background: #fff; }
    .wl-send-btn {
      width: 42px; height: 42px; border: none; border-radius: 50%;
      cursor: pointer; flex-shrink: 0; display: flex; align-items: center; justify-content: center;
      background: linear-gradient(135deg, #e8891c, #d96f12);
      box-shadow: 0 3px 10px rgba(217, 111, 18, .35);
      transition: transform .15s, box-shadow .15s;
    }
    .wl-send-btn:hover { transform: scale(1.08); }
    .wl-send-btn svg { width: 17px; height: 17px; fill: #fff; margin-left: 2px; }
  `;
  document.head.appendChild(style);

  // --- SVG icons (clean, professional) ---
  const suitcaseIcon = `<svg viewBox="0 0 24 24"><path d="M9 6h6V4a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v2zm-2 0H6a3 3 0 0 0-3 3v9a3 3 0 0 0 3 3h12a3 3 0 0 0 3-3V9a3 3 0 0 0-3-3h-1V4a3 3 0 0 0-3-3h-4a3 3 0 0 0-3 3v2zm2 0V4h6v2H9zm-3 4a1 1 0 0 1 1-1h10a1 1 0 1 1 0 2H7a1 1 0 0 1-1-1z"/></svg>`;
  const compassIcon = `<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm4.5 5.5l-2.6 6.4-6.4 2.6 2.6-6.4 6.4-2.6zM12 13a1 1 0 1 1 0-2 1 1 0 0 1 0 2z"/></svg>`;
  const sendIcon = `<svg viewBox="0 0 24 24"><path d="M3.4 20.6l17.8-8.1a.55.55 0 0 0 0-1L3.4 3.4a.55.55 0 0 0-.77.6L4 20.6l17.8-8.1a.55.55 0 0 0 0-1L3.4 3.4a.55.55 0 0 0-.77.6L4 10.6c.06.3.3.52.6.57l8.6 1.33-8.6 1.33c-.3.05-.54.27-.6.57L2.63 20a.55.55 0 0 0 .77.6z"/></svg>`;

  // --- Elements ---
  const btn = document.createElement("button");
  btn.className = "wl-chat-btn";
  btn.title = "Ask Travel Assistant";
  btn.innerHTML = compassIcon;

  const box = document.createElement("div");
  box.className = "wl-chat-box";
  box.innerHTML = `
    <div class="wl-chat-head">
      <div class="wl-avatar">${suitcaseIcon}</div>
      <div class="wl-head-text">
        <span class="wl-head-title">ExploreEase Trip Planner</span>
        <span class="wl-head-sub">Your personal AI travel companion</span>
      </div>
      <button class="wl-chat-close" title="Close" aria-label="Close chat">&times;</button>
    </div>
    <div class="wl-chat-body"></div>
    <div class="wl-chat-foot">
      <input type="text" placeholder="Ask about your next trip...">
      <button class="wl-send-btn" title="Send">${sendIcon}</button>
    </div>`;
  document.body.append(btn, box);

  const body = box.querySelector(".wl-chat-body");
  const input = box.querySelector("input");
  const send = box.querySelector(".wl-send-btn");
  const closeBtn = box.querySelector(".wl-chat-close");
  const history = [];

  // ✅ Markdown renderer (falls back to plain text if libs missing)
  function renderMarkdown(text) {
    if (window.marked && window.DOMPurify) {
      return DOMPurify.sanitize(marked.parse(text));
    }
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
  }

  function addMsg(text, who) {
    const div = document.createElement("div");
    div.className = "wl-msg " + (who === "user" ? "wl-user" : "wl-bot");
    if (who === "bot") {
      div.innerHTML = renderMarkdown(text);
    } else {
      div.textContent = text; // user input stays plain text (XSS-safe)
    }
    body.appendChild(div);
    body.scrollTop = body.scrollHeight;
  }

  function showTyping() {
    const div = document.createElement("div");
    div.className = "wl-msg wl-bot";
    div.innerHTML = `<span class="wl-typing-dots"><span></span><span></span><span></span></span>`;
    body.appendChild(div);
    body.scrollTop = body.scrollHeight;
    return div;
  }

  async function sendMessage() {
    const text = input.value.trim();
    if (!text) return;
    input.value = "";
    addMsg(text, "user");

    const typing = showTyping();

    try {
      const res = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text, history: history })
      });
      const data = await res.json();
      typing.remove();
      addMsg(data.reply, "bot");
      history.push({ human: text, ai: data.reply });
    } catch (err) {
      typing.remove();
      addMsg("Sorry, the assistant is unavailable right now. Please try again in a moment.", "bot");
    }
  }

  btn.onclick = () => {
    box.classList.toggle("open");
    if (box.classList.contains("open") && !body.children.length) {
      addMsg("Hey there, traveler! 🌍 Tell me where you want to go, your budget, and your travel dates — I'll craft the perfect trip for you!", "bot");
    }
  };

  closeBtn.onclick = () => box.classList.remove("open");

  send.onclick = sendMessage;
  input.addEventListener("keydown", e => { if (e.key === "Enter") sendMessage(); });

  // ===== Hero button opens chat =====
  const heroBtn = document.getElementById("planTripBtn");
  if (heroBtn) {
    heroBtn.onclick = () => {
      if (!box.classList.contains("open")) {
        box.classList.add("open");
        if (!body.children.length) {
          addMsg("Hi! I'm your ExploreEase travel assistant. Tell me where you want to go, your budget, and your travel dates — and I'll plan your perfect trip! ✈️", "bot");
        }
        input.focus();
      }
    };
  }
})();

