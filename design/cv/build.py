"""Builds the three CV templates. Edit the content below, then run: python3 build.py"""
import html

CSS = """
@page { size: A4; margin: 13mm 15mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font: 11pt/1.36 Calibri, Carlito, Arial, sans-serif; color: #111; background: #e9ebee; }
.page { width: 210mm; min-height: 297mm; margin: 24px auto; padding: 13mm 15mm; background: #fff; }
h1 { font-size: 22pt; line-height: 1.1; text-align: center; }
.role { text-align: center; font-size: 12pt; font-weight: 700; color: #14385f; margin-top: 2pt; }
.contact { text-align: center; margin-top: 2pt; }
h2 { font-size: 11.5pt; color: #14385f; border-bottom: 0.8pt solid #14385f; margin: 9pt 0 4pt; padding-bottom: 1pt; }
h3 { font-size: 11pt; margin-top: 5pt; }
.meta { font-style: italic; }
ul { padding-left: 13pt; }
li { margin-top: 1.5pt; }
a { color: inherit; text-decoration: none; }
@media print { body { background: none; } .page { width: auto; min-height: 0; margin: 0; padding: 0; } }
@media screen and (max-width: 820px) { .page { width: auto; min-height: 0; margin: 0; padding: 24px 18px; } }
"""

def h(t): return html.escape(t, quote=False)
def p(t, cls=""): return f'<p class="{cls}">{h(t)}</p>' if cls else f"<p>{h(t)}</p>"
def section(title, body): return f"<section><h2>{h(title)}</h2>{body}</section>"
def bullets(items): return "<ul>" + "".join(f"<li>{h(i)}</li>" for i in items) + "</ul>"
def job(title, employer, place, dates, items):
    return f"<h3>{h(title)}, {h(employer)}</h3>" + p(f"{place} | {dates}", "meta") + bullets(items)

NAME, ROLE = "Alex Morgan", "Procurement Manager"
# Square brackets mark sample figures and details. Replace every one with your own.
JOBS = [
  ("Procurement Manager", "[Company A]", "[City]", "Mar 2022 to Present", [
    "Cut direct material spend by [8]% (£[640k] a year) by retendering [12] categories and merging [40] suppliers into [18].",
    "Raised on-time delivery from [81]% to [95]% in [12] months by introducing monthly supplier scorecards and recovery plans.",
    "Reduced sourcing cycle time from [10] to [6] weeks by standardising tender documents and approval steps.",
    "Led a team of [5] buyers; [2] were promoted after a structured coaching and objectives plan."]),
  ("Senior Buyer", "[Company B]", "[City]", "Jun 2018 to Feb 2022", [
    "Protected production during a supply shortage, with [zero] line stoppages, by qualifying [3] second-source suppliers.",
    "Saved £[210k] over [2] years by renegotiating logistics contracts using total cost analysis.",
    "Cut invoice mismatches by [35]% by cleaning supplier master data in [SAP S/4HANA] with Finance."]),
  ("Buyer", "[Company C]", "[City]", "Sep 2015 to May 2018", [
    "Managed [150] purchase orders a month with [98]% accuracy across [60] suppliers.",
    "Shortened supplier onboarding from [20] to [9] days by creating a single checklist and owner."]),
]
SKILLS = [
  "Sourcing: category management, strategic sourcing, tendering (RFQ, RFP), contract negotiation",
  "Suppliers: supplier relationship management, performance scorecards, risk management, audits",
  "Systems: [SAP S/4HANA], [Coupa], Microsoft Excel (Power Query, pivot tables), [Power BI]",
]

def experience(title): return section(title, "".join(job(*j) for j in JOBS))

def page(lang, doc_title, contact, parts):
    body = f'<h1>{h(NAME)}</h1>{p(ROLE, "role")}' + "".join(p(c, "contact") for c in contact) + "".join(parts)
    return (f'<!doctype html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{h(NAME)} - {doc_title}</title>\n'
            f"<style>{CSS}</style>\n</head>\n<body>\n<main class=\"page\">\n{body}\n</main>\n</body>\n</html>\n")

PITCH = ("Procurement manager with [10] years in [manufacturing]. Known for lowering cost without losing supply reliability: "
         "[8]% spend reduction and on-time delivery up to [95]%. Looking for a [Head of Procurement] role in [sector].")

files = {
 "cv-uk": page("en-GB", "CV", ["[Town], [Postcode district] | [+44 7700 900000] | [alex.morgan@example.com] | [linkedin.com/in/alexmorgan]"], [
    section("Profile", p(PITCH)),
    section("Key skills", bullets(SKILLS)),
    experience("Employment history"),
    section("Education and qualifications",
        "<h3>[MCIPS], Chartered Institute of Procurement &amp; Supply</h3>" + p("[2019]", "meta") +
        "<h3>[BSc (Hons) Business Management, 2:1], [University]</h3>" + p("[2012] to [2015]", "meta")),
    section("Additional information", bullets(["Right to work in the UK: [state your status]", "Languages: English (native), [French (intermediate)]"])),
 ]),
 "cv-netherlands": page("en", "CV Netherlands", ["[City], Netherlands | [+31 6 12345678] | [alex.morgan@example.com] | [linkedin.com/in/alexmorgan]",
    "Work permit: [EU citizen / highly skilled migrant] | Available: [1 month notice] | Driving licence: [B]"], [
    section("Profile", p(PITCH)),
    experience("Work experience"),
    section("Education",
        "<h3>[BSc Business Management], [University]</h3>" + p("[City] | [2012] to [2015]", "meta") +
        "<h3>[MCIPS], Chartered Institute of Procurement &amp; Supply</h3>" + p("[2019]", "meta")),
    section("Skills", bullets(SKILLS)),
    section("Languages", bullets(["English: C2 (full professional)", "Dutch: [A2], [currently studying for B1]"])),
 ]),
 "cv-europe": page("en", "CV Europe", ["[City], [Country] | [+00 000 000000] | [alex.morgan@example.com] | [linkedin.com/in/alexmorgan]",
    "Nationality: [optional] | Right to work: [EU/EEA citizen or permit type] | Open to relocation: [countries]"], [
    section("About me", p(PITCH)),
    experience("Work experience"),
    section("Education and training",
        "<h3>[Bachelor of Science, Business Management], [University], [Country]</h3>" + p("[2012] to [2015] | [EQF level 6]", "meta") +
        "<h3>[MCIPS], Chartered Institute of Procurement &amp; Supply</h3>" + p("[2019]", "meta")),
    section("Language skills", bullets(["Mother tongue: [English]",
        "[German]: Listening B2, Reading B2, Speaking B1, Writing B1",
        "[French]: Listening B1, Reading B1, Speaking A2, Writing A2"])),
    section("Digital and professional skills", bullets(SKILLS)),
 ]),
}
for name, doc in files.items():
    if name != "cv-uk":
        doc = doc.replace("£", "€")
    open(name + ".html", "w", encoding="utf-8").write(doc)
