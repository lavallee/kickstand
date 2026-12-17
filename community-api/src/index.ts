/**
 * Kickstand Hosted Community API (Cloudflare Workers + D1).
 *
 * Routes:
 *   GET  /api/health
 *   GET  /api/auth/github             -> redirect to GitHub OAuth
 *   GET  /api/auth/github/callback    -> exchange code, upsert user, set signed cookie
 *   GET  /api/me                      -> current signed-in contributor
 *   GET  /api/datasets/summary        -> vote counts + active 48h claims (for /datasets/)
 *   POST /api/datasets/:slug/vote     -> toggle upvote on planned dataset
 *   POST /api/datasets/:slug/claim    -> 48h claim lock for spare-credits harvest
 *   POST /api/submissions             -> validate (v1 schema + PII screen) & enqueue
 *   GET  /api/leaderboard             -> public contributor & org karma honor roll
 *   POST /api/review/:id/approve      -> steward/admin approve + award deterministic karma
 */

import { validateV1Payload } from "./v1-validator";

export interface Env {
  DB: D1Database;
  PUBLIC_SITE_URL: string;
  GITHUB_REPO: string;
  GITHUB_CLIENT_ID: string;
  GITHUB_CLIENT_SECRET: string;
  SESSION_SECRET: string;
}

const KARMA_POINTS: Record<string, number> = {
  caveat: 10,
  garden_fix: 15,
  eval_case: 25,
  harvest_batch: 40,
};

function json(data: unknown, status = 200, extraHeaders: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(data, null, 2), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "access-control-allow-origin": "https://kickstand.fyi",
      "access-control-allow-credentials": "true",
      "access-control-allow-headers": "content-type",
      "access-control-allow-methods": "GET,POST,OPTIONS",
      ...extraHeaders,
    },
  });
}

async function hmacSign(secret: string, payload: string): Promise<string> {
  const key = await crypto.subtle.importKey(
    "raw",
    new TextEncoder().encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(payload));
  return btoa(String.fromCharCode(...new Uint8Array(sig))).replace(/=+$/, "");
}

async function getSessionUser(req: Request, env: Env): Promise<any | null> {
  const cookie = req.headers.get("cookie") || "";
  const m = cookie.match(/ks_session=([^;]+)/);
  if (!m) return null;
  const [uid, sig] = m[1].split(".");
  if (!uid || !sig) return null;
  const expected = await hmacSign(env.SESSION_SECRET || "dev-secret", uid);
  if (sig !== expected) return null;
  return env.DB.prepare("SELECT id, handle, display_name, avatar_url, affiliation, role, karma_total FROM users WHERE id = ?")
    .bind(uid)
    .first();
}

