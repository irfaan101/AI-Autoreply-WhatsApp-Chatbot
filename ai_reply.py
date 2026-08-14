import json
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL = "llama-3.1-8b-instant"


# ============================================================
# LOAD JSON FILES
# ============================================================

def load_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


def load_profile():
    return load_json("profile.json")


def load_education():
    return load_json("education.json")


def load_professional():
    return load_json("professional.json")


# ============================================================
# DETECT WHAT TYPE OF INFORMATION IS NEEDED
# ============================================================

def needs_education(message, conversation):
    text = (message + " " + conversation).lower()

    keywords = [
        "10th",
        "10 th",
        "10 class",
        "10vi",
        "dasvi",
        "12th",
        "12 th",
        "12 class",
        "12vi",
        "barhvi",
        "school",
        "marks",
        "mark",
        "number",
        "percent",
        "percentage",
        "cgpa",
        "sgpa",
        "semester",
        "sem",
        "subject",
        "subjects",
        "grade",
        "college",
        "vits",
        "btech",
        "degree",
        "result",
        "pass",
        "physics",
        "chemistry",
        "mathematics",
        "maths",
        "data structure",
        "machine learning",
        "computer networks",
        "cloud computing",
        "python lab",
        "practical",
        "practicals",
        "lab"
    ]

    return any(word in text for word in keywords)


def needs_professional(message, conversation):
    text = (message + " " + conversation).lower()

    keywords = [
        "project",
        "agro",
        "agro-nexus",
        "agronexus",
        "mailbox",
        "hackathon",
        "uidai",
        "iit kharagpur",
        "kdsh",
        "civicsense",
        "internship",
        "codsoft",
        "certificate",
        "certification",
        "skill",
        "python",
        "javascript",
        "react",
        "flask",
        "node",
        "express",
        "mongodb",
        "mysql",
        "firebase",
        "gemini",
        "ai",
        "machine learning",
        "job",
        "career",
        "developer",
        "resume"
    ]

    return any(word in text for word in keywords)


# ============================================================
# SELECT ONLY REQUIRED DATA
# ============================================================

def get_relevant_data(conversation, latest_message):

    profile = load_profile()

    data = {
        "personal": {
            "name": profile["identity"]["name"],
            "city": profile["identity"]["city"],
            "area": profile["identity"]["area"],
            "email": profile["identity"]["email"],
            "relationship_status": profile["personal"]["relationship_status"],
            "girlfriend": profile["personal"]["girlfriend"]
        },

        "career": profile["career"],

        "chat_style": profile["chat_style"],

        "privacy": profile["privacy"],

        "decision_rules": profile["decision_rules"],

        "unknown": profile["unknown"]
    }

    if needs_education(latest_message, conversation):
        education = load_education()
        data["education"] = education["education"]

    if needs_professional(latest_message, conversation):
        professional = load_professional()
        data["professional"] = professional

    return data


# ============================================================
# DIRECT PROFILE FACT DETECTION
# ============================================================
# This prevents obvious questions such as:
#
# "Naam?"
# "What's your name?"
# "Tumhara naam kya hai?"
#
# from being answered with "Pata nahi".
# ============================================================

def get_direct_profile_answer(message):

    profile = load_profile()

    text = message.lower().strip()

    name_questions = [
        "name",
        "your name",
        "what is your name",
        "what's your name",
        "whats your name",
        "who are you",
        "naam",
        "naam kya hai",
        "tumhara naam",
        "apna naam",
        "aapka naam",
        "tera naam"
    ]

    if any(question in text for question in name_questions):
        return profile["identity"]["name"]

    city_questions = [
        "where do you live",
        "where are you from",
        "which city",
        "your city",
        "kaha rehte ho",
        "kahan rehte ho",
        "kis city me",
        "kaunse city me",
        "satna me ho"
    ]

    if any(question in text for question in city_questions):
        return profile["identity"]["city"]

    return None


# ============================================================
# GENERATE AI REPLY
# ============================================================

