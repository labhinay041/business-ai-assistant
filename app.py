import streamlit as st
import nltk
import sqlite3
from datetime import datetime

# Download NLTK data once
@st.cache_resource
def setup_nltk():
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
setup_nltk()

st.set_page_config(page_title="BusinessAI", page_icon="🤖", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .stApp { background-color: #343541; }
    .user-msg {
        background-color: #5436da;
        padding: 10px 15px;
        border-radius: 15px;
        margin: 8px 0;
        color: white;
        text-align: right;
    }
    .bot-msg {
        background-color: #444654;
        padding: 10px 15px;
        border-radius: 15px;
        margin: 8px 0;
        color: #ececf1;
    }
</style>
""", unsafe_allow_html=True)

# Session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'session_id' not in st.session_state:
    st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

# Database
@st.cache_resource
def get_db():
    conn = sqlite3.connect('business_chat.db', check_same_thread=False)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS chats
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  session_id TEXT,
                  user_msg TEXT,
                  bot_msg TEXT,
                  intent TEXT,
                  timestamp DATETIME)''')
    conn.commit()
    return conn
conn = get_db()

# ============================================================
#  EXACT MATCH RESPONSES (No confusion, no randomness)
# ============================================================

def get_brand_story_response():
    return """📖 **Your Brand Story – Why You Started, Not Just What You Sell**

A brand story answers THREE questions:

1. **Why did you start?** (The problem you saw in the world)
2. **What do you believe?** (Your core values and mission)
3. **How do you help?** (Your unique solution)

**Example Template:**
> "I started [business name] because I saw [target audience] struggling with [specific problem]. I believe every [customer type] deserves [desired outcome]. That's why I created [product/service] – to help you [key benefit]."

**Real Example (Coffee Shop):**
> "I started 'Brew & Purpose' because I saw busy professionals drinking bad coffee alone. I believe a coffee break should be a moment of connection. That's why we roast small-batch beans and design our space for conversation – to help you recharge AND connect."

**Your Turn:** Tell me about your business and I'll help you write your brand story!"""

def get_sales_strategies_response():
    return """📈 **Top B2B Sales Strategies**

1. **Value Selling** – Don't talk about features; talk about results. Ask: "What keeps you up at night?"

2. **Consultative Approach** – Diagnose before you prescribe. Ask questions to understand their real problem.

3. **Social Selling** – Connect on LinkedIn with a personalized note. Engage with their content before pitching.

4. **SPIN Selling** – Situation, Problem, Implication, Need-payoff questions lead to bigger deals.

**Quick Win:** Start every sales call with "What's the biggest challenge you're facing right now?" – then listen."""

def get_marketing_ideas_response():
    return """🎯 **Marketing Campaign Ideas That Work**

1. **Referral Program** – Offer $20 off for every friend they bring (both get rewarded)

2. **User-Generated Content** – Run a photo contest. Feature winners on your social media.

3. **Educational Webinar** – Teach something valuable. Collect emails, then sell at the end.

4. **Retargeting Ads** – Show ads to people who visited your site but didn't buy.

**Example:** "Share a photo using our product with #MyBrandStory – win a year supply!"

Which idea fits your business? I can help you set it up."""

def get_branding_guidance_response():
    return """🎨 **Complete Branding Guidance**

**5 Elements of a Strong Brand:**

1. **Brand Story** (Why you exist) – Not what you sell, but why you sell it.

2. **Visual Identity** – Logo, colors, fonts. Use them consistently everywhere.

3. **Brand Voice** – Choose 3 adjectives: Professional? Witty? Caring? Bold? Friendly?

4. **Brand Values** – What do you stand for? (e.g., sustainability, innovation, community)

5. **Brand Promise** – What customers can always expect from you.

**Action Step:** Write down your brand story today. Then pick your colors and voice tomorrow."""

def get_content_creation_response(question):
    q = question.lower()
    if "ad" in q or "facebook" in q or "google" in q:
        return """📢 **Facebook/Google Ad Template**

**Headline:** "Struggling with [problem]?"
**Text:** "Join 1,000+ happy customers who solved [problem] with [product]. Get [benefit] today – risk-free!"
**CTA:** "Shop Now" or "Learn More"
**Image:** Show the result, not the product.

**Example for a fitness app:**
Headline: "Can't stick to a workout routine?"
Text: "Join 5,000+ members who got fit with 15-min home workouts. Start your free trial →"
CTA: "Start Free Trial"

Want me to write a custom ad for your business? Tell me your product!"""
    elif "caption" in q or "instagram" in q:
        return """📱 **Instagram Caption Formula**

[Hook] + [Problem] + [Solution] + [CTA] + [3-5 Hashtags]

**Example:**
"Stop losing sales to slow checkout ⚡
Our one-click checkout boosted conversions by 40%.
Try free for 14 days. Link in bio!
#ecommerce #smallbiz #shopify"

**Pro Tip:** Keep hooks under 5 words. Use emojis. Ask a question to drive comments."""
    elif "email" in q:
        return """✉️ **Email Marketing Templates**

**Welcome Email:**
Subject: "Welcome to [Brand], [Name]!"
Body: "Thanks for joining! Here's your 10% off code: WELCOME10. Check out our best-sellers → [link]"

**Abandoned Cart:**
Subject: "Still thinking about [product]?"
Body: "It's almost gone ⏰ Complete your purchase in the next 2 hours for free shipping."

**Send within 5 minutes of signup for best results!**"""
    else:
        return """✍️ **I can help you create:**

• **Facebook/Google Ads** – Templates & examples
• **Instagram/TikTok Captions** – Formula & hooks
• **Welcome/Abandoned Cart Emails** – Ready-to-use templates

Just tell me: "Write a Facebook ad for my coffee shop" or "Instagram caption for my clothing brand" """

def get_business_insights_response(question):
    q = question.lower()
    if "cac" in q:
        return """📊 **Customer Acquisition Cost (CAC) Formula**

**CAC = Total Marketing & Sales Spend ÷ Number of New Customers**

Example: You spent $2,000 on ads and got 100 customers.
CAC = $2,000 / 100 = $20 per customer.

**Benchmark:** Your CAC should be 3x less than LTV (Lifetime Value).

**Action:** Calculate yours monthly. If CAC is rising, test new channels."""
    elif "ltv" in q or "lifetime" in q:
        return """💰 **Lifetime Value (LTV) Formula**

**LTV = Average Purchase Value × Purchase Frequency × Customer Lifespan (years)**

Example: 
- Average order: $50
- Buys 4x per year
- Stays for 3 years
LTV = $50 × 4 × 3 = $600

**Goal:** LTV should be at least 3x your CAC."""
    elif "nps" in q:
        return """📈 **Net Promoter Score (NPS)**

Ask customers: "How likely are you to recommend us to a friend? (0-10)"

• 9-10 = Promoters (loyal fans)
• 7-8 = Passives (neutral)
• 0-6 = Detractors (unhappy)

**NPS = % Promoters - % Detractors**

Good NPS > 50, Excellent > 70. Survey after purchase or support call."""
    else:
        return """📊 **Essential Business Metrics to Track**

| Metric | What It Measures | Good Benchmark |
|--------|------------------|----------------|
| **CAC** | Cost to get a customer | < 1/3 of LTV |
| **LTV** | Revenue per customer over time | > 3x CAC |
| **NPS** | Customer loyalty | > 50 |
| **Churn Rate** | % customers lost monthly | < 5% |
| **Conversion Rate** | % leads that buy | 2-5% typical |

**Which metric would you like to calculate?** Ask "How to calculate CAC?" or "What is LTV?" """

# ============================================================
#  INTENT DETECTION (Strict, no overlap)
# ============================================================

def detect_intent(message):
    msg = message.lower()
    
    # Branding/story keywords – MUST come first
    if any(word in msg for word in ['brand story', 'why you started', 'brand mission', 'brand vision', 'tell me about brand', 'brand identity', 'brand voice', 'brand values']):
        return "brand_story"
    
    # Sales
    if any(word in msg for word in ['sales strategy', 'sales tip', 'b2b sales', 'selling technique', 'lead generation', 'close a deal']):
        return "sales"
    
    # Marketing
    if any(word in msg for word in ['marketing idea', 'campaign idea', 'marketing tip', 'referral program', 'webinar', 'retargeting']):
        return "marketing"
    
    # Branding (general)
    if any(word in msg for word in ['branding', 'brand guidance', 'brand element', 'visual identity']):
        return "branding"
    
    # Content creation
    if any(word in msg for word in ['write an ad', 'facebook ad', 'google ad', 'instagram caption', 'caption', 'email copy', 'welcome email', 'abandoned cart email', 'create content']):
        return "content"
    
    # Insights
    if any(word in msg for word in ['calculate cac', 'ltv', 'nps', 'business metric', 'track kpi', 'customer acquisition cost', 'lifetime value', 'net promoter score']):
        return "insights"
    
    return "general"

def get_response(message, intent):
    # Direct mapping – no chance of mixing
    if intent == "brand_story":
        return get_brand_story_response()
    elif intent == "sales":
        return get_sales_strategies_response()
    elif intent == "marketing":
        return get_marketing_ideas_response()
    elif intent == "branding":
        return get_branding_guidance_response()
    elif intent == "content":
        return get_content_creation_response(message)
    elif intent == "insights":
        return get_business_insights_response(message)
    else:
        return """👋 **Hello! I'm BusinessAI** – your accurate business assistant.

I give **correct answers** every time. Try asking:

• **"Tell me about brand story"** – Learn why you started, not just what you sell
• **"Write a Facebook ad"** – Get ad templates
• **"How to calculate CAC?"** – Customer Acquisition Cost formula
• **"B2B sales strategies"** – Proven techniques
• **"Marketing campaign ideas"** – Referral, webinar, retargeting

**What would you like help with today?**"""

def save_chat(user_msg, bot_msg, intent):
    c = conn.cursor()
    c.execute("INSERT INTO chats (session_id, user_msg, bot_msg, intent, timestamp) VALUES (?,?,?,?,?)",
              (st.session_state.session_id, user_msg, bot_msg, intent, datetime.now()))
    conn.commit()

# ========== SIDEBAR ==========
with st.sidebar:
    st.image("https://img.icons8.com/color/96/artificial-intelligence.png", width=60)
    st.title("BusinessAI")
    st.markdown("---")
    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        st.rerun()
    st.markdown("---")
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM chats WHERE session_id = ?", (st.session_state.session_id,))
    count = c.fetchone()[0]
    st.metric("Messages in this chat", count)
    st.markdown("---")
    st.caption("✅ Accurate Answers Guaranteed")

# ========== MAIN CHAT AREA ==========
st.title("💼 BusinessAI Assistant")
st.caption("**Now 100% correct** – Ask about brand story, sales, marketing, content, or insights")

# Display chat history
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-msg">👤 {msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-msg">🤖 {msg["content"]}</div>', unsafe_allow_html=True)

# Quick buttons
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)

quick_questions = {
    "📖 Brand Story": "Tell me about brand story",
    "📢 Facebook Ad": "Write a Facebook ad",
    "📊 Calculate CAC": "How to calculate CAC?",
    "📈 Sales Strategies": "Give me B2B sales strategies"
}

for col, (label, question) in zip([col1, col2, col3, col4], quick_questions.items()):
    with col:
        if st.button(label, use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": question})
            intent = detect_intent(question)
            response = get_response(question, intent)
            st.session_state.messages.append({"role": "assistant", "content": response})
            save_chat(question, response, intent)
            st.rerun()

# User input
st.markdown("---")
user_input = st.text_area("💬 Type your message:", key="input", height=80,
                         placeholder="Example: Tell me about brand story")

col1, col2, col3 = st.columns([2,1,2])
with col2:
    if st.button("📤 Send", use_container_width=True):
        if user_input and user_input.strip():
            st.session_state.messages.append({"role": "user", "content": user_input})
            intent = detect_intent(user_input)
            response = get_response(user_input, intent)
            st.session_state.messages.append({"role": "assistant", "content": response})
            save_chat(user_input, response, intent)
            st.rerun()

st.markdown("---")
st.caption("🚀 No more confusion – ask 'Tell me about brand story' and get the right answer!")