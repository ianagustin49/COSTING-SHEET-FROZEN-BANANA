const axios = require("axios");

const PAGE_ACCESS_TOKEN = process.env.PAGE_ACCESS_TOKEN;
const API_URL = "https://graph.facebook.com/v19.0/me/messages";

async function sendMessage(recipientId, text) {
  try {
    await axios.post(
      API_URL,
      {
        recipient: { id: recipientId },
        message: { text },
        messaging_type: "RESPONSE",
      },
      {
        params: { access_token: PAGE_ACCESS_TOKEN },
      }
    );
  } catch (err) {
    const errorData = err.response?.data || err.message;
    console.error("Failed to send message:", JSON.stringify(errorData));
  }
}

// Mark the message as "seen" so the user knows you received it
async function markSeen(recipientId) {
  try {
    await axios.post(
      API_URL,
      {
        recipient: { id: recipientId },
        sender_action: "mark_seen",
      },
      {
        params: { access_token: PAGE_ACCESS_TOKEN },
      }
    );
  } catch (err) {
    // Non-critical — silently ignore
  }
}

// Show typing indicator before sending the reply
async function sendTypingOn(recipientId) {
  try {
    await axios.post(
      API_URL,
      {
        recipient: { id: recipientId },
        sender_action: "typing_on",
      },
      {
        params: { access_token: PAGE_ACCESS_TOKEN },
      }
    );
  } catch (err) {
    // Non-critical — silently ignore
  }
}

module.exports = { sendMessage, markSeen, sendTypingOn };
