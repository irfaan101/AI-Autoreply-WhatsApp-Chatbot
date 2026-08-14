# ============================================================
# MEGA PROJECT 02 - AUTO-REPLY AI CHATBOT
# ============================================================
# An AI-powered chatbot that analyzes chat history and generates automatic replies using Python and AI.

# Features:
# - Chat history analysis
# - AI-generated responses
# - Mouse and keyboard automation
# - Clipboard copy/paste
# - Automatic message sending

# ============================================================

import time

from whatsapp_reader import open_whatsapp, read_chat
from ai_reply import generate_reply


# ============================================================
# CONFIG
# ============================================================

MY_NAME = "Irfaan Mansoori"


# ============================================================
# NORMALIZE TEXT
# ============================================================

def normalize_text(text):
    if not text:
        return ""

    return " ".join(
        text.strip().lower().split()
    )


# ============================================================
# SEND MESSAGE
# ============================================================

def send_message(page, message):

    try:

        composer = page.locator(
            'div[contenteditable="true"][role="textbox"]'
        ).last

        if composer.count() == 0:

            composer = page.locator(
                'div[contenteditable="true"]'
            ).last

        if composer.count() == 0:

            print("❌ WhatsApp message box not found.")
            return False

        composer.click()

        composer.fill(message)

        time.sleep(0.5)

        composer.press("Enter")

        print("\n✅ Message sent:")
        print(message)

        return True

    except Exception as error:

        print("\n❌ Send error:")
        print(error)

        return False


# ============================================================
# CHECK OUR MESSAGE
# ============================================================

def is_my_message(message):

    if not message:
        return False

    message = message.strip()

    if ":" not in message:
        return False

    sender = message.split(":", 1)[0].strip()

    sender_normalized = normalize_text(sender)
    my_name_normalized = normalize_text(MY_NAME)

    # Full name
    if sender_normalized == my_name_normalized:
        return True

    # Reader kabhi short name "Irfaan" de sakta hai
    if sender_normalized == "irfaan":
        return True

    return False


# ============================================================
# CHECK UNKNOWN SENDER
# ============================================================

def is_unknown_sender(message):

    if not message:
        return False

    return message.strip().lower().startswith("unknown:")


# ============================================================
# START WHATSAPP
# ============================================================

playwright, context, page = open_whatsapp()

print("\nWhatsApp is ready.")
print("Open the friend's chat.")

input("Press ENTER after opening the chat...")


# ============================================================
# INITIAL CHAT READ
# ============================================================

conversation, latest_message = read_chat(
    page,
    show_output=True
)


if not conversation:

    print("\n❌ No messages found.")

    try:
        context.close()
    except Exception:
        pass

    try:
        playwright.stop()
    except Exception:
        pass

    exit()


# ============================================================
# BOT START
# ============================================================

print(
    "\n============================================================"
)

print("AUTO-REPLY BOT STARTED")

print(
    "============================================================"
)

print("\nCurrent latest message:")
print(latest_message)

print("\nThe current message will NOT be replied to.")
print("Waiting for a NEW message...")


# ============================================================
# MESSAGE TRACKING
# ============================================================

last_processed_message = normalize_text(
    latest_message
)

# Last reply sent by our bot.
# This provides an additional protection against
# self-reply loops.
last_sent_reply = ""


# ============================================================
# MONITORING
# ============================================================

try:

    while True:

        # Check every 2 seconds
        time.sleep(2)


        # ----------------------------------------------------
        # READ CHAT
        # ----------------------------------------------------

        conversation, latest_message = read_chat(
            page,
            show_output=False
        )


        if not conversation or not latest_message:
            continue


        current_message = normalize_text(
            latest_message
        )


        # ----------------------------------------------------
        # SAME MESSAGE
        # ----------------------------------------------------

        if current_message == last_processed_message:
            continue


        # ----------------------------------------------------
        # NEW MESSAGE DETECTED
        # ----------------------------------------------------

        print(
            "\n============================================================"
        )

        print("📩 NEW MESSAGE DETECTED")

        print(
            "============================================================"
        )

        print(latest_message)


        # ----------------------------------------------------
        # IGNORE OUR OWN MESSAGE
        # ----------------------------------------------------

        if is_my_message(latest_message):

            print(
                "\nThis message was sent by Irfaan."
            )

            print("No reply needed.")

            # Mark it as processed
            last_processed_message = current_message

            continue


        # ----------------------------------------------------
        # IGNORE UNKNOWN SENDERS
        # ----------------------------------------------------

        if is_unknown_sender(latest_message):

            print(
                "\n⚠️ Sender could not be identified."
            )

            print(
                "Message will NOT be replied to."
            )

            last_processed_message = current_message

            continue


        # ----------------------------------------------------
        # EXTRA SELF-REPLY PROTECTION
        # ----------------------------------------------------

        if last_sent_reply:

            sent_reply_normalized = normalize_text(
                last_sent_reply
            )

            if current_message.endswith(
                ": " + sent_reply_normalized
            ):

                print(
                    "\nThis is the message sent by the bot."
                )

                print("No reply needed.")

                last_processed_message = current_message

                continue


        # ----------------------------------------------------
        # SAVE INCOMING MESSAGE
        # ----------------------------------------------------

        last_processed_message = current_message


        # ----------------------------------------------------
        # GENERATE AI REPLY
        # ----------------------------------------------------

        print("\n🤖 Generating AI reply...")


        try:

            reply = generate_reply(
                conversation,
                latest_message
            )

        except Exception as error:

            print("\n❌ AI error:")
            print(error)

            continue


        # ----------------------------------------------------
        # EMPTY REPLY CHECK
        # ----------------------------------------------------

        if not reply:

            print("\n❌ Empty AI reply.")

            continue


        reply = reply.strip()


        # ----------------------------------------------------
        # PREVENT EMPTY / INVALID REPLY
        # ----------------------------------------------------

        if not reply:

            print("\n❌ Empty AI reply.")

            continue


        # ----------------------------------------------------
        # PREVIEW
        # ----------------------------------------------------

        print("\n--- AI REPLY ---")
        print(reply)


        # ----------------------------------------------------
        # SEND
        # ----------------------------------------------------

        sent = send_message(
            page,
            reply
        )


        # ----------------------------------------------------
        # SAVE LAST SENT REPLY
        # ----------------------------------------------------

        if sent:

            last_sent_reply = reply


# ============================================================
# STOP BOT
# ============================================================

except KeyboardInterrupt:

    print(
        "\n\n🛑 Auto-reply stopped by user."
    )


# ============================================================
# CLOSE
# ============================================================

finally:

    print("\nClosing WhatsApp...")

    try:
        context.close()
    except BaseException:
        pass

    try:
        playwright.stop()
    except BaseException:
        pass

    print("WhatsApp closed.")