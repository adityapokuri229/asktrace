/**
 * GET  /live?ticket=...   a page joins (WebSocket)
 * POST /send              your server sends: { "to": ["user-1"] | "all", "message": {...} }, with "Authorization: Bearer <SEND_KEY>"
 */
import { makeTicket, readTicket } from "./ticket.js";
import demo from "./demo.html";
import client from "./client.js"; // as text: see "rules" in wrangler.jsonc
export { LiveHub } from "./hub.js";

const hub = (env) => env.LIVE.get(env.LIVE.idFromName("main"));

async function sameText(a, b) {
  const hash = async (t) => new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)));
  const [x, y] = await Promise.all([hash(a), hash(b)]);
  return x.reduce((d, v, i) => d | (v ^ y[i]), 0) === 0;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (!env.TICKET_SECRET || !env.SEND_KEY) return new Response("Set TICKET_SECRET and SEND_KEY first (see the README).", { status: 500 });

    if (url.pathname === "/live") {
      if (request.headers.get("Upgrade")?.toLowerCase() !== "websocket") return new Response("Expected a WebSocket", { status: 426 });
      const user = await readTicket(url.searchParams.get("ticket") ?? "", env.TICKET_SECRET);
      if (!user || encodeURIComponent(user).length > 200) return new Response("Forbidden", { status: 403 });
      return hub(env).fetch("https://hub/", { headers: { Upgrade: "websocket", "x-live-user": encodeURIComponent(user) } });
    }

    if (url.pathname === "/send" && request.method === "POST") {
      if (!(await sameText(request.headers.get("Authorization") ?? "", `Bearer ${env.SEND_KEY}`))) return new Response("Forbidden", { status: 403 });
      const { to, message } = await request.json().catch(() => ({}));
      const listed = Array.isArray(to) && to.every((u) => typeof u === "string");
      if ((to !== "all" && !listed) || message === undefined) return new Response('Send { "to": ["id"] or "all", "message": ... }', { status: 400 });
      return Response.json({ sent: await hub(env).send(to, message) });
    }

    // Local try-out only: anyone could get a ticket for anyone here, so DEMO must never be set on a live site.
    if (env.DEMO === "1") {
      if (url.pathname === "/") return new Response(demo, { headers: { "Content-Type": "text/html; charset=utf-8" } });
      if (url.pathname === "/client.js") return new Response(client, { headers: { "Content-Type": "text/javascript; charset=utf-8" } });
      if (url.pathname === "/demo/ticket") return new Response(await makeTicket(url.searchParams.get("user") || "guest", env.TICKET_SECRET));
      if (url.pathname === "/demo/send" && request.method === "POST") {
        const { to, message } = await request.json();
        return Response.json({ sent: await hub(env).send(to, message) });
      }
    }
    return new Response("Not found", { status: 404 });
  },
};
