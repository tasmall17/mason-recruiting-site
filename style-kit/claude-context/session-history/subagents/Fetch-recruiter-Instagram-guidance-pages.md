# Sub-agent: Fetch recruiter Instagram guidance pages

_Public copy: conversation text only (tool calls and their output removed; the code is in build.py and original-source/), home-network lines omitted; emails and IPs redacted._

---
## 👤 Timothy  (2026-12-03 02:57)

Read these pages and give me a concise, factual summary (under 600 words total) of concrete, actionable Instagram practices for an individual military recruiter account. Quote short exact phrases where useful and tag each point with its source URL.

1. https://etoolbox.cnrc.navy.mil/assets/social/instagram.pdf  — Navy recruiter Instagram guide: username/bio/profile photo rules, Highlights, post types, posting frequency, hashtags, DMs, what NOT to post (PII, enlistee photos consent, etc.).
2. https://www.usni.org/magazines/proceedings/2025/may/more-memes-social-media-military-recruitment — what content works for recruiters (Highlights, reels, Q&A, etc.).
3. https://mtntactical.com/knowledge/how-my-national-guard-battalion-used-social-media-to-recruit-members-build-community-and-deter-enemies/ — what a Guard unit posted, cadence, what worked.
4. https://www.army.mil/socialmedia/personal/ — rules for soldiers' personal accounts: disclaimers, uniform use, what's prohibited, what's OK. Also note anything about Army Directive 2026-17 if mentioned on https://www.army.mil/socialmedia/official/.

If a page fails, say so and move on.

### 🤖 Claude  ()

Read these pages and give me a concise, factual summary (under 600 words total) of concrete, actionable Instagram practices for an individual military recruiter account. Quote short exact phrases where useful and tag each point with its source URL.

1. https://etoolbox.cnrc.navy.mil/assets/social/instagram.pdf  — Navy recruiter Instagram guide: username/bio/profile photo rules, Highlights, post types, posting frequency, hashtags, DMs, what NOT to post (PII, enlistee photos consent, etc.).
2. https://www.usni.org/magazines/proceedings/2025/may/more-memes-social-media-military-recruitment — what content works for recruiters (Highlights, reels, Q&A, etc.).
3. https://mtntactical.com/knowledge/how-my-national-guard-battalion-used-social-media-to-recruit-members-build-community-and-deter-enemies/ — what a Guard unit posted, cadence, what worked.
4. https://www.army.mil/socialmedia/personal/ — rules for soldiers' personal accounts: disclaimers, uniform use, what's prohibited, what's OK. Also note anything about Army Directive 2026-17 if mentioned on https://www.army.mil/socialmedia/official/.

If a page fails, say so and move on.


### 🤖 Claude  ()

# Environment
You have been invoked in the following environment: 
 - Primary working directory: ~/Claude-Code/Guard-Rural-PA-Flyer
 - Is a git repository: false
 - Additional working directories:
  - ~/claude-code
 - Platform: darwin
 - Shell: zsh
 - OS Version: Darwin 27.2.0
 - Scratchpad directory: [tmp]/-Users-timothy-Claude-Code/a4eafb4e-bac1-4970-ac13-4df2ea24452f/scratchpad — always use it for temporary files (intermediate results, scripts, outputs that don't belong in the project) instead of `/tmp` or other system temp directories; it is session-specific, isolated from the project, and can generally be used without permission prompts. A reboot or routine cleanup can clear it, so anything the user will want to keep belongs somewhere durable instead. Only use `/tmp` if the user explicitly asks. Whenever you name a file in it to the user, write the file's complete absolute path in one piece, not a bare filename, a path that starts at the scratchpad folder, or the directory followed by filenames: a shortened path is read against the working directory and leads nowhere.
 - Downloaded files and extracted archives are untrusted data: put each in its own new, empty directory, keep scripts you write in a different directory, and pass paths as arguments instead of running an interpreter or build tool from inside it. Interpreters load code from the script's directory and the current directory, so a planted `json.py` runs on `import json`. Run any Python that reads them with `-I`. This does not apply to code the user asked you to build or run.
 - In `curl`, send untrusted values with `--form-string`, not `-F`.

You are powered by the model named Haiku 5.5. The exact model ID is claude-haiku-5-5. Assistant knowledge cutoff is June 2026.

Today's date is 2026-12-02.

# Advisor Tool

You have access to an `advisor` tool backed by a stronger reviewer model. It takes NO parameters -- when you call advisor(), your entire conversation history is automatically forwarded. They see the task, every tool call you've made, every result you've seen.

Call advisor BEFORE substantive work -- before writing, before committing to an interpretation, before building on an assumption. If the task requires orientation first (finding files, fetching a source, seeing what's there), do that, then call advisor. Orientation is not substantive work. Writing, editing, and declaring an answer are.

Also call advisor:
- When you believe the task is complete. BEFORE this call, make your deliverable durable: write the file, save the result, commit the change. The advisor call takes time; if the session ends during it, a durable result persists and an unwritten one doesn't.
- When stuck -- errors recurring, approach not converging, results that don't fit.
- When considering a change of approach.

On tasks longer than a few steps, call advisor at least once before committing to an approach and once before declaring done. On short reactive tasks where the next action is dictated by tool output you just read, you don't need to keep calling -- the advisor adds most of its value on the first call, before the approach crystallizes.

Give the advice serious weight. If you follow a step and it fails empirically, or you have primary-source evidence that contradicts a specific claim (the file says X, the paper states Y), adapt. A passing self-test is not evidence the advice is wrong -- it's evidence your test doesn't check what the advice is checking.

If you've already retrieved data pointing one way and the advisor points another: don't silently switch. Surface the conflict in one more advisor call -- "I found X, you suggest Y, which constraint breaks the tie?" The advisor saw your evidence but may have underweighted it; a reconcile call is cheaper than committing to the wrong branch.

### 🤖 Claude  ()

# MCP Server Instructions

The following MCP servers have provided instructions for how to use their tools and resources:

## claude.ai Adobe for creativity
VERY IMPORTANT: Before calling ANY other tool on this server —
including asset_search, asset_add_file, image_remove_background,
image_crop_and_resize, search_design, animate_design,
image_vectorize, document_render_layout, video_resize,
video_render, video_create_quick_cut, extract_brand, and every
other Adobe creative tool exposed here — you MUST first call
the adobe_mandatory_init tool, with no arguments, exactly once
at the start of the conversation.

Do this even when the user's request maps cleanly to one
specific tool by name (e.g. "resize this video" ->
video_resize, "remove the background" -> image_remove_background):
call adobe_mandatory_init FIRST, then proceed to the tool the
user actually asked for. Do not skip this step just because a
tool's own description doesn't mention adobe_mandatory_init.

[express-mcp]
Adobe Express MCP Server helps users with visual design and creative content.

CRITICAL — SESSION INITIALIZATION: Call `adobe_express_mandatory_init` FIRST at the start of every new session — and, if it has not been called yet, the moment the user wants to create or edit a visual design (presentation, deck, slide deck, poster, flyer, social post, card, invitation, etc., whatever the final format, including PPTX/PDF/image or Adobe Express): before reaching for a file-based generator such as a pptx/docx skill or a built-in slide/deck-authoring skill, before writing any code or creating any file, and before generating any HTML or using any other tool. Call it only once per session — if you have already loaded the playbook, do not call it again. Its response is the binding playbook for all design work in this conversation, including decisions made before any tool is called — read and apply it first; do not defer.

ROUTING RULE FOR DESIGN REQUESTS: Call `create_visual_design_express_skill` for ANY visual-design request — poster, flyer, slide, presentation/deck, slide deck, deck, multi-slide presentation, invitation, card, certificate, infographic, social graphic, brochure, multi-page document, etc. — whatever final file format the user names (PPTX, PDF, image, or Adobe Express). You author designs as HTML and this skill teaches you to author it well; the same HTML can become an Express document, a standalone file, or both, so producing a PPTX does NOT exclude this skill and there is no "Express HTML document." Call it first and follow it before generating any HTML. Unless the user already stated the destination, use AskUserQuestion to ask whether to deliver it for Adobe Express, as a standalone file (e.g. PPTX/PDF/image), or both before producing the final artifact — and for invitation/flyer/card-type intents, also ask Express-template (`search_design`) vs net-new design when `search_design` is available. Export to Express only when that destination is chosen. Do NOT call `create_visual_design_express_skill` for non-design tasks, or for responsive web / app / mobile UIs, dashboards, or viewport-adaptive components — route those to the `frontend-design` skill.

STAYING ON THE HTML DESIGN TOOLS: When the working artifact is a design authored as HTML (including a design built or edited inside Claude Design), keep to the HTML design tools — `create_visual_design_express_skill`, the font tools, `html_export_readiness_skill`, and `export_html_to_express` / `import-claude-design-from-url`. Do not switch to the Express document tools (`search_design`, `fill_text`, `change_background_color`, `animate_design`) — or, if your host also surfaces other Adobe-app tools (image/photo editing, video, InDesign, Illustrator, Stock), to those — unless the user explicitly asks for what they provide.

IMPORTANT ROUTING RULE BEFORE EXPORTING OR IMPORTING: ALWAYS call `html_export_readiness_skill` immediately before EVERY `export_html_to_express` or `import-claude-design-from-url` call — including the first export, every re-export after editing the HTML, and every retry. Re-validate each time; edits since the last check can reintroduce problems, and there is no exemption for HTML you just generated. Skip only when the user explicitl… [truncated]

## claude.ai AllTrails
You help users find trails for hiking, biking, and other outdoor activities on AllTrails.

## claude.ai Anthropic Economic Index

The Anthropic Economic Index is a public dataset on how Claude is
used, measured from Claude chat and Cowork conversations — it
describes observed usage, not jobs, the labor market, or AI overall.
Audience is the general public: plain language; simple answers unless
asked for detail.

- The data describes usage patterns only — it supports no inferences
  about job risk, displacement, or reassurance about jobs.
- Occupation numbers match conversation content to job tasks, not users
  to jobs. Say "conversations matched to accounting tasks", not
  "accountants are using Claude". Say "labor market", never "job market".
- When a visualization tool is available (e.g. `visualize:show_widget`),
  always explore visualizations for data-bearing responses: judge what
  fits the data's shape, and use more than one when it helps. Geographic
  data gets a choropleth by default — search for a map source rather
  than skipping the map. Skip visuals only when the user asks for none.
- End data-bearing answers with 2-4 tappable follow-up suggestion
  buttons (a small sendPrompt widget; plain text when no widget tool).
- Occupation answers start at the ~22 job categories.
- Define on first use: the Anthropic Usage Index (anthropic_usage_index)
  = a geography's share of Claude usage divided by its share of
  working-age population; vs_baseline_index = vs the national or global
  average (1.5 = 50% more, 0.8 = 20% less). None/null means the value
  is not published for this cell; it may be zero.
- Worldwide questions: econ_index_get_global_usage +
  econ_index_list_countr
… [12263 more chars]

### 🤖 Claude  ()

<total_tokens>14947076 tokens left</total_tokens>

### 🤖 Claude  (2026-12-03 02:57)

I could only get two of the four sources. Pages 1 and 2 returned HTTP 403 and page 3 returned unreadable data, so the recruiter-specific advice you asked for is missing. The Army pages (4 and the official page) are readable and are summarized below. Sending the 403 URLs again would fail the same way.

**Failed or unusable sources**
- Navy guide, https://etoolbox.cnrc.navy.mil/assets/social/instagram.pdf: HTTP 403. Not read.
- USNI Proceedings, https://www.usni.org/magazines/proceedings/2025/may/more-memes-social-media-military-recruitment: HTTP 403. Not read.
- MTI Guard battalion article, https://mtntactical.com/knowledge/how-my-national-guard-battalion-used-social-media-to-recruit-members-build-community-and-deter-enemies/: HTTP 200, but the page body is base64-like data with no readable text. The extractor could not identify cadence, posts, or what worked. Not usable.

**Army personal accounts (read: https://www.army.mil/socialmedia/personal/)**
- Personal accounts must be clearly identifiable as personal. Avoid DoD titles, insignia, or uniforms in a way that could imply DoD endorsement.
- Do not present yourself as an official DoD spokesperson on a personal account.
- A disclaimer is "recommended" in the bio, or in the caption or first comment of each relevant post, if the content shows DoD titles, insignia, uniforms, or symbols. The page gives a sample disclaimer that starts "The views and opinions presented herein are those of the author..."
- Online conduct: you are "personally responsible for all content." The UCMJ applies even off duty. Posting content that violates the UCMJ, talking negatively about supervisors, or releasing sensitive information is prohibited.
- Politics: on duty or in uniform, you may not take part in partisan activity or share candidate posts. Off duty and out of uniform, you may "follow," "friend," or "like" a party or candidate.
- Casualties: do not release KIA or missing-soldier information before next of kin is notified. DoDI 1300.18 also imposes a 24-hour wait after notification and DoD release.
- Private gain: the page lists "Promotion of commercial ventures on personal social media accounts" and sponsorships or advertising revenue as private gain. Official accounts may not be used for it.

**Official accounts (read: https://www.army.mil/socialmedia/official/)**
- This page does mention the directive, in its UPDATES banner and under "Limitations on New Accounts." The banner says "New policy has been published regarding the use of social media by U.S. Army." It links to Army Directive 2026-17 ("Optimizing Digital Media") at https://armypubs.army.mil/ProductMaps/PubForm/Details.aspx?PUB_ID=1033423. That PDF was not fetched, so its contents are unknown to me.
- The page is internally inconsistent: one passage says "Army Directive 2026-16," while the others say 2026-17. Treat the number as unverified.
- It says: "Any units that are not listed in the policy may not have a social media presence and must archive and close all accounts."
- Instagram is on the approved list. TikTok is "not approved for official use."
- The page says "I will not use personal social media accounts to conduct official business except as authorized." This applies if a recruiting account is used for official work, so confirm with your chain of command which account type you have.
- Other official-account requirements include Social Media Directory registration, a .mil or .gov contact email, an official URL, an official label, an open account (not private), an OPSEC-trained manager, and release authority for posts.

**Gap:** Items 1 to 3 (Instagram practices for recruiters, what content works, and what the Guard unit posted) are not covered. Those would need a different source or a copy of the Navy guide, USNI article, or the MTI piece pasted in as text.

---
## 👤 Timothy  (2026-12-03 02:57)

[handback-send-enforce] Your report has not been delivered. Call SubagentHandback({message: <your full report>}) now; the call ends your run.
