"""
Application constants.
"""

# Greeting keywords
GREETING_KEYWORDS = [
    'hi', 'hello', 'hey', 'good morning', 'good afternoon', 
    'good evening', 'greetings', 'who are you?', 'what is your name'
]

# Schedule intent keywords
SCHEDULE_KEYWORDS = [
    "schedule", "book", "appointment", "meeting", "call", "session",
    "book a meeting", "schedule a call", "set up a meeting", "arrange",
    "when can we meet", "available time", "calendar", "book time"
]

# Agent intent keywords
AGENT_KEYWORDS = [
    "talk to agent", "speak to agent", "human agent", "live agent",
    "contact agent", "connect me to agent", "agent please", "need agent",
    "talk to human", "speak to human", "human support", "live support",
    "customer support", "help me", "need help", "support team",
    "representative", "talk to someone", "speak to someone", "real person",
    "human help", "live chat", "customer service", "technical support"
]

# Contact intent keywords
CONTACT_KEYWORDS = [
    "contact", "phone", "email", "call", "reach", "get in touch",
    "contact information", "contact details", "phone number", "email address",
    "how to contact", "how can I contact", "reach out", "get hold of", "Connect",
    "get in contact", "contacting", "call me", "email me", "Want to connect",
    "contact you", "contact us", "touch with you", "your phone", "your email",
    "office number", "business phone", "company email", "support email",
    "customer service", "help desk", "contact support"
]

# General service keywords
GENERAL_SERVICE_KEYWORDS = [
    "what services", "list services", "what do you offer", "what do you do",
    "service list", "what can you help", "capabilities", "offerings",
    "what do you provide", "what are your services", "services you offer", 
    "what kind of services", "services available", "service offerings", 
    "what services do you have", "show me services", "tell me about your services",
    "list your services", "show services", "services of yours", "view our services",
    "view services", "view your services", "see services", "see your services",
    "see our services", "explore services", "browse services"
]

# Service category mapping
SERVICE_CATEGORIES = {
    "web development": "Web & App Development",
    "app development": "Web & App Development", 
    "mobile development": "Web & App Development",
    "website development": "Web & App Development",
    "web design": "Web & App Development",
    "mobile app": "Web & App Development",
    
    "ui design": "User Experience Design",
    "ux design": "User Experience Design", 
    "user experience": "User Experience Design",
    "user interface": "User Experience Design",
    "design": "User Experience Design",
    
    "digital marketing": "Strategy & Digital Marketing",
    "marketing": "Strategy & Digital Marketing",
    "strategy": "Strategy & Digital Marketing",
    "social media": "Strategy & Digital Marketing",
    
    "video production": "Video Production & Photography",
    "photography": "Video Production & Photography",
    "video": "Video Production & Photography",
    "content creation": "Video Production & Photography",
    
    "branding": "Branding & Communication",
    "brand identity": "Branding & Communication",
    "logo design": "Branding & Communication",
    "communication": "Branding & Communication",
    
    "seo": "Search Engine Optimization",
    "search engine": "Search Engine Optimization",
    "google ranking": "Search Engine Optimization",
    
    "resource augmentation": "Resource Augmentation",
    "team extension": "Resource Augmentation",
    "staff augmentation": "Resource Augmentation",
    "developers": "Resource Augmentation",
    
    "ai": "AI Solutions",
    "artificial intelligence": "AI Solutions",
    "ai solutions": "AI Solutions",
    "ai development": "AI Solutions",
    "machine learning": "AI Solutions",
    "ml": "AI Solutions",
    "chatbot": "AI Solutions",
    "ai integration": "AI Solutions",
    "ai applications": "AI Solutions",
    "intelligent systems": "AI Solutions",
    "automation": "AI Solutions",
    "ai consulting": "AI Solutions",
    "data science": "AI Solutions",
    "predictive analytics": "AI Solutions",
    "ai strategy": "AI Solutions"
}

# Service list for display
SERVICES_LIST = [
    {
        "name": "🌐 Web & App Development",
        "description": "Custom websites and mobile applications tailored to your needs"
    },
    {
        "name": "🎨 User Experience Design", 
        "description": "Intuitive and engaging user interfaces that delight your customers"
    },
    {
        "name": "📊 Strategy & Digital Marketing",
        "description": "Data-driven marketing strategies to grow your business"
    },
    {
        "name": "🎥 Video Production & Photography",
        "description": "Professional visual content that tells your story"
    },
    {
        "name": "🏷️ Branding & Communication",
        "description": "Complete brand identity and messaging solutions"
    },
    {
        "name": "🔍 Search Engine Optimization",
        "description": "Get found online with our proven SEO strategies"
    },
    {
        "name": "👥 Resource Augmentation",
        "description": "Skilled professionals to extend your team capabilities"
    },
    {
        "name": "🤖 AI Solutions",
        "description": "Innovative AI-driven solutions to enhance your business processes"
    }
]

# Contact information
CONTACT_INFO = {
    "phone": "+880 140 447 4990",
    "phone_link": "tel:+8801404474990",
    "email": "hello@notionhive.com",
    "email_link": "mailto:hello@notionhive.com"
}

# Redis key prefix
REDIS_KEY_PREFIX = "chat_session:"

# Google Calendar
GOOGLE_SCOPES = ['https://www.googleapis.com/auth/calendar']
DEFAULT_MEETING_DURATION_MINUTES = 30
