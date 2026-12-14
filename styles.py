
CSS = r"""
/* Accenture-inspired palette: deep purple, bright violet, and a magenta accent. */
:root {
    --accenture-ink: #171321;
    --accenture-purple: #a100ff;
    --accenture-violet: #6f2da8;
    --accenture-magenta: #e6007e;
    --accenture-lilac: #f4eaff;
    --accenture-muted: #716b7a;
}

.gradio-container {
    max-width: 1040px !important;
    margin: 0 auto !important;
    padding: 28px 20px 40px !important;
    color: var(--accenture-ink);
    background:
        radial-gradient(ellipse at 8% 0%, rgba(161, 0, 255, .10), transparent 34%),
        radial-gradient(ellipse at 100% 12%, rgba(230, 0, 126, .07), transparent 28%),
        #faf8fc;
    font-family: Inter, "Segoe UI", Arial, sans-serif;
}

.gradio-container h1 {
    color: var(--accenture-ink) !important;
    font-size: clamp(2rem, 5vw, 3rem) !important;
    font-weight: 750 !important;
    letter-spacing: -.045em !important;
}

.gradio-container h1::after {
    content: "";
    display: block;
    width: 64px;
    height: 5px;
    margin-top: 12px;
    border-radius: 99px;
    background: linear-gradient(90deg, var(--accenture-purple), var(--accenture-magenta));
}

.gradio-container p {
    color: var(--accenture-muted) !important;
}

/* Chat panel */
.chatbot {
    min-height: 460px !important;
    border: 1px solid rgba(111, 45, 168, .14) !important;
    border-radius: 22px !important;
    background: rgba(255, 255, 255, .92) !important;
    box-shadow: 0 18px 55px rgba(43, 18, 66, .09) !important;
}

.message {
    border-radius: 18px !important;
    line-height: 1.6 !important;
}

.message.user,
[data-testid="user"] .message {
    background: linear-gradient(135deg, #7615c1, #a100ff) !important;
    color: #fff !important;
    border: 0 !important;
}

.message.bot,
[data-testid="bot"] .message {
    background: #f5effb !important;
    color: #171321 !important;
    border: 1px solid rgba(111, 45, 168, .10) !important;
}

/* Gradio renders message text inside nested Markdown/prose elements, so set
   the color on those descendants too to override the selected theme. */
[data-testid="bot"] .message,
[data-testid="bot"] .message *,
.message.bot,
.message.bot *,
.chatbot .prose,
.chatbot .prose * {
    color: #171321 !important;
}

[data-testid="user"] .message,
[data-testid="user"] .message *,
.message.user,
.message.user * {
    color: #ffffff !important;
}

/* Prompt box and submit controls */
textarea, input[type="text"] {
    border: 1px solid #ded3e8 !important;
    border-radius: 14px !important;
    background: #fff !important;
    color: var(--accenture-ink) !important;
}

textarea:focus, input[type="text"]:focus {
    border-color: var(--accenture-purple) !important;
    box-shadow: 0 0 0 3px rgba(161, 0, 255, .13) !important;
}

button.primary, .gradio-container button[variant="primary"] {
    border: 0 !important;
    border-radius: 13px !important;
    background: linear-gradient(110deg, #7b16c9, var(--accenture-purple) 65%, var(--accenture-magenta)) !important;
    color: white !important;
    font-weight: 650 !important;
    transition: transform .16s ease, filter .16s ease, box-shadow .16s ease;
    box-shadow: 0 7px 18px rgba(125, 22, 201, .22) !important;
}

button.primary:hover, .gradio-container button[variant="primary"]:hover {
    filter: brightness(1.06);
    transform: translateY(-1px);
}

/* Clickable starter questions */
.gradio-container button:not(.primary) {
    border-radius: 12px !important;
    border-color: #e5d9ef !important;
    color: #5d267f !important;
    background: rgba(255, 255, 255, .8) !important;
}

.gradio-container button:not(.primary):hover {
    border-color: var(--accenture-purple) !important;
    background: var(--accenture-lilac) !important;
}

@media (max-width: 640px) {
    .gradio-container { padding: 18px 12px 28px !important; }
    .chatbot { min-height: 55vh !important; border-radius: 16px !important; }
}
"""

JS = r"""
function () {
    // Add a stable hook for optional browser-side styling or behavior.
    document.documentElement.classList.add("accenture-inspired-chat");

    // Mark the chat composer for accessibility and browser inspection.
    const setComposerLabel = () => {
        const box = document.querySelector("textarea");
        if (box && !box.getAttribute("aria-label")) {
            box.setAttribute("aria-label", "Message the digital twin");
        }
    };

    setComposerLabel();
    const observer = new MutationObserver(setComposerLabel);
    observer.observe(document.body, { childList: true, subtree: true });
}
"""
