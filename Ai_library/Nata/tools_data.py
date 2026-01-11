
# AI Tools Data

# Categories:
# 1. Chat/LLMs
# 2. Image & Video
# 3. Research
# 4. Web Creators
# 5. App Creators
# 6. Automation & Assistants
# 7. Coding
# 8. Copywriting
# 9. Audio & Voice
# 10. Productivity

ai_tools = [
     # 1. Chat/LLMs
    {"name": "ChatGPT", "url": "https://chat.openai.com", "description": "Conversational AI by OpenAI", "category": "Chat & LLMs"},
    {"name": "Claude", "url": "https://claude.ai", "description": "Helpful and harmless AI assistant by Anthropic", "category": "Chat & LLMs"},
    {"name": "Google Gemini", "url": "https://gemini.google.com", "description": "Google's most capable AI model", "category": "Chat & LLMs"},
    {"name": "Microsoft Copilot", "url": "https://copilot.microsoft.com", "description": "AI assistant integrated into Microsoft 365", "category": "Chat & LLMs"},
    {"name": "Perplexity", "url": "https://www.perplexity.ai", "description": "AI-powered answer engine", "category": "Chat & LLMs"},
    {"name": "HuggingChat", "url": "https://huggingface.co/chat", "description": "Open-source chat interface by Hugging Face", "category": "Chat & LLMs"},
    {"name": "Poe", "url": "https://poe.com", "description": "Fast AI chat with multiple bots", "category": "Chat & LLMs"},
    {"name": "Character.ai", "url": "https://beta.character.ai", "description": "Chat with AI characters", "category": "Chat & LLMs"},
    {"name": "Pi", "url": "https://pi.ai", "description": "Personal AI assistant by Inflection", "category": "Chat & LLMs"},
    {"name": "Grok", "url": "https://x.ai", "description": "AI chatbot by xAI", "category": "Chat & LLMs"},

    # 2. Image & Video
    {"name": "Midjourney", "url": "https://www.midjourney.com", "description": "High-quality AI image generation", "category": "Image & Video"},
    {"name": "DALL-E 3", "url": "https://openai.com/dall-e-3", "description": "OpenAI's image generation model", "category": "Image & Video"},
    {"name": "Runway", "url": "https://runwayml.com", "description": "AI video generation and editing", "category": "Image & Video"},
    {"name": "Pika Labs", "url": "https://pika.art", "description": "Text-to-video generation platform", "category": "Image & Video"},
    {"name": "Leonardo.ai", "url": "https://leonardo.ai", "description": "AI art generator for game assets", "category": "Image & Video"},
    {"name": "Stable Diffusion", "url": "https://stability.ai", "description": "Open-source image generation", "category": "Image & Video"},
    {"name": "Canva Magic Media", "url": "https://www.canva.com", "description": "AI image and video tools within Canva", "category": "Image & Video"},
    {"name": "HeyGen", "url": "https://www.heygen.com", "description": "AI video avatar generator", "category": "Image & Video"},
    {"name": "Synthesia", "url": "https://www.synthesia.io", "description": "AI video creation platform", "category": "Image & Video"},
    {"name": "Adobe Firefly", "url": "https://firefly.adobe.com", "description": "Generative AI for creators", "category": "Image & Video"},

    # 3. Research
    {"name": "Consensus", "url": "https://consensus.app", "description": "Search engine for scientific research", "category": "Research"},
    {"name": "Elicit", "url": "https://elicit.com", "description": "AI research assistant", "category": "Research"},
    {"name": "Semantic Scholar", "url": "https://www.semanticscholar.org", "description": "AI-powered research tool", "category": "Research"},
    {"name": "ResearchRabbit", "url": "https://www.researchrabbit.ai", "description": "Literature search and mapping", "category": "Research"},
    {"name": "Scite", "url": "https://scite.ai", "description": "Citation analysis and variety", "category": "Research"},
    {"name": "Scholarcy", "url": "https://www.scholarcy.com", "description": "AI article summarizer", "category": "Research"},
    {"name": "Connected Papers", "url": "https://www.connectedpapers.com", "description": "Visual graph of related papers", "category": "Research"},
    {"name": "Paperpal", "url": "https://paperpal.com", "description": "AI academic writing assistant", "category": "Research"},
    {"name": "Jenni AI", "url": "https://jenni.ai", "description": "AI writing assistant for research", "category": "Research"},
    {"name": "Humata", "url": "https://www.humata.ai", "description": "Chat with your files", "category": "Research"},

    # 4. Web Creators
    {"name": "Framer", "url": "https://www.framer.com", "description": "AI website builder", "category": "Web Creators"},
    {"name": "Wix ADI", "url": "https://www.wix.com", "description": "Artificial Design Intelligence website builder", "category": "Web Creators"},
    {"name": "10Web", "url": "https://10web.io", "description": "AI WordPress website builder", "category": "Web Creators"},
    {"name": "Durable", "url": "https://durable.co", "description": "Build a website in 30 seconds", "category": "Web Creators"},
    {"name": "Mixo", "url": "https://mixo.io", "description": "Launch a startup in seconds", "category": "Web Creators"},
    {"name": "Hocoos", "url": "https://hocoos.com", "description": "AI website builder", "category": "Web Creators"},
    {"name": "TeleportHQ", "url": "https://teleporthq.io", "description": "AI website builder for UI professionals", "category": "Web Creators"},
    {"name": "CodeDesign.ai", "url": "https://codedesign.ai", "description": "AI website builder", "category": "Web Creators"},
    {"name": "Hostinger AI", "url": "https://www.hostinger.com", "description": "AI website builder", "category": "Web Creators"},
    {"name": "Relume", "url": "https://www.relume.io", "description": "AI site map and wireframe generator", "category": "Web Creators"},

    # 5. App Creators
    {"name": "FlutterFlow", "url": "https://flutterflow.io", "description": "Build apps visually with AI", "category": "App Creators"},
    {"name": "Softr", "url": "https://www.softr.io", "description": "Build apps from Airtable data", "category": "App Creators"},
    {"name": "Glide", "url": "https://www.glideapps.com", "description": "No-code app builder", "category": "App Creators"},
    {"name": "Adalo", "url": "https://www.adalo.com", "description": "No-code app builder", "category": "App Creators"},
    {"name": "Bubble", "url": "https://bubble.io", "description": "Full-stack no-code platform", "category": "App Creators"},
    {"name": "AppSheet", "url": "https://about.appsheet.com/home", "description": "Google's no-code app platform", "category": "App Creators"},
    {"name": "Thunkable", "url": "https://thunkable.com", "description": "No-code mobile app builder", "category": "App Creators"},
    {"name": "Bravo Studio", "url": "https://www.bravostudio.app", "description": "Turn Figma into apps", "category": "App Creators"},
    {"name": "Draftbit", "url": "https://draftbit.com", "description": "Visual mobile app builder", "category": "App Creators"},
    {"name": "Uizard", "url": "https://uizard.io", "description": "AI UI design for apps", "category": "App Creators"},

    # 6. Automation & Assistants
    {"name": "Zapier", "url": "https://zapier.com", "description": "Workflow automation", "category": "Automation & Assistants"},
    {"name": "Make", "url": "https://www.make.com", "description": "Visual automation platform", "category": "Automation & Assistants"},
    {"name": "Bardeen", "url": "https://bardeen.ai", "description": "Browser automation", "category": "Automation & Assistants"},
    {"name": "Otter.ai", "url": "https://otter.ai", "description": "AI meeting notes", "category": "Automation & Assistants"},
    {"name": "Fireflies.ai", "url": "https://fireflies.ai", "description": "AI meeting assistant", "category": "Automation & Assistants"},
    {"name": "Air.ai", "url": "https://www.air.ai", "description": "AI conversational sales agent", "category": "Automation & Assistants"},
    {"name": "Bland AI", "url": "https://www.bland.ai", "description": "AI phone calling platform", "category": "Automation & Assistants"},
    {"name": "Vapi", "url": "https://vapi.ai", "description": "Voice AI for developers", "category": "Automation & Assistants"},
    {"name": "Synthflow", "url": "https://synthflow.ai", "description": "No-code voice AI assistants", "category": "Automation & Assistants"},
    {"name": "Retell AI", "url": "https://retellai.com", "description": "Conversational voice AI", "category": "Automation & Assistants"},

    # 7. Coding
    {"name": "GitHub Copilot", "url": "https://github.com/features/copilot", "description": "AI pair programmer", "category": "Coding"},
    {"name": "Tabnine", "url": "https://www.tabnine.com", "description": "AI code assistant", "category": "Coding"},
    {"name": "Cursor", "url": "https://cursor.sh", "description": "AI code editor", "category": "Coding"},
    {"name": "Replit Ghostwriter", "url": "https://replit.com", "description": "AI coding companion", "category": "Coding"},
    {"name": "Amazon CodeWhisperer", "url": "https://aws.amazon.com/codewhisperer", "description": "ML-powered coding companion", "category": "Coding"},
    {"name": "Codeium", "url": "https://codeium.com", "description": "Free AI coding toolkit", "category": "Coding"},
    {"name": "Sourcegraph Cody", "url": "https://sourcegraph.com/cody", "description": "AI coding assistant", "category": "Coding"},
    {"name": "Blackbox", "url": "https://www.useblackbox.io", "description": "AI coding assistant", "category": "Coding"},
    {"name": "Mutable.ai", "url": "https://mutable.ai", "description": "AI software development", "category": "Coding"},
    {"name": "CodiumAI", "url": "https://www.codium.ai", "description": "AI code integrity", "category": "Coding"},

    # 8. Copywriting
    {"name": "Jasper", "url": "https://www.jasper.ai", "description": "AI copywriter", "category": "Copywriting"},
    {"name": "Copy.ai", "url": "https://copy.ai", "description": "AI marketing copy", "category": "Copywriting"},
    {"name": "Writesonic", "url": "https://writesonic.com", "description": "AI writing tool", "category": "Copywriting"},
    {"name": "Rytr", "url": "https://rytr.me", "description": "AI writing assistant", "category": "Copywriting"},
    {"name": "Anyword", "url": "https://anyword.com", "description": "Performance writing AI", "category": "Copywriting"},
    {"name": "Wordtune", "url": "https://www.wordtune.com", "description": "AI rewriting tool", "category": "Copywriting"},
    {"name": "Sudowrite", "url": "https://www.sudowrite.com", "description": "AI for fiction writers", "category": "Copywriting"},
    {"name": "Quillbot", "url": "https://quillbot.com", "description": "AI paraphrasing tool", "category": "Copywriting"},
    {"name": "Grammarly", "url": "https://www.grammarly.com", "description": "AI writing assistance", "category": "Copywriting"},
    {"name": "Hemingway Editor", "url": "https://hemingwayapp.com", "description": "Writing style helper", "category": "Copywriting"},

    # 9. Audio & Voice
    {"name": "ElevenLabs", "url": "https://elevenlabs.io", "description": "Realistic AI voice generator", "category": "Audio & Voice"},
    {"name": "Murf.ai", "url": "https://murf.ai", "description": "AI voice generator", "category": "Audio & Voice"},
    {"name": "Play.ht", "url": "https://play.ht", "description": "AI text to speech", "category": "Audio & Voice"},
    {"name": "Lovo", "url": "https://lovo.ai", "description": "AI voiceover platform", "category": "Audio & Voice"},
    {"name": "Descript", "url": "https://www.descript.com", "description": "Audio/Video editing like text", "category": "Audio & Voice"},
    {"name": "Suno", "url": "https://suno.com", "description": "AI music generation", "category": "Audio & Voice"},
    {"name": "Udio", "url": "https://www.udio.com", "description": "AI music creator", "category": "Audio & Voice"},
    {"name": "Soundraw", "url": "https://soundraw.io", "description": "AI music generator", "category": "Audio & Voice"},
    {"name": "Beatoven.ai", "url": "https://www.beatoven.ai", "description": "Royalty-free AI music", "category": "Audio & Voice"},
    {"name": "Cleanvoice", "url": "https://cleanvoice.ai", "description": "Remove filler sounds", "category": "Audio & Voice"},

    # 10. Productivity
    {"name": "Notion AI", "url": "https://www.notion.so", "description": "Connected workspace", "category": "Productivity"},
    {"name": "Taskade", "url": "https://www.taskade.com", "description": "AI productivity platform", "category": "Productivity"},
    {"name": "ClickUp", "url": "https://clickup.com", "description": "One app to replace them all", "category": "Productivity"},
    {"name": "Monday.com", "url": "https://monday.com", "description": "Work OS", "category": "Productivity"},
    {"name": "Asana", "url": "https://asana.com", "description": "Work management platform", "category": "Productivity"},
    {"name": "Trello", "url": "https://trello.com", "description": "Visual project management", "category": "Productivity"},
    {"name": "Mem", "url": "https://mem.ai", "description": "AI-powered workspace", "category": "Productivity"},
    {"name": "Rewind", "url": "https://www.rewind.ai", "description": "Search engine for your life", "category": "Productivity"},
    {"name": "Superhuman", "url": "https://superhuman.com", "description": "Fastest email experience", "category": "Productivity"},
    {"name": "Gamma", "url": "https://gamma.app", "description": "AI presentation builder", "category": "Productivity"},
]