export default {
  async fetch(req: Request, env: Env): Promise<Response> {
    if (req.method === "OPTIONS") return json({ ok: true });
    const url = new URL(req.url);
    const path = url.pathname;

    if (path === "/api/health") {
      return json({ ok: true, service: "kickstand-community-api", version: "0.1.0" });
    }

    // 1. GitHub OAuth start
    if (path === "/api/auth/github" && req.method === "GET") {
      const cb = `${url.origin}/api/auth/github/callback`;
      const ghUrl = `https://github.com/login/oauth/authorize?client_id=${encodeURIComponent(env.GITHUB_CLIENT_ID)}&redirect_uri=${encodeURIComponent(cb)}&scope=read:user%20user:email`;
      return Response.redirect(ghUrl, 302);
    }

    // 2. GitHub OAuth callback
    if (path === "/api/auth/github/callback" && req.method === "GET") {
      const code = url.searchParams.get("code");
      if (!code) return json({ error: "Missing OAuth code" }, 400);
      const tokenRes = await fetch("https://github.com/login/oauth/access_token", {
        method: "POST",
        headers: { accept: "application/json", "content-type": "application/json" },
        body: JSON.stringify({
          client_id: env.GITHUB_CLIENT_ID,
          client_secret: env.GITHUB_CLIENT_SECRET,
          code,
        }),
      });
      const tokenData: any = await tokenRes.json();
      if (!tokenData.access_token) return json({ error: "OAuth token exchange failed" }, 401);

      const userRes = await fetch("https://api.github.com/user", {
        headers: {
          authorization: `Bearer ${tokenData.access_token}`,
          "user-agent": "Kickstand-Community/1.0",
        },
      });
      const ghUser: any = await userRes.json();
      const now = new Date().toISOString();
      const existing: any = await env.DB.prepare("SELECT id FROM users WHERE github_id = ?").bind(String(ghUser.id)).first();
      const uid = existing ? existing.id : crypto.randomUUID();
      if (!existing) {
        await env.DB.prepare(
          "INSERT INTO users (id, handle, display_name, github_id, avatar_url, profile_url, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)"
        )
          .bind(uid, ghUser.login, ghUser.name || ghUser.login, String(ghUser.id), ghUser.avatar_url || "", ghUser.html_url || "", now)
          .run();
      }
      const sig = await hmacSign(env.SESSION_SECRET || "dev-secret", uid);
      return new Response(null, {
        status: 302,
        headers: {
          location: `${env.PUBLIC_SITE_URL}/datasets/`,
          "set-cookie": `ks_session=${uid}.${sig}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=2592000`,
        },
      });
    }

    // 3. Current session user
    if (path === "/api/me" && req.method === "GET") {
      const user = await getSessionUser(req, env);
      return json({ user });
    }

    // 4. Public votes + active 48h claims summary
    if (path === "/api/datasets/summary" && req.method === "GET") {
      const now = new Date().toISOString();
      const votes = await env.DB.prepare("SELECT dataset_slug, COUNT(*) AS votes FROM dataset_votes GROUP BY dataset_slug").all();
      const claims = await env.DB.prepare(
        "SELECT c.dataset_slug, u.handle, c.expires_at, c.note FROM dataset_claims c JOIN users u ON u.id = c.user_id WHERE c.expires_at > ?"
      )
        .bind(now)
        .all();
      return json({ votes: votes.results, claims: claims.results });
    }

    // 5. Public leaderboard
    if (path === "/api/leaderboard" && req.method === "GET") {
      const top = await env.DB.prepare(
        "SELECT handle, display_name, avatar_url, affiliation, role, karma_total FROM users WHERE karma_total > 0 ORDER BY karma_total DESC LIMIT 50"
      ).all();
      const orgs = await env.DB.prepare(
        "SELECT affiliation, COUNT(*) AS members, SUM(karma_total) AS total_karma FROM users WHERE affiliation IS NOT NULL AND affiliation != '' GROUP BY affiliation ORDER BY total_karma DESC LIMIT 25"
      ).all();
      return json({ contributors: top.results, organizations: orgs.results });
    }

    // Authenticated endpoints below
    const user = await getSessionUser(req, env);
    if (!user) return json({ error: "Sign in with GitHub to perform this action." }, 401);

    // 6. Toggle upvote on a planned dataset
    const voteMatch = path.match(/^\/api\/datasets\/([a-z0-9-]+)\/vote$/);
    if (voteMatch && req.method === "POST") {
      const slug = voteMatch[1];
      const exists = await env.DB.prepare("SELECT 1 FROM dataset_votes WHERE dataset_slug = ? AND user_id = ?")
        .bind(slug, user.id)
        .first();
      if (exists) {
        await env.DB.prepare("DELETE FROM dataset_votes WHERE dataset_slug = ? AND user_id = ?").bind(slug, user.id).run();
        return json({ slug, voted: false });
      }
      await env.DB.prepare("INSERT INTO dataset_votes (dataset_slug, user_id, created_at) VALUES (?, ?, ?)")
        .bind(slug, user.id, new Date().toISOString())
        .run();
      return json({ slug, voted: true });
    }

    // 7. 48-hour claim lock for spare-credits harvest
    const claimMatch = path.match(/^\/api\/datasets\/([a-z0-9-]+)\/claim$/);
    if (claimMatch && req.method === "POST") {
      const slug = claimMatch[1];
      const now = new Date();
      const body: any = await req.json().catch(() => ({}));
      const active: any = await env.DB.prepare("SELECT user_id, expires_at FROM dataset_claims WHERE dataset_slug = ? AND expires_at > ?")
        .bind(slug, now.toISOString())
        .first();
      if (active && active.user_id !== user.id) {
        return json({ error: "Dataset is currently claimed by another contributor.", expires_at: active.expires_at }, 409);
      }
      const expires = new Date(now.getTime() + 48 * 3600 * 1000).toISOString();
      await env.DB.prepare(
        "INSERT INTO dataset_claims (dataset_slug, user_id, note, claimed_at, expires_at) VALUES (?, ?, ?, ?, ?) ON CONFLICT(dataset_slug) DO UPDATE SET user_id=excluded.user_id, note=excluded.note, claimed_at=excluded.claimed_at, expires_at=excluded.expires_at"
      )
        .bind(slug, user.id, String(body.note || "").slice(0, 200), now.toISOString(), expires)
        .run();
      return json({ slug, claimed_by: user.handle, expires_at: expires });
    }

    // 8. Submit caveat or spare-credits harvest JSON (validated live before saving!)
    if (path === "/api/submissions" && req.method === "POST") {
      const body: any = await req.json().catch(() => null);
      if (!body || !body.dataset_slug || !body.kind || !body.payload) {
        return json({ error: "Required fields: dataset_slug, kind, payload" }, 400);
      }
      const check = validateV1Payload(body.payload);
      if (!check.ok) {
        return json({ error: "Submission failed Kickstand v1 validation", validation: check }, 422);
      }
      const sid = crypto.randomUUID();
      await env.DB.prepare(
        "INSERT INTO submissions (id, user_id, dataset_slug, kind, payload_json, auto_checks_json, status, created_at) VALUES (?, ?, ?, ?, ?, ?, 'pending', ?)"
      )
        .bind(sid, user.id, String(body.dataset_slug), String(body.kind), JSON.stringify(body.payload), JSON.stringify(check), new Date().toISOString())
        .run();
      return json({ id: sid, status: "pending", validation: check }, 201);
    }

    // 9. Steward/Admin approval -> award deterministic karma
    const approveMatch = path.match(/^\/api\/review\/([a-z0-9-]+)\/approve$/);
    if (approveMatch && req.method === "POST") {
      if (user.role !== "steward" && user.role !== "admin") {
        return json({ error: "Steward or admin role required." }, 403);
      }
      const sid = approveMatch[1];
      const sub: any = await env.DB.prepare("SELECT * FROM submissions WHERE id = ? AND status = 'pending'").bind(sid).first();
      if (!sub) return json({ error: "Pending submission not found." }, 404);
      const pts = KARMA_POINTS[sub.kind] || 10;
      const now = new Date().toISOString();
      await env.DB.batch([
        env.DB.prepare("UPDATE submissions SET status = 'approved', reviewer_id = ?, reviewed_at = ? WHERE id = ?").bind(user.id, now, sid),
        env.DB.prepare("INSERT INTO karma_events (id, user_id, submission_id, dataset_slug, reason, points, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)")
          .bind(crypto.randomUUID(), sub.user_id, sid, sub.dataset_slug, sub.kind, pts, now),
        env.DB.prepare("UPDATE users SET karma_total = karma_total + ? WHERE id = ?").bind(pts, sub.user_id),
      ]);
      return json({ id: sid, status: "approved", points_awarded: pts });
    }

    return json({ error: "Not found" }, 404);
  },
};
