/** A short-lived signed pass that says which user a socket belongs to. Web Crypto only: runs in Workers, Node and Deno. */
const enc = new TextEncoder();
const b64 = (bytes) => btoa(String.fromCharCode(...bytes)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const unb64 = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));

function key(secret, use) {
  if (typeof secret !== "string" || secret.length < 32) throw new Error("The ticket secret must be at least 32 characters.");
  return crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, [use]);
}

/** Make a pass on your own server, after you have checked who the user is. The user id is readable by its holder. */
export async function makeTicket(user, secret, seconds = 3600) {
  const body = b64(enc.encode(JSON.stringify({ u: String(user), x: Math.floor(Date.now() / 1000) + seconds })));
  return `${body}.${b64(new Uint8Array(await crypto.subtle.sign("HMAC", await key(secret, "sign"), enc.encode(body))))}`;
}

/** The user id inside a pass, or null when it is forged, damaged or out of date. */
export async function readTicket(ticket, secret) {
  const k = await key(secret, "verify");
  try {
    const [body, sig, more] = String(ticket).split(".");
    if (!body || !sig || more !== undefined || !(await crypto.subtle.verify("HMAC", k, unb64(sig), enc.encode(body)))) return null;
    const { u, x } = JSON.parse(new TextDecoder().decode(unb64(body)));
    return x > Date.now() / 1000 ? u : null;
  } catch { return null; }
}
