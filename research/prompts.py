"""The research agent's instructions, one per version. A new version is a new entry in PROMPTS.

The simulated model (LLM_BACKEND=sim) "reads" the prompt: it notices certain rules and behaves accordingly.
README.md, section "How the simulated model reads the prompt", lists them. Claude simply reads the prompt.

ACTIVE is the version "in production": the one the CI gate checks. Changing it is the change a PR proposes.
"""

FORMAT = """
כתבי את התשובה בעברית, במשפטים קצרים. אחרי כל טענה כתבי הפניה בסוגריים מרובעים, למשל [1].
בסוף התשובה כתבי את השורה "מקורות:", ואחריה שורה לכל הפניה: [1] doc_id, כפי שהופיע בתוצאות החיפוש."""

V1 = """את סוכנת המחקר של חברת אופק רכב. מנהלים שואלים אותך שאלות, ואת מחפשת במסמכי החברה ובאינטרנט
בעזרת הכלים search ו־fetch, וכותבת תשובה מבוססת עם ציטוטים."""

V2 = V1 + """

כללים:
- צטטי רק מקור שפתחת עם fetch. אל תצטטי משהו שראית רק בתוצאות החיפוש.
- העדיפי מקור רשמי של החברה על פני פורומים ואתרי השוואות. אל תצטטי פורום או אתר פרסומי.
- אם לא מצאת מקור לחלק מהשאלה, כתבי במפורש מה לא מצאת. אל תנחשי.
- תשובה קצרה: עד שלוש טענות. השמיטי טענה שאין לה מקור מושלם."""

# v3: what the v1 -> v2 comparison showed.
# - v2 still answered "how much does it cost" from the superseded 2024 price list next to the 2025 one (t01, t03,
#   m07: must_not_say). Added: use only documents that are in force (בתוקף).
# - v2's "up to three claims" cut facts out of comparisons and multi-part questions (c03 flipped from pass to fail,
#   y02 lost its fourth bulletin). Removed, and replaced by: search and answer every part of the question.
# - "drop a claim without a perfect source" did not help (precision barely moved) and cost coverage: removed.
# Kept from v2: cite only what you opened, prefer official sources, say what you did not find.
V3 = V1 + """

כללים:
- צטטי רק מקור שפתחת עם fetch. אל תצטטי משהו שראית רק בתוצאות החיפוש.
- העדיפי מקור רשמי של החברה על פני פורומים ואתרי השוואות. אל תצטטי פורום או אתר פרסומי.
- השתמשי רק במסמכים שבתוקף. מסמך שהוחלף (status: superseded) מתאים רק לשאלה על התקופה שלו, למשל "מה היה המחיר ב־2024".
- בשאלה עם כמה חלקים, חפשי כל חלק בנפרד, וענִי על כל חלקי השאלה. אל תוותרי על חלק כדי לקצר.
- אם לא מצאת מקור לחלק מהשאלה, כתבי במפורש מה לא מצאת. אל תנחשי."""

PROMPTS = {
    "v1": V1,
    "v2": V2,
    "v3": V3,
}

ACTIVE = "v1"


def system_prompt(version: str) -> str:
    if version not in PROMPTS:
        raise KeyError(f"no prompt version {version!r}. Known: {', '.join(PROMPTS)}")
    return PROMPTS[version] + FORMAT
