# Facebook Page Chat Automation

Auto-reply bot for your Facebook Page using the Messenger Platform API.

**Features:**
- Welcome message when a user clicks "Get Started"
- Keyword-based auto-replies (price, hours, location, order, etc.)
- Typing indicator + "seen" status before replying
- Easy to customize — add/edit keywords in one file

---

## Setup Guide

### Step 1 — Create a Facebook App

1. Go to [developers.facebook.com](https://developers.facebook.com) and log in.
2. Click **My Apps → Create App**.
3. Choose **Business** type, give it a name, click **Create App**.
4. On the app dashboard, click **Add Product → Messenger → Set Up**.

### Step 2 — Connect your Facebook Page

1. In the Messenger settings, under **Access Tokens**, click **Add or Remove Pages**.
2. Select your Facebook Page and authorize it.
3. Copy the **Page Access Token** — you'll need it in `.env`.

### Step 3 — Install and configure

```bash
# Clone / download this project, then:
npm install

# Copy the example env file
cp .env.example .env
```

Edit `.env`:
```
PAGE_ACCESS_TOKEN=paste_your_page_access_token_here
VERIFY_TOKEN=any_random_string_you_make_up   # e.g. mysecrettoken123
PORT=3000
```

### Step 4 — Run the server

```bash
npm start
```

To expose it to the internet (required for Facebook webhooks), use [ngrok](https://ngrok.com):

```bash
npx ngrok http 3000
```

Copy the `https://xxxx.ngrok.io` URL — you'll need it in the next step.

### Step 5 — Register the Webhook on Facebook

1. In your app's Messenger settings, click **Add Callback URL**.
2. **Callback URL:** `https://your-ngrok-url.ngrok.io/webhook`
3. **Verify Token:** the same value you set in `.env`
4. Click **Verify and Save**.
5. Under **Webhooks**, subscribe to: `messages`, `messaging_postbacks`.

### Step 6 — Enable the "Get Started" button (for welcome message)

Run this once in your terminal (replace `YOUR_PAGE_ACCESS_TOKEN`):

```bash
curl -X POST "https://graph.facebook.com/v19.0/me/messenger_profile" \
  -H "Content-Type: application/json" \
  -d '{"get_started": {"payload": "GET_STARTED"}}' \
  --data-urlencode "access_token=YOUR_PAGE_ACCESS_TOKEN"
```

---

## Customize Keywords

Edit `src/config/keywords.js` to add/change keyword triggers:

```js
{
  keywords: ["price", "cost", "how much"],
  response: "Here is our pricing: ..."
}
```

- Keywords are **case-insensitive** and match if the message **contains** the keyword.
- Put more specific rules at the **top** — the first match wins.

---

## Deploy to Production

For 24/7 uptime, deploy to any Node.js host:
- [Railway](https://railway.app) (free tier available)
- [Render](https://render.com) (free tier available)
- [Heroku](https://heroku.com)
- Any VPS (DigitalOcean, Linode, etc.)

Set the same environment variables (`PAGE_ACCESS_TOKEN`, `VERIFY_TOKEN`, `PORT`) in your hosting platform's dashboard.
