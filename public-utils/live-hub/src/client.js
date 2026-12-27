/**
 * The page's side. Keeps one socket open while the page is in view and comes back by itself after a drop.
 *
 *   const stop = listen({ url: "wss://live.example.com/live", getTicket: () => fetch("/my/ticket").then((r) => r.text()), onMessage: console.log });
 */
export function listen({ url, getTicket, onMessage, onState = () => {} }) {
  let socket = null, fails = 0, timer, pinger, stopped = false, opening = false;

  async function open() {
    clearTimeout(timer);
    if (stopped || socket || opening || document.visibilityState !== "visible") return;
    opening = true;
    let ticket;
    try { ticket = await getTicket(); } catch {} finally { opening = false; } // a new pass each time, so an old one never blocks
    if (stopped) return;
    if (!ticket) return again();
    const ws = (socket = new WebSocket(`${url}?ticket=${encodeURIComponent(ticket)}`));
    ws.onopen = () => { fails = 0; pinger = setInterval(() => ws.readyState === 1 && ws.send("ping"), 45_000); onState("open"); };
    ws.onmessage = (e) => {
      if (e.data === "pong") return;
      let message;
      try { message = JSON.parse(e.data); } catch { return; }
      onMessage(message);
    };
    ws.onclose = () => { clearInterval(pinger); socket = null; onState("closed"); again(); };
  }
  // 2 s, 4 s, 8 s ... up to a minute, with some spread so every page does not come back at once.
  function again() {
    if (!stopped) timer = setTimeout(open, Math.min(60_000, 2_000 * 2 ** fails++) * (0.75 + Math.random() / 2));
  }
  const seen = () => { if (document.visibilityState === "visible" && !socket) { fails = 0; open(); } };
  document.addEventListener("visibilitychange", seen);
  open();
  return () => { stopped = true; clearTimeout(timer); document.removeEventListener("visibilitychange", seen); socket?.close(); };
}
