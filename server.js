require("dotenv").config();

const express = require("express");
const bodyParser = require("body-parser");
const { handleMessage } = require("./src/handlers/messageHandler");
const { handleWelcome } = require("./src/handlers/welcomeHandler");

const app = express();
const PORT = process.env.PORT || 3000;
const VERIFY_TOKEN = process.env.VERIFY_TOKEN;

app.use(bodyParser.json());

// ── Webhook verification (Facebook calls this once when you set up the webhook)
app.get("/webhook", (req, res) => {
  const mode = req.query["hub.mode"];
  const token = req.query["hub.verify_token"];
  const challenge = req.query["hub.challenge"];

  if (mode === "subscribe" && token === VERIFY_TOKEN) {
    console.log("Webhook verified by Facebook.");
    return res.status(200).send(challenge);
  }
  res.sendStatus(403);
});

// ── Receive messages from Facebook
app.post("/webhook", (req, res) => {
  const body = req.body;

  if (body.object !== "page") return res.sendStatus(404);

  // Acknowledge receipt immediately (Facebook requires < 5s response)
  res.status(200).send("EVENT_RECEIVED");

  for (const entry of body.entry || []) {
    for (const event of entry.messaging || []) {
      const senderId = event.sender?.id;
      if (!senderId) continue;

      // Postback = button taps or "Get Started" button
      if (event.postback) {
        const payload = event.postback.payload;
        if (payload === "GET_STARTED") {
          handleWelcome(senderId);
        }
        continue;
      }

      // Regular text message
      if (event.message && !event.message.is_echo) {
        const text = event.message.text;
        if (text) {
          handleMessage(senderId, text);
        }
      }
    }
  }
});

app.get("/", (req, res) => res.send("Facebook Chat Automation is running."));

app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
  console.log(`Webhook URL: http://localhost:${PORT}/webhook`);
});
