/** One Durable Object that holds every open page's socket, tagged with its user. Sockets hibernate, so quiet ones cost almost nothing. */
import { DurableObject } from "cloudflare:workers";

export class LiveHub extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    // Keep-alive pings are answered without waking the hub.
    this.ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong"));
  }

  /** Called by the Worker once the ticket has been checked. */
  async fetch(request) {
    const user = decodeURIComponent(request.headers.get("x-live-user") ?? "");
    const [client, server] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(server, [user]);
    return new Response(null, { status: 101, webSocket: client });
  }

  /** `to` is a list of user ids, or "all". Returns how many open pages got the message. */
  send(to, message) {
    const sockets = to === "all" ? this.ctx.getWebSockets() : [...new Set(to)].flatMap((u) => this.ctx.getWebSockets(u));
    const text = JSON.stringify(message);
    let sent = 0;
    for (const s of sockets) try { s.send(text); sent++; } catch {} // a page that just closed
    return sent;
  }

  webSocketMessage() {} // pages only listen
  webSocketClose(socket) { try { socket.close(1000); } catch {} }
  webSocketError(socket) { try { socket.close(1011); } catch {} }
}
