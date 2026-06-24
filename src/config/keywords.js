// Add your keyword rules here.
// Each rule: keywords (array of strings to match), response (what to reply).
// Matching is case-insensitive and checks if the message CONTAINS the keyword.

const keywordRules = [
  {
    keywords: ["price", "cost", "how much", "magkano"],
    response:
      "Hi! For pricing, please visit our website or send us your order details and we'll give you a quote. 😊",
  },
  {
    keywords: ["hours", "open", "schedule", "oras"],
    response:
      "We are open Monday to Saturday, 8:00 AM – 6:00 PM. Feel free to message us anytime!",
  },
  {
    keywords: ["location", "address", "where", "saan"],
    response:
      "You can find us at [YOUR ADDRESS HERE]. Drop by anytime during business hours!",
  },
  {
    keywords: ["order", "buy", "purchase", "bili"],
    response:
      "Great! To place an order, please tell us what you need and we'll assist you right away. 🛍️",
  },
  {
    keywords: ["thank", "thanks", "salamat"],
    response: "You're welcome! Happy to help. Don't hesitate to reach out anytime. 😊",
  },
  {
    keywords: ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
    response:
      "Hello! 👋 Welcome to [YOUR PAGE NAME]. How can we help you today?",
  },
];

// Fallback reply when no keyword matches
const fallbackReply =
  "Thanks for your message! Our team will get back to you shortly. For faster assistance, you may also call us at [YOUR PHONE NUMBER]. 📞";

module.exports = { keywordRules, fallbackReply };
