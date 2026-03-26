import express from "express";
import { createServer as createViteServer } from "vite";
import { WebSocketServer, WebSocket } from "ws";
import path from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

async function startServer() {
  const app = express();
  const PORT = 3000;

  app.use(express.json());

  // Mock Data State
  let processedCount = 12450;
  let highRoiCount = 42;
  let activeSources = 156;
  let uptimeStart = Date.now();

  const events = [
    {
      id: 1,
      ts: Date.now() - 1000 * 60 * 5,
      type: 'tg_join',
      source: 'telegram_source',
      title: 'Joined "Crypto Alpha Leaks"',
      repo: 'crypto_alpha_leaks',
      path: 'system',
      url: 'https://t.me/crypto_alpha_leaks',
      severity: 0,
      action: 'validated',
      content: 'Successfully joined private channel via invite link. Commencing message history indexing...'
    },
    {
      id: 2,
      ts: Date.now() - 1000 * 60 * 2,
      type: 'secret_leak',
      source: 'telegram_source',
      title: 'AWS Secret Key Found',
      repo: 'dev_ops_chat',
      path: '@dev_user_99',
      url: 'https://t.me/dev_ops_chat/1234',
      severity: 2,
      action: 'pending',
      content: 'Pattern match: AWS_SECRET_ACCESS_KEY=AKIA... [REDACTED]. Found in message: "Hey guys, use this key for the staging environment deployment."'
    }
  ];

  // API Routes
  app.get("/api/dashboard", (req, res) => {
    res.json({
      uptime_seconds: Math.floor((Date.now() - uptimeStart) / 1000),
      active_sources: activeSources,
      queue_size: Math.floor(Math.random() * 5),
      processed: processedCount,
      high_roi: highRoiCount,
      system_load: 12 + Math.random() * 5,
      free_memory_mb: 4096 - Math.random() * 512,
      events_timeline: {
        labels: Array.from({ length: 12 }, (_, i) => `${i * 2}h`),
        data: Array.from({ length: 12 }, () => Math.floor(Math.random() * 100 + 50))
      },
      sources_distribution: {
        labels: ['Channels', 'Groups', 'Private Chats'],
        data: [65, 25, 10]
      }
    });
  });

  app.get("/api/events", (req, res) => {
    const limit = parseInt(req.query.limit as string) || 100;
    res.json(events.slice(0, limit));
  });

  app.post("/api/action", (req, res) => {
    const { id, action } = req.body;
    const event = events.find(e => e.id === id);
    if (event) {
      event.action = action;
      res.json({ success: true, event });
    } else {
      res.status(404).json({ error: "Event not found" });
    }
  });

  // Vite middleware for development
  if (process.env.NODE_ENV !== "production") {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: "spa",
    });
    app.use(vite.middlewares);
  } else {
    const distPath = path.join(process.cwd(), 'dist');
    app.use(express.static(distPath));
    app.get('*', (req, res) => {
      res.sendFile(path.join(distPath, 'index.html'));
    });
  }

  const server = app.listen(PORT, "0.0.0.0", () => {
    console.log(`Server running on http://localhost:${PORT}`);
  });

  // WebSocket Server
  const wss = new WebSocketServer({ server });

  wss.on("connection", (ws) => {
    console.log("Client connected to WebSocket");
    
    // Send a new event every 15 seconds to simulate activity
    const interval = setInterval(() => {
      const isJoin = Math.random() > 0.7;
      const newEvent = {
        id: Date.now(),
        ts: Date.now(),
        type: isJoin ? 'tg_join' : 'info',
        source: 'telegram_source',
        title: isJoin ? `Joined "New Group ${Math.floor(Math.random() * 100)}"` : 'Processed new batch of messages',
        repo: 'telegram_source',
        path: 'system',
        url: 'https://t.me/example',
        severity: 0,
        action: 'pending',
        content: isJoin ? 'Auto-join triggered by keyword match: "crypto", "trading".' : 'Batch processing complete. 45 messages analyzed, 0 findings.'
      };
      
      if (isJoin) activeSources++;
      processedCount += Math.floor(Math.random() * 50);
      
      events.unshift(newEvent);
      ws.send(JSON.stringify(newEvent));
    }, 15000);

    ws.on("close", () => {
      clearInterval(interval);
      console.log("Client disconnected");
    });
  });
}

startServer();
