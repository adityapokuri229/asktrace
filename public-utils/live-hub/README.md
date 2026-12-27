# live-hub

Sends a message to every open page of one user, some users or everyone, the moment it happens. It runs on Cloudflare Workers with one Durable Object. Sockets hibernate, so pages that are just open cost almost nothing.

## Try it

```bash
cp .dev.vars.example .dev.vars
npx wrangler dev
```

Open the address it prints in two tabs, the second with `?user=ben` at the end, and send a message.

## How it fits together

1. Your server knows who is signed in. It makes a short-lived pass: `makeTicket(userId, TICKET_SECRET)` from `src/ticket.js`.
2. The page joins with that pass, using `listen` from `src/client.js`. It comes back by itself after a drop.
3. Your server sends:

```bash
curl -X POST https://your-hub.example/send -H "Authorization: Bearer $SEND_KEY" -d '{"to": ["user-1"], "message": {"title": "Hello"}}'
```

`to` is a list of user ids, or `"all"`. The answer says how many open pages got it.

## Put it live

```bash
npx wrangler secret put TICKET_SECRET
```

```bash
npx wrangler secret put SEND_KEY
```

```bash
npx wrangler deploy
```

## Good to know

- **Never set `DEMO` on a live site.** It lets anyone join as anyone, and exists only for trying it on your computer.
- **Use long random secrets**, at least 32 characters. Nothing works until both are set.
- **Make passes only on your server.** The user id inside one can be read by its holder, so use an id, not an email address.
- **Messages are not stored.** A page that is closed misses them, so keep anything important in your database as well.
- **One hub holds every socket.** That suits small and medium sites. For a very large one, use several hubs, for example one per region or per group of users.