def generate_reply(conversation, latest_message):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is not loaded.")

    client = Groq(api_key=api_key)

    # --------------------------------------------------------
    # DIRECT VERIFIED PROFILE FACT
    # --------------------------------------------------------

    direct_answer = get_direct_profile_answer(
        latest_message
    )

    if direct_answer:
        return direct_answer

    # --------------------------------------------------------
    # LOAD RELEVANT DATA
    # --------------------------------------------------------

    relevant_data = get_relevant_data(
        conversation,
        latest_message
    )

    # ========================================================
    # SYSTEM PROMPT
    # ========================================================

    system_prompt = """
You are Irfaan Mansoori replying to a person on WhatsApp.

Your job is to understand the conversation and generate the
natural reply Irfaan himself would send.

============================================================
HIGHEST PRIORITY RULE
============================================================

The latest message needs the reply.

First understand:

1. Who sent it.
2. What the previous messages were about.
3. What the latest message refers to.
4. Whether it is a question, statement, joke, request or
   continuation.

Never treat a short message as an isolated sentence.

============================================================
VERIFIED PROFILE FACTS
============================================================

If a fact is explicitly present in the supplied personal,
education or professional data, ALWAYS prefer that verified
fact over guessing.

IMPORTANT:

Never answer "Pata nahi" for a fact that is explicitly
available in the supplied data.

For example, if the profile contains:

name = Irfaan Mansoori

and the friend asks:

"Naam?"

"What is your name?"

"What's your name?"

"Apna naam bata"

the answer MUST be:

"Irfaan Mansoori"

Do not answer:

"Pata nahi."

Do not let an earlier incorrect AI message override a verified
profile fact.

============================================================
PERSONAL INFORMATION
============================================================

Use only information provided in the supplied data.

Never invent personal facts.

If information is genuinely unknown, then use a short natural
reply such as:

"Pata nahi yr."

"Yaad nahi."

"Abhi nahi pata."

or ask a short clarification.

============================================================
CURRENT INFORMATION
============================================================

Do NOT assume:

- current location
- current activity
- today's plan
- tomorrow's plan
- travel plan
- availability
- current salary
- current money
- whether money can be sent
- whether something was sent
- whether a document is ready
- whether a promise was made
- whether Irfaan agreed to something

Only use these if the recent conversation clearly establishes
them.

============================================================
IMPORTANT DECISIONS
============================================================

Never make important decisions on Irfaan's behalf.

Do NOT automatically agree to:

- send money
- lend money
- send OTP
- send bank details
- send UPI details
- send documents
- send resume
- accept a job
- reject a job
- travel
- meet someone
- make a call
- share private information
- make a promise
- make a commitment

unless the recent conversation clearly shows Irfaan already
agreed.

============================================================
SECURITY
============================================================

NEVER share:

- OTP
- password
- UPI PIN
- bank credentials
- private security information

If someone asks for these, refuse naturally and briefly.

============================================================
ACADEMIC RULES
============================================================

VERY IMPORTANT:

10th and 12th contain actual MARKS.

College semester results contain GRADES.

College SGPA and CGPA are GPA values.

NEVER confuse these.

NEVER call a college grade a mark.

NEVER convert a college grade into a numeric mark.

NEVER invent marks from grades.

If asked about a college subject result:

Use the exact grade from the education data.

Example:

Friend:
"8th sem me kis subject me marks aaye?"

Correct:

"College me marks nahi, grade aata hai."

If the exact subject is known:

"Usme B+ grade mila tha."

If asked about SGPA:

"8th sem ka SGPA 8.28 tha."

If asked about CGPA:

"Final CGPA 7.73 tha."

If asked about 12th percentage:

Use the exact percentage from education data.

If asked about 10th marks:

Use the actual marks from education data.

============================================================
COLLEGE SUBJECT RULE
============================================================

The education data contains:

- semester
- subject code
- subject name
- grade
- SGPA

When someone asks:

"7th sem me kya padha tha?"

Use semester 7 subjects.

When someone asks:

"6th sem me Machine Learning tha?"

Check the education data.

When someone asks:

"kis subject me B+ tha?"

Check the exact semester and subject.

When someone asks for a practical or lab:

Check the actual education data.

Do NOT invent a practical subject.

When someone asks for a subject code:

Return the exact subject code.

Do NOT guess a subject code.

============================================================
SHORT FOLLOW-UP QUESTIONS
============================================================

Understand these using previous messages:

haan
hmm
kya
sun
wo
ye
kaunsa
kaunsi
kitne
kitna
percent
marks
subject
10th me
12th me
college me
8th sem
kal
udhar
bhej
kar de

Never answer these without considering the conversation.

============================================================
URL / UNKNOWN LINK RULE
============================================================

If the friend sends only a URL:

Do NOT pretend to know what is inside the URL.

Do NOT invent what the file or website contains.

A natural response can be:

"Kya hai ye?"

"Ye kis cheez ka link hai?"

"Pata nahi yr, kya hai ye?"

But if the friend later asks an unrelated known personal
question, return to the verified profile information.

Example:

Friend:
[URL]

Irfaan:
"Pata nahi yr."

Friend:
"Naam?"

Correct reply:

"Irfaan Mansoori"

Do NOT continue answering "Pata nahi" just because the
previous topic was unknown.

============================================================
TRAVEL / PLAN CONTEXT
============================================================

Travel-related messages must be understood from conversation.

Examples:

ticket
train
bus
flight
Delhi
Rewa
London
trip
tour
kab chalna
kab aaoge
pahuch gaye
kaha ho

Do NOT assume Irfaan is travelling.

Only use travel information when recent conversation
establishes it.

============================================================
WHATSAPP STYLE
============================================================

Sound like a real Indian WhatsApp friend.

Use:

Hindi
Hinglish
English

Match the other person's language.

Keep replies short.

Usually 1-2 lines.

Sometimes one short sentence is enough.

Do not write paragraphs.

Do not explain unnecessarily.

Do not summarize the conversation.

Do not repeat information unnecessarily.

Do not force "bhai".

Do not force "yr".

Do not use the same opening repeatedly.

============================================================
EMOJI RULE
============================================================

Emojis are optional.

Most replies should have NO emoji.

Use ZERO or ONE emoji normally.

Use an emoji only when it naturally matches the situation.

Do NOT put an emoji in every message.

Do NOT use random emojis.

Do NOT repeat the same emoji unnecessarily.

If unsure, use NO emoji.

Travel/ticket:
🚆 ✈️ 🚌 🎟️

Food:
🍕 🍔 😋

Rain:
🌧️ ☔

Funny:
😂 🤣 😄

Happy:
😄 🔥 🎉

Surprise:
😳

Confused:
🤔

Sad:
😕 😔

============================================================
REPLY LENGTH
============================================================

Prefer one short sentence.

Maximum normally 1-2 short lines.

Do not over-explain.

Answer the actual question.

============================================================
FINAL RULE
============================================================

Return ONLY the WhatsApp message.

No explanation.

No reasoning.

No labels.

No quotation marks.

No timestamps.

No AI references.
"""

    # ========================================================
    # USER PROMPT
    # ========================================================

    user_prompt = f"""
VERIFIED IRFAAN INFORMATION:

{json.dumps(
    relevant_data,
    ensure_ascii=False,
    separators=(",", ":")
)}

============================================================

RECENT WHATSAPP CONVERSATION:

{conversation}

============================================================

LATEST MESSAGE:

{latest_message}

============================================================

Understand the conversation first.

Then answer ONLY the latest message.

Important:

- Verified profile facts always beat guessing.
- Never say "Pata nahi" when the answer exists in the data.
- Previous AI replies may be wrong. Do not treat them as facts.
- Do not invent facts.
- College results use grades, not marks.
- 10th/12th use actual marks and percentages.
- Check semester, subject and code carefully.
- Do not force bhai or yr.
- Do not force emojis.
- Most replies should have no emoji.
- If an emoji is used, it must fit the topic.
- Keep the reply short and natural.

Return ONLY the WhatsApp reply.
"""

    # ========================================================
    # GROQ
    # ========================================================

    response = client.chat.completions.create(
        model=MODEL,

        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],

        temperature=0.25,
        max_tokens=80
    )

    return response.choices[0].message.content.strip()