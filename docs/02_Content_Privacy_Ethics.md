# T2 — Content inventory, privacy and ethics

**Project:** Personal website (TSIS #01, AI-driven Software Engineering, Fall 2026)
**Author:** Nurtugan Nursetov, 25B031441, KBTU, Information Systems
**Version:** 1.0 — 29 November 2026

---

## 1. Method

Three questions were answered for every piece of content **before** it was
published:

1. **Where does it come from?** (source and owner)
2. **Who may see it?** (public / private / omitted)
3. **What happens if it is wrong or copied?** (risk)

The only content source is `content/content.json`; `tools/build.py` renders it
into `public/`. Nothing is typed directly into the generated HTML, so the
inventory below is exhaustive: if a string is not in this table, it is not on
the site.

## 2. Sources of truth

| Source | What it provided | Verification |
|---|---|---|
| Author's messages in the OpenCode session | Name, student ID, university, major, start year, school, region, interests, plans, contacts | Author wrote each fact himself; nothing was inferred |
| Author's public GitHub repository `nurtugannursitov-sudo/NNA1` | The two Pygame projects (`TSIS3`, `TSIS4`) and their feature lists | Files read through the GitHub API; descriptions mention only features found in the source |
| `TSIS_01_Lesson14.pdf` (course assignment) | Site requirements, forbidden data, submission format | Text extracted to `docs/assignment_raw_text.txt` |
| KBTU public facts | University name, city, programme name | Public institutional information, not personal data |
| AI assistant (OpenCode, DeepSeek V4.1 Flash Free) | Draft wording, structure, translations | Every page read by the author; unverifiable statements deleted (see §7) |

## 3. Content inventory — text

Legend: **KK / RU / EN** = the string exists in all three languages with the
same meaning and structure.

| # | Content block | Where | Languages | Source / owner | Status |
|---|---|---|---|---|---|
| C-01 | Name, initials, brand line "KBTU · Information Systems" | Header, footer, every page | KK / RU / EN | Author | Public |
| C-02 | Home hero: role, short introduction, two calls to action | `/index.html` | KK / RU / EN | Author + AI draft | Public |
| C-03 | Three home cards: Education, Portfolio, About | `/index.html` | KK / RU / EN | Author | Public |
| C-04 | "Now" strip (what the author is doing today) | `/index.html` | KK / RU / EN | Author | Public |
| C-05 | Education timeline: school No. 83 (Aral district, Kyzylorda region) and KBTU (Almaty, 2025 — present) | `/education.html` | KK / RU / EN | Author | Public |
| C-06 | Three project cards with descriptions and technology tags | `/portfolio.html` | KK / RU / EN | Author (own repositories) | Public |
| C-07 | Skills list (HTML, CSS, JavaScript, Git, AI assistance, Python/Pygame) | `/portfolio.html` | KK / RU / EN | Author | Public |
| C-08 | Interests: games, soulslike genre, technology | `/about.html` | KK / RU / EN | Author | Public |
| C-09 | Future plans: driving licence, finish KBTU, IT job, family | `/about.html` | KK / RU / EN | Author | Public |
| C-10 | Contact channels: e-mail, Telegram | `/contact.html`, footer | KK / RU / EN | Author | Public |
| C-11 | Privacy statement (what is published, what is not, no cookies) | `/contact.html` | KK / RU / EN | Author + AI draft | Public |
| C-12 | Navigation, buttons, form-free UI labels, `aria-label`s | All pages | KK / RU / EN | Author + AI draft | Public |
| C-13 | Page titles, meta descriptions, `og:` tags | All pages | KK / RU / EN | Author + AI draft | Public |
| C-14 | Language gateway text ("Choose your language") | `/index.html` | KK / RU / EN | AI draft | Public |
| C-15 | 404 page text | `/404.html` | KK / RU / EN | AI draft | Public |
| C-16 | Person structured data (JSON-LD): name, job title, university, e-mail, Telegram, repository | `/kz/index.html`, `/ru/index.html`, `/en/index.html` | — | Author | Public |

## 4. Content inventory — assets

| # | Asset | Path | Author / owner | Licence | Third-party request at runtime? |
|---|---|---|---|---|---|
| A-01 | Inter 400/500/600, latin + cyrillic + cyrillic-ext | `assets/fonts/inter-*.woff2` | Rasmus Andersson / Google Fonts | SIL Open Font License 1.1 | No — self-hosted |
| A-02 | Cormorant Garamond 600, latin + cyrillic + cyrillic-ext | `assets/fonts/cormorant-600-*.woff2` | Christian Thalmann / Google Fonts | SIL Open Font License 1.1 | No — self-hosted |
| A-03 | Favicon (monogram) | `assets/img/favicon.svg` | Created for this project | MIT (same as repository) | No |
| A-04 | Avatar / hero sigil (monogram) | `assets/img/avatar.svg` | Created for this project | MIT | No — removed when the hero moved to A-08 |
| A-05 | Interface icons (arrows, menu bars) | Inline SVG / text glyphs in HTML | Created for this project | MIT | No |
| A-06 | Stylesheet | `assets/css/style.css`, `assets/css/fonts.css` | Created for this project | MIT | No |
| A-07 | Script | `assets/js/main.js` | Created for this project | MIT | No |
| A-08 | Portrait photograph of the author | `content/portrait.jpg` → `assets/img/portrait.jpg` | The author (own studio photo) | Published with the author's permission, not MIT | No — self-hosted, 138 KB JPEG |

No stock photos, no icon packs, no third-party CSS or JS libraries are used.

## 5. External references

| Link | Where | Why it is safe | `rel` |
|---|---|---|---|
| `mailto:nurtugannursitov@gmail.com` | Contact page, footer | Author's public professional address | — |
| `https://t.me/nurtu9` | Contact page, footer, JSON-LD | Author's public Telegram handle | `me noopener` |
| `https://github.com/nurtugannursitov-sudo/NNA1/tree/main/TSIS3` | Portfolio | Author's own public repository | `noopener` |
| `https://github.com/nurtugannursitov-sudo/NNA1/tree/main/TSIS4` | Portfolio | Author's own public repository | `noopener` |

`tools/check_links.py` rejects any other external host, so a future edit cannot
silently add a tracker or a hot-linked image.

## 6. Personal data classification

| Data | Class | Decision | Reason |
|---|---|---|---|
| Full name | Public | Published in three scripts (Kk/Ru/En) | The site is a professional identity |
| Student ID `25B031441` | Private (URL only) | Used only in the free subdomain, never displayed as text | Required by the assignment naming convention; shown alone it identifies the account, so it is not combined with any other identifier |
| University, major, start year | Public | Published | Core assignment content |
| School number, district, region | Public | Published (no street address) | Education history; the author approved it |
| City (Almaty) | Public | Published as the university location | Not a home address |
| E-mail | Public | Published | Needed to contact the author |
| Telegram handle | Public | Published | Needed to contact the author |
| **Phone number** | **Omitted** | Never published, never committed | Explicitly forbidden by the assignment and by `AGENTS.md`; a phone number enables spam, doxxing and SIM-swap attacks |
| Home address | Omitted | Never requested, never stored | Direct physical-safety risk |
| Grades, GPA, transcripts | Omitted | Not collected | Forbidden by the assignment; also meaningless without context |
| Passport / ID document, birth date | Omitted | Not collected | Identity-theft risk |
| Photographs of the author | Public (author's decision) | One headshot on the home hero, supplied by the author | He asked for it to be added; a formal studio portrait reveals nothing beyond his face, and the file is re-encoded so its EXIF data (device, date, GPS) is dropped |
| Family members, friends, teachers | Omitted | Not mentioned by name | Third parties have not consented |
| Health, religion, ethnicity, politics | Omitted | Not collected | Sensitive data with no purpose on a study site |
| Cookies, analytics, IP logs | Not collected | No cookies, no analytics, no third-party scripts | Privacy statement on the Contact page says so explicitly |

Rule applied: **the site publishes only what a recruiter needs to evaluate the
author and to contact him** — nothing that could be used to impersonate,
locate or harass him.

## 7. Privacy and ethics risk assessment

Scale: likelihood and impact are Low / Medium / High; the residual risk is
after the mitigation was implemented and verified.

| ID | Risk | Example | Likelihood | Impact | Mitigation | Residual |
|---|---|---|---|---|---|---|
| P-01 | Oversharing | Publishing the phone number or home address | Medium | High | Classification in §6; phone pattern check in `check_links.py`; author review | Low |
| P-02 | Accidental leak through metadata | EXIF GPS in a photo, author name in a PDF | Low | High | The one published photo was re-encoded from the original, which drops EXIF (device, date, GPS); no documents are published | Low |
| P-03 | Third-party data without consent | Naming classmates, teachers or family | Low | High | No third party is named anywhere | Low |
| P-04 | Silent tracking | Google Fonts, analytics, embedded video | Medium | Medium | Fonts self-hosted; no `<iframe>`, no external script; link checker rejects unknown hosts | Low |
| P-05 | Copyright | Using a stock photo or an icon pack without a licence | Low | Medium | Only self-created SVG and OFL-licensed fonts; licences listed in §4 | Low |
| P-06 | False claims | Invented courses, grades or achievements | High | High | Course list and achievements were deleted instead of being kept as placeholders; project descriptions were derived from the actual source code | Low |
| P-07 | Bias in generated text | Gendered or exaggerated wording, "genius" claims | Medium | Medium | Author read every page; claims limited to verifiable facts; no superlatives | Low |
| P-08 | Translation drift | One language says something the others do not | Medium | Medium | One JSON source, structural parity enforced by the build, author proofreading | Low |
| P-09 | Account security | Weak password on hosting or GitHub, token in the repository | Medium | High | No secrets in the repo (`.gitignore`, no `.env`), 2FA on GitHub, hosting password stored in a password manager, never in the submission | Medium (deployment pending) |
| P-10 | Impersonation | Someone copies the site and the identity | Low | Medium | Public repository with commit history proves authorship; domain is registered to the author's account | Low |
| P-11 | Contact-form abuse | Spam through a public form | — | — | No form and no server-side code: contact happens in the visitor's own mail client or Telegram | None |
| P-12 | Data removal request | A visitor asks to delete something | Low | Low | Privacy statement names the e-mail address for removal requests | Low |

## 8. Contact without oversharing

- **E-mail** (`mailto:`) — the visitor's own mail client opens; the site never
  sees or stores the message.
- **Telegram** (`https://t.me/nurtu9`) — opens in a new tab with
  `rel="me noopener"`.
- **No contact form** — a form would require a server, storage and a spam
  defence, all out of scope; it would also create a false expectation that
  messages are private.
- **No phone number** — the assignment forbids it, and it is the single most
  abused piece of personal data.

## 9. Ethics of the AI-generated text

| Question | Answer |
|---|---|
| What did the AI write? | First drafts of all page copy, navigation labels, meta descriptions and the three translations. |
| Was it published unchecked? | No. Every page was read by the author in all three languages; facts came from the author, not from the model. |
| Were facts invented? | Once — a plausible course list and an achievements block. Both were **deleted** when the author confirmed he did not want them (see `docs/ai/AI_LOG.md`, E09). |
| Is the text biased? | Reviewed for gendered language, exaggerated claims and cultural assumptions; the copy stays factual and neutral. Kazakh and Russian are written as first-class languages, not as translations of an English "original". |
| Who owns the result? | The author. The code is MIT-licensed; the texts are the author's own. |
| Is the AI disclosed? | Yes — in the README, in `AGENTS.md`, in this document and in the AI-use record required by the assignment. |

## 10. Verification

| Check | Command / method | Result |
|---|---|---|
| Phone number absent | `py -3 tools/check_links.py` (`PHONE_PATTERN`) | 0 matches in 17 pages |
| No visible placeholders | same script (`TODO` scan outside comments) | 0 matches |
| No unexpected external hosts | same script (`ALLOWED_EXTERNAL`) | 0 violations |
| All local assets exist | same script (`href`/`src` resolution) | 0 broken references |
| No cookies or storage beyond the language key | browser DevTools → Application | Only `localStorage["tsis.lang"]` |
| No third-party network requests | browser Performance panel | 1 host (the site itself) |
| Privacy statement present in all languages | browser check of `/kz|ru|en/contact.html` | Present, identical structure |
