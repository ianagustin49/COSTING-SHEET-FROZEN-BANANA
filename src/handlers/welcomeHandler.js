const { sendMessage, markSeen } = require("../utils/fbApi");

const WELCOME_MESSAGE =
  "Hi there! 👋 Welcome to [YOUR PAGE NAME]!\n\n" +
  "We're happy you reached out. Here's how we can help you:\n" +
  "• 💰 Pricing – just type 'price'\n" +
  "• 🕐 Store hours – type 'hours'\n" +
  "• 📍 Location – type 'location'\n" +
  "• 🛍️ Place an order – type 'order'\n\n" +
  "Or just tell us what you need and we'll assist you right away!";

async function handleWelcome(senderId) {
  await markSeen(senderId);
  await sendMessage(senderId, WELCOME_MESSAGE);
  console.log(`[WELCOME] Sent welcome message to ${senderId}`);
}

module.exports = { handleWelcome };
