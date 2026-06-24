const { sendMessage, markSeen, sendTypingOn } = require("../utils/fbApi");
const { keywordRules, fallbackReply } = require("../config/keywords");

function findReply(messageText) {
  const lower = messageText.toLowerCase().trim();
  for (const rule of keywordRules) {
    if (rule.keywords.some((kw) => lower.includes(kw.toLowerCase()))) {
      return rule.response;
    }
  }
  return fallbackReply;
}

async function handleMessage(senderId, messageText) {
  await markSeen(senderId);
  await sendTypingOn(senderId);

  // Small delay so the typing indicator is visible
  await new Promise((r) => setTimeout(r, 800));

  const reply = findReply(messageText);
  await sendMessage(senderId, reply);

  console.log(`[MSG] From ${senderId}: "${messageText}" → replied`);
}

module.exports = { handleMessage };
