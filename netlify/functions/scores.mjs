import { getStore } from "@netlify/blobs";

export const config = { path: "/api/scores" };

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store" },
  });

export default async (req) => {
  const store = getStore("escape-hope");
  const top3 = (await store.get("top3", { type: "json" })) || [];

  if (req.method === "GET") return json({ top3 });

  if (req.method === "POST") {
    let data;
    try { data = await req.json(); } catch { return json({ error: "bad json" }, 400); }

    const score = Number(data.score);
    const level = Number(data.level);
    const name = String(data.name || "Knight").replace(/[^\w \-.]/g, "").trim().slice(0, 12) || "Knight";

    // Score is 100 per level; reject impossible values (basic anti-cheat).
    if (!Number.isInteger(score) || !Number.isInteger(level) || level < 0 || level > 100 || score !== level * 100) {
      return json({ error: "invalid score" }, 400);
    }

    if (score > 0) {
      const updated = [...top3, { name, score, level, date: new Date().toISOString() }]
        .sort((a, b) => b.score - a.score)
        .slice(0, 3);
      await store.setJSON("top3", updated);
      return json({ top3: updated });
    }
    return json({ top3 });
  }

  return json({ error: "method not allowed" }, 405);
};
