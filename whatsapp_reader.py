from playwright.sync_api import sync_playwright
import json
import re


USER_DATA_DIR = "whatsapp_session"


def load_profile():
    with open("profile.json", "r", encoding="utf-8") as file:
        return json.load(file)


def open_whatsapp():

    playwright = sync_playwright().start()

    context = playwright.chromium.launch_persistent_context(
        USER_DATA_DIR,
        headless=False
    )

    page = context.pages[0] if context.pages else context.new_page()

    try:
        page.goto(
            "https://web.whatsapp.com",
            wait_until="domcontentloaded",
            timeout=60000
        )

    except Exception:
        print("⚠️ WhatsApp Web loading is taking longer than expected.")
        print("Browser is still open. Check WhatsApp Web manually.")

    print("WhatsApp Web opened.")
    print("If needed, scan the QR code once.")

    input("Press ENTER after WhatsApp is ready...")

    return playwright, context, page


def clean_message(text):

    lines = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        # Remove timestamps
        if re.fullmatch(
            r"\d{1,2}:\d{2}\s*(am|pm|AM|PM)",
            line
        ):
            continue

        lines.append(line)

    return " ".join(lines).strip()


def get_sender(message):

    try:

        element = message.locator(
            "[data-pre-plain-text]"
        ).first

        if element.count() == 0:
            return "Unknown"

        data = element.get_attribute(
            "data-pre-plain-text"
        )

        if not data:
            return "Unknown"

        # Example:
        # [15:30, 14/08/2026] Irfaan Mansoori:
        match = re.search(
            r"\]\s*(.*?):\s*$",
            data
        )

        if match:
            return match.group(1).strip()

    except Exception:
        pass

    return "Unknown"


def get_message_text(message):

    try:

        text_elements = message.locator(
            "span.selectable-text"
        )

        count = text_elements.count()

        if count > 0:

            parts = []

            for i in range(count):

                text = (
                    text_elements
                    .nth(i)
                    .inner_text()
                    .strip()
                )

                if text:
                    parts.append(text)

            if parts:
                return " ".join(parts).strip()

    except Exception:
        pass

    try:

        return clean_message(
            message.inner_text().strip()
        )

    except Exception:

        return ""


def read_chat(page, show_output=False):

    messages = page.locator(
        '[data-testid="msg-container"]'
    )

    count = messages.count()

    if count == 0:
        return None, None

    start = max(0, count - 10)

    conversation = []

    profile = load_profile()

    my_name = profile.get(
        "name",
        "Irfaan Mansoori"
    )

    for i in range(start, count):

        message = messages.nth(i)

        try:

            sender = get_sender(message)

            text = get_message_text(message)

            if not text:
                continue

            # ------------------------------------------------
            # IMPORTANT
            # Keep the REAL sender name internally.
            # ------------------------------------------------

            if sender.lower() == my_name.lower():

                display_sender = my_name

            else:

                display_sender = sender

            formatted_message = (
                f"{display_sender}: {text}"
            )

            conversation.append(
                formatted_message
            )

        except Exception:

            continue

    if not conversation:
        return None, None

    conversation_text = "\n".join(
        conversation
    )

    latest_message = conversation[-1]

    if show_output:

        print("\n--- RECENT CHAT ---")
        print(conversation_text)

        print("\n--- LATEST MESSAGE ---")
        print(latest_message)

    return conversation_text, latest_message