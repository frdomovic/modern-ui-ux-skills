# AI, Agent and Generative UI (2026)

How to design interfaces for AI features, chat, copilots and autonomous agents. The core shift: from designing screens the user drives to designing a **control surface** for a system that acts on the user's behalf. Trust is the product.

Primary source for agentic patterns: Smashing Magazine, "Designing For Agentic AI: Practical UX Patterns For Control, Consent, And Accountability" (Feb 2026), https://smashingmagazine.com/2026/02/designing-agentic-ai-practical-ux-patterns/

---

## 1. Principles

| Principle | Meaning | In the UI |
|---|---|---|
| Collaborator, not autopilot | AI proposes, user disposes. Human stays in control of outcomes | Suggestions are accept/reject/edit; AI never silently overwrites user content |
| Match autonomy to stakes | Low-risk, reversible tasks can be automated; high-risk ones need consent | Autonomy settings per task type; confirmation only where mistakes are expensive |
| Legible process | Users can see what the AI is doing and why | Plans, step indicators, rationale, sources, activity log |
| Recoverable | Every agent action can be stopped, reviewed and undone (or is clearly marked irreversible) | Stop button, undo window, rollback, audit trail |
| Honest about limits | Calibrated confidence; says "I don't know"; asks when unsure | Confidence cues, scope statements, clarifying questions |
| Labelled and transparent | People know when content is AI-generated and what data is used | AI badges, provenance metadata, data-use disclosure |
| Familiar first | AI enhances existing workflows instead of forcing a chat box onto everything | Inline actions, ghost text, smart defaults |

Choose the right surface: a chat box is not the default answer. Ask: does the user know what they want (use inline action/command), or are they exploring (use chat)? Is output a document edit (inline diff), an answer (chat/summary), or a task (agent with plan + log)?

---

## 2. Chat UI anatomy

| Part | Requirements |
|---|---|
| Message list | User messages right-aligned or labelled bubbles; assistant messages full-width prose (not bubbles) for readability; max ~72ch; clear author label/avatar |
| Streaming | Render tokens as they arrive; stable layout (no jumping); auto-scroll only if user is at the bottom; "Jump to latest" button otherwise |
| Markdown rendering | Headings, lists, tables, links, inline code; sanitise HTML; render progressively without flashing raw markdown |
| Code blocks | Language label, Copy button (shows "Copied" 2s), wrap toggle, syntax highlight, horizontal scroll; "Apply"/"Insert" in IDE contexts |
| Citations / sources | Inline numbered markers linked to a source list; hover/focus preview with title, domain, snippet; open in new tab |
| Composer | Auto-growing textarea (`field-sizing: content`, max ~12 lines), Enter to send / Shift+Enter newline (configurable; on mobile Enter = newline), attachments (button + drag-drop + paste), attachment chips with remove, model/tool selector, voice input, character/context limit hint |
| Stop | While generating, Send becomes Stop (same position); Esc also stops; partial output kept |
| Regenerate | On last assistant message; keep previous versions navigable ("2 / 3") |
| Edit message | Edit a previous user message -> branch the conversation; show branch navigation |
| Feedback | Thumbs up/down on hover/focus (always visible on touch), optional reason chips and comment |
| Message actions | Copy, regenerate, share, read aloud, edit, "Continue" if truncated |
| Conversation history | Sidebar grouped by date (Today, Previous 7 days), search, rename, pin, delete with undo; auto-generated titles |
| Model / mode selector | Plain-language names and what they are good for ("Fast", "Thinking", "Deep research"); show cost/limits where relevant |
| Empty state | Greeting + 3-4 starter prompts tailored to user/context + capability hints + what data the assistant can access |
| Errors | Inline in the thread with Retry; keep the user's message; distinguish network, rate limit, content policy, context too long |
| Status | Thinking/working indicator with step text ("Searching 12 sources", "Reading invoice.pdf"); collapsible reasoning summary |

```html
<form class="composer" aria-label="Message the assistant">
  <ul class="attachments" aria-label="Attachments">
    <li class="chip">Q3-report.pdf <button type="button" aria-label="Remove Q3-report.pdf">x</button></li>
  </ul>
  <label for="prompt" class="visually-hidden">Message</label>
  <textarea id="prompt" rows="1" placeholder="Ask anything, or type / for commands" enterkeyhint="send"></textarea>
  <div class="composer-bar">
    <button type="button" class="icon-btn" aria-label="Attach files"><svg aria-hidden="true">...</svg></button>
    <button type="button" class="btn btn-ghost btn-sm" aria-haspopup="listbox">Model: Balanced</button>
    <button type="submit" class="icon-btn send" aria-label="Send message"><svg aria-hidden="true">...</svg></button>
    <!-- while streaming: <button type="button" class="icon-btn stop" aria-label="Stop generating"> -->
  </div>
</form>
```

```css
.composer { display: grid; gap: var(--s-2); padding: var(--s-3); background: var(--surface); border: 1px solid var(--border-strong);
  border-radius: var(--r-xl); box-shadow: var(--shadow-2); }
.composer:focus-within { border-color: var(--primary); }
.composer textarea { field-sizing: content; min-block-size: 1lh; max-block-size: 12lh; border: 0; resize: none; background: transparent; outline: none; }
.composer-bar { display: flex; align-items: center; gap: var(--s-2); }
.composer-bar .send { margin-inline-start: auto; background: var(--primary); color: var(--on-primary); border-radius: var(--r-full); }
.msg-assistant { max-inline-size: 72ch; line-height: var(--leading-body); }
.msg-assistant pre { position: relative; background: var(--surface-sunk); border-radius: var(--r-md); padding: var(--s-4); overflow-x: auto; font: var(--step--1)/1.5 var(--font-mono); }
.cite { font-size: 0.75em; vertical-align: super; padding: 0 4px; border-radius: var(--r-xs); background: var(--surface-2); text-decoration: none; }
```

A11y: the message list is `role="log"` with `aria-live="polite"`, but announce only completed messages (or chunked sentences), not every token. Stop button must be keyboard reachable. Copy buttons have explicit labels ("Copy code").

---

## 3. Beyond chat: embedded AI patterns

| Pattern | What | Rules | Examples |
|---|---|---|---|
| Inline suggestions (accept/reject) | AI edits shown as tracked changes / diff in the document | Show diff (strike + insert), Accept / Reject per change and all; keyboard shortcuts; never auto-apply | Google Docs "Help me write", Cursor diffs, Notion AI edits |
| Ghost text | Grey completion after the caret | Tab to accept, Esc or keep typing to dismiss, word-by-word accept (Cmd+Right); contrast low but readable; never in password/sensitive fields | GitHub Copilot, Gmail Smart Compose |
| AI summary at top | Generated digest above long content | Labelled "AI summary", collapsible, sources/links to sections, "Was this useful?", timestamp of generation | Notion AI summaries, meeting recaps, email thread summaries |
| Sidebar copilot | Persistent panel aware of current context | Shows what context it sees ("Using: this doc, 3 selected rows"); actions produce previews; resizable/closable | Microsoft Copilot, Figma AI, IDE assistants |
| Slash commands | `/` menu in editors with AI actions | Mix AI and non-AI commands, fuzzy search, descriptions | Notion, Linear |
| Command palette AI | Cmd+K accepts natural language and maps to actions | Show the resolved action before executing ("Create issue 'Fix login' in Web team") | Raycast, Linear |
| Selection actions | Floating toolbar on selected text/objects: Rewrite, Summarise, Translate, Explain | Results preview with Replace / Insert below / Copy | Docs editors |
| Smart defaults / autofill | AI pre-fills form fields | Mark AI-filled fields ("Suggested"), easy to change, explain source | Expense categorisation |
| Generated drafts | AI drafts a full artefact (email, report) | Opens as an editable draft, never sends automatically | Email replies |
| Background enrichment | AI tags, categorises, extracts | Visible, correctable labels; bulk review queue | CRM enrichment |

```css
.ghost-text { color: var(--text-3); pointer-events: none; }
.ai-insert { background: color-mix(in oklch, var(--ok) 14%, transparent); text-decoration: underline 2px color-mix(in oklch, var(--ok) 60%, transparent); }
.ai-delete { background: color-mix(in oklch, var(--danger) 12%, transparent); text-decoration: line-through; color: var(--text-2); }
.ai-label { display: inline-flex; gap: 4px; align-items: center; font-size: 12px; color: var(--text-2); }
```

---

## 4. Agentic UX patterns (Smashing Magazine, Feb 2026)

Six-plus-one patterns spanning the agent lifecycle: before acting (Intent Preview, Autonomy Dial), during/after (Explainable Rationale, Confidence Signal, Action Audit and Undo), and when things go wrong (Escalation Pathway, Empathic Apology).

### 4.1 Intent Preview (pre-action plan)

Before acting, the agent states in plain language what it is about to do, step by step, and lets the user choose.

- Actions: **Proceed** (primary), **Edit plan**, **Handle it myself**.
- Required for: irreversible actions (delete, send, publish), financial actions (purchases, payments, refunds), sharing data with third parties or other people, actions affecting many items, and anything outside the user's explicit request.
- Show: steps in order, affected objects with counts, cost/side effects, what is reversible, estimated time.
- Edit plan: steps are editable (remove a step, change parameters), not just a free-text box.
- Metric: plan acceptance rate without edits > 85% indicates good intent understanding; lower means the agent misreads intent. Track edit rate and "handle myself" rate.

```html
<section class="agent-card intent" aria-labelledby="intent-title">
  <header>
    <svg aria-hidden="true" class="icon">...</svg>
    <h3 id="intent-title">Here's what I'll do</h3>
    <span class="badge">Needs your OK</span>
  </header>
  <ol class="plan">
    <li>Find the 14 unpaid invoices older than 30 days in <strong>Billing</strong></li>
    <li>Draft a reminder email for each customer using your "Friendly reminder" template</li>
    <li><strong>Send</strong> the 14 emails from billing@yourco.com <span class="tag warn">Can't be undone</span></li>
    <li>Add a "Reminder sent" note to each invoice</li>
  </ol>
  <p class="meta">Affects 14 customers. Takes about 1 minute.</p>
  <footer>
    <button class="btn btn-primary">Send 14 reminders</button>
    <button class="btn btn-secondary">Edit plan</button>
    <button class="btn btn-ghost">I'll do it myself</button>
  </footer>
</section>
```

```css
.agent-card { display: grid; gap: var(--s-3); padding: var(--s-5); background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-lg); box-shadow: var(--shadow-1); max-inline-size: 60ch; }
.agent-card header { display: flex; align-items: center; gap: var(--s-2); }
.agent-card header .badge { margin-inline-start: auto; }
.agent-card.intent { border-inline-start: 3px solid var(--primary); }
.plan { display: grid; gap: var(--s-2); padding-inline-start: var(--s-5); }
.plan li::marker { color: var(--text-2); font-variant-numeric: tabular-nums; }
.agent-card .meta { color: var(--text-2); font-size: var(--step--1); }
.agent-card footer { display: flex; flex-wrap: wrap; gap: var(--s-2); }
.tag.warn { color: color-mix(in oklch, var(--warn) 60%, var(--text)); background: color-mix(in oklch, var(--warn) 16%, var(--surface)); padding: 1px 6px; border-radius: var(--r-xs); font-size: 12px; }
```

### 4.2 Autonomy Dial

User-controlled setting for how independently the agent acts, set **per task type**, not globally.

| Level | Agent does | Good for |
|---|---|---|
| 1. Observe and Suggest | Notices and recommends; takes no action | New users, sensitive domains, first weeks |
| 2. Plan and Propose | Prepares a full plan/draft; user executes or approves each | Emails to customers, code changes |
| 3. Act with Confirmation | Executes after one approval per batch/plan | Routine but consequential tasks (scheduling, filing) |
| 4. Act Autonomously | Executes and reports afterwards (with undo) | Low-risk, reversible, high-frequency (sorting, tagging, drafts) |

Rules: default to a low level and let users raise it as trust grows (offer "Always do this without asking" after N accepted proposals); cap levels by risk (payments never above level 3 without policy); show the current level where the agent acts; make lowering autonomy instant.

```html
<fieldset class="autonomy">
  <legend>Inbox triage</legend>
  <label><input type="radio" name="triage" value="suggest"> Suggest only</label>
  <label><input type="radio" name="triage" value="propose" checked> Propose, I approve</label>
  <label><input type="radio" name="triage" value="confirm"> Act after I confirm the batch</label>
  <label><input type="radio" name="triage" value="auto"> Act on its own, tell me after</label>
</fieldset>
```

### 4.3 Explainable Rationale

Explain why an action was taken in terms of the user's own inputs: "Because you said X, I did Y."

- Ground in user statements, preferences, rules, or source data: "Because you asked to keep meetings off Fridays, I moved the review to Thursday 15:00."
- Short by default (one sentence), expandable for detail (sources, rules matched).
- Link to the setting/preference that caused it, so users can change the rule, not just the instance.

### 4.4 Confidence Signal

Communicate how sure the agent is, so users know where to look.

- Forms: qualitative label (High / Medium / Low), score where users can interpret it, highlighted uncertain parts (underline uncertain extracted fields), scope declaration ("I checked your Gmail but not Outlook", "Based on data up to 10 Nov").
- Visual cues: low-confidence items sorted to top of review queues, amber outline + "Check this" text (not colour alone).
- Calibration matters: confidence must correlate with actual accuracy; measure it. A system that is "high confidence" and wrong destroys trust faster than one that hedges.
- Low confidence below a threshold should trigger escalation (4.6), not a guess.

### 4.5 Action Audit and Undo

A persistent, chronological record of everything the agent did, with the ability to reverse.

- Timeline entries: timestamp, action in plain language, objects affected (linked), trigger (user request / schedule / rule), status (Planned, Running, Waiting for approval, Done, Failed, Undone), rationale link.
- Undo: per action and per run; show the undo window ("Undo available for 30 days" / "until 18:00"); irreversible actions are flagged before they happen (Intent Preview) and in the log.
- Filters by agent, status, date; export for compliance.
- Metric: undo/reversion rate per task type; high rates mean autonomy is set too high or quality is low.

```html
<li class="log-item" data-status="done">
  <span class="status-dot" aria-hidden="true"></span>
  <div class="log-body">
    <p><strong>Moved 6 emails</strong> from Inbox to <a href="/label/receipts">Receipts</a></p>
    <p class="log-meta">
      <time datetime="2026-11-17T09:42">09:42</time> - Rule: "File receipts automatically"
      - <button class="link-btn" aria-expanded="false">Why?</button>
    </p>
  </div>
  <span class="badge" data-tone="ok">Done</span>
  <button class="btn btn-ghost btn-sm">Undo</button>
</li>
```

```css
.log-item { display: grid; grid-template-columns: auto 1fr auto auto; align-items: start; gap: var(--s-3); padding: var(--s-3) 0; border-block-end: 1px solid var(--border); }
.status-dot { inline-size: 8px; block-size: 8px; border-radius: 50%; margin-block-start: 0.55em; background: var(--text-3); }
.log-item[data-status="done"] .status-dot { background: var(--ok); }
.log-item[data-status="running"] .status-dot { background: var(--info); animation: pulse 1.5s ease-in-out infinite; }
.log-item[data-status="waiting"] .status-dot { background: var(--warn); }
.log-item[data-status="failed"] .status-dot { background: var(--danger); }
.log-meta { color: var(--text-2); font-size: var(--step--1); }
@keyframes pulse { 50% { opacity: .35; } }
```

### 4.6 Escalation Pathway

When the agent is uncertain, blocked, or out of scope, it hands control back gracefully.

- Ladder: (1) ask a clarifying question with options (chips), (2) present alternatives with trade-offs, (3) hand off to a human (support, teammate, owner) with full context so nobody re-explains.
- Ask one question at a time; offer a sensible default.
- Healthy escalation rate: roughly 5-15% of tasks. Near 0% suggests the agent guesses too much; above ~15-20% suggests it is not useful or scope is wrong.
- Never let the agent stall silently: a waiting state is visible in the activity surface and notifies the user.

```html
<section class="agent-card" aria-labelledby="q1">
  <h3 id="q1">Which "Alex" should get the contract?</h3>
  <div class="chips" role="group" aria-label="Choose recipient">
    <button class="chip">Alex Kim (Legal)</button>
    <button class="chip">Alex Moreno (Acme Corp)</button>
    <button class="chip">Someone else...</button>
  </div>
</section>
```

### 4.7 Empathic Apology and Clear Remediation

When the agent makes a mistake: acknowledge it plainly, say what went wrong, what has been done to fix it, and what the user can do.

- Structure: "I [what went wrong]. I've [remediation already taken]. [Option to fix further / undo / contact]. [How it will be prevented: rule updated]."
- Example: "I sent the reminder to 2 customers who had already paid. I've sent them a correction and marked both invoices as paid. Review the corrections - or turn off automatic reminders."
- No grovelling, no anthropomorphic over-apology, no blame on the user; specific and actionable.
- Offer to update the rule/preference to prevent recurrence.

### 4.8 Rollout and placement of review

- Phased rollout: start with Observe and Suggest for everyone, collect acceptance/edit/undo data, then unlock higher autonomy per task type where metrics are healthy.
- Place human review only where mistakes are expensive (money, external communication, data deletion, legal, safety). Reviewing everything causes approval fatigue and rubber-stamping; reviewing nothing causes disasters.
- Batch approvals ("Approve 12 low-risk changes") with the risky ones broken out individually.
- Track: plan acceptance (> 85%), undo rate, escalation rate (5-15%), time-to-approve, task completion, user-reported trust.

---

## 5. Agent status surface (the UX is the control surface)

For agents that run in the background or for long periods, provide a dedicated surface (panel, page, or menu-bar item) that is the single place to supervise them.

| Element | Content |
|---|---|
| Agent list / cards | Name, purpose, current state (Idle, Running, Waiting for you, Paused, Error), autonomy level, last run |
| Controls | Start, Pause, Stop (immediate), Run now, Edit instructions, Change autonomy |
| Approvals inbox | Pending Intent Previews with count badge; approve/reject/edit in place; batch approve low-risk |
| Live activity | Current step with progress ("Step 3 of 7: Updating CRM records (42/120)") |
| Logs | Action Audit timeline with filters; raw tool-call details expandable for experts |
| Rollback | Undo a single action or revert an entire run |
| Permissions | What data/tools the agent can access, with revoke |
| Usage | Cost/credits/time consumed, limits |
| Notifications | Notify on: needs approval, failed, finished long task; configurable channels |

Rules: a running agent is always visible (persistent indicator in the app chrome); Stop is always one click away and takes effect immediately; never hide failures; show when an agent acts on behalf of whom (multi-user).

```html
<article class="agent-status" data-state="waiting">
  <header><h3>Invoice follow-up</h3><span class="badge" data-tone="warn">Waiting for you</span></header>
  <p>Step 3 of 4 - 14 emails ready to send</p>
  <progress max="4" value="3">Step 3 of 4</progress>
  <footer>
    <button class="btn btn-primary btn-sm">Review and approve</button>
    <button class="btn btn-ghost btn-sm">Pause</button>
    <button class="btn btn-ghost btn-sm">View log</button>
  </footer>
</article>
```

---

## 6. Generative UI

The spectrum (as framed by CopilotKit):

| Level | Description | Control | Use |
|---|---|---|---|
| Static | Developer-built components; AI only fills data/props | Highest | Most product UI, regulated domains |
| Declarative (component catalog) | AI chooses from a fixed catalog of approved components and composes them via a schema (JSON) | High, consistent with design system | Agent responses with cards, tables, forms, charts; dashboards on demand |
| Fully generated | AI writes arbitrary HTML/JSX/CSS | Low; inconsistent, security and a11y risk | Prototyping, sandboxed artefacts, internal tools |

Rules:
- Prefer the declarative catalog: the agent emits structured data (component name + props), the client renders trusted, accessible components with your tokens.
- Protocols: Google's **A2UI** (Agent-to-User Interface, open protocol 2025) lets agents send declarative UI descriptions that clients render with native components; AG-UI (CopilotKit) standardises agent-frontend event streams; MCP Apps / MCP-UI deliver interactive UI from MCP tools. Pick one; don't invent a bespoke format if a standard fits.
- Component descriptions matter: the model picks components from their names, descriptions and prop schemas. Write them like API docs: when to use, when not, required props, examples.
- Validate generated payloads against the schema; fall back to plain text on failure.
- Generated UI must still meet a11y and design-system rules: keep the catalog accessible and the AI cannot break it.
- Stream UI progressively (skeleton of the component, then data).
- Keep generated interactive elements stable; don't regenerate a form while the user types in it.

```json
{
  "component": "FlightOptions",
  "description": "Shows 1-5 flight options as selectable cards. Use when the user must choose a flight. Do not use for a single confirmed booking (use BookingSummary).",
  "props": {
    "options": [{ "id": "LH123", "depart": "2026-12-03T08:10", "arrive": "2026-12-03T10:05", "price": { "amount": 189, "currency": "EUR" }, "stops": 0 }],
    "selectionMode": "single"
  }
}
```

---

## 7. Multimodal

| Mode | Design rules |
|---|---|
| Voice input | Push-to-talk and tap-to-toggle; live transcript visible and editable before sending; clear listening state (animated level meter, with reduced-motion alternative); works with keyboard too |
| Voice output | Interruptible (barge-in); captions/transcript always available; adjustable speed; don't read long lists, summarise and offer details on screen |
| Real-time voice agents | Visual state for listening / thinking / speaking; mute button prominent; show what the agent is doing on screen |
| Camera / screen / image input | Explain what's captured and where it goes; preview before sending; crop/annotate; clear indicator while camera/screen is shared; easy stop |
| Context switching | Start by voice, continue on screen (and vice versa); conversation state syncs across devices; results land in the visual UI for review |
| Files and documents | Show processing state per file, extracted structure, page references in answers |

Always provide an equivalent non-voice, non-camera path (accessibility and environment: noisy, public, quiet spaces).

---

## 8. Trust, transparency and compliance

- **Label AI content**: badge or caption "AI-generated" / "Drafted with AI" near generated text, images, summaries, and voice. Users should never mistake AI output for human-authored content or verified fact.
- **Bots disclose they are bots** at the start of an interaction.
- **Provenance**: attach C2PA Content Credentials to generated images/media where possible; show "Content credentials" info.
- **Sources**: cite sources for factual claims; link to the exact passage when possible.
- **Data usage disclosure**: state what data the AI can see ("Has access to: this workspace's docs. Not: your email"), whether inputs are used for training, retention period; settings to opt out and delete history.
- **Privacy controls**: incognito/temporary chats, per-conversation memory controls, view/edit/delete what the assistant remembers.
- **Permissions**: agents request scoped permissions at the time of need, with clear explanation; revocable from one place.
- **EU AI Act**: transparency obligations (Article 50) apply from 2 August 2026: inform people they are interacting with an AI system (unless obvious), mark synthetic audio/image/video/text in a machine-readable way and detectable as AI-generated, disclose deepfakes and AI-generated text published to inform the public. High-risk systems have stricter human-oversight requirements. Design labels and metadata in from the start.
- Avoid dark patterns: no fake typing delays to seem human, no AI personas pretending to be staff, no manipulative persuasion.

---

## 9. Latency UX for LLMs

| Phase | Target / pattern |
|---|---|
| Acknowledge input | < 100ms: message appears in thread, composer clears, Stop appears |
| Time to first token (TTFT) | Aim < 1s; until then show a status ("Thinking...", "Searching the web") not a blank |
| Streaming | Stream tokens/sentences; render markdown progressively; keep layout stable; don't auto-scroll if the user scrolled up |
| Multi-step / tool use | Step indicator listing tool calls in plain language with live status ("Read 3 files", "Ran tests: 2 failed"); collapsed by default after completion |
| Reasoning models | Show a collapsible "Thinking" summary with elapsed time; let users continue other work |
| Long tasks (> 30s) | Move to background: "I'll notify you when it's ready", progress in the agent status surface, notification on completion, result persisted |
| Cost/time estimates | For deep research or expensive runs, show estimate before starting (Intent Preview) |

Use optimistic UI for user turns; never block the whole app while a model responds; allow queueing a follow-up while streaming.

---

## 10. Errors and hallucination handling

- Design for wrongness: make verification easy (citations, source previews, "Show calculation", diff views).
- Distinguish error types in the UI: network (Retry), rate/usage limit (when it resets, upgrade option), content refusal (explain briefly, suggest rephrasing), context too long (offer to summarise or start new chat), tool failure (which tool, retry, manual path).
- Partial results are kept and labelled ("Stopped - partial answer").
- Guardrails visible where useful: "I can't access files outside this project."
- Feedback loop: thumbs down -> reason chips (Inaccurate, Not helpful, Unsafe, Didn't follow instructions) -> optional text; thank and say how it's used.
- For high-stakes domains (health, legal, finance): disclaimers inline and specific, require human review, show sources and dates.
- Never present AI output as authoritative with system-style UI (e.g. green "Verified" badges) unless it has been verified.

---

## 11. Prompt UX

| Pattern | Use |
|---|---|
| Starter prompts | 3-4 tappable suggestions in empty state, personalised to role/context; rotate; show what the AI can do |
| Examples | Show example inputs and outputs for complex features |
| Templates | Saved, parameterised prompts with fields ("Summarise [doc] for [audience]") |
| Prompt chips / follow-ups | 2-3 suggested follow-ups after a response ("Make it shorter", "Turn into a table") |
| Modifiers | Tone/length/format controls as chips or menus instead of making users write instructions |
| Context chips | Show attached context (@file, @person, selection) as removable chips; `@` mention to add |
| Slash commands | `/summarise`, `/translate` in composer |
| Prompt improvement | Optional "Improve prompt" that shows the rewritten prompt before sending |
| Memory / custom instructions | Editable profile of preferences the assistant uses, visible and deletable |

Rules: never require prompt engineering for core tasks - turn frequent prompts into buttons. Placeholder text should hint at capability ("Ask about your sales data..."), not be the label. Show character/context limits before users hit them.

---

## 12. Checklist for any AI feature

- [ ] Right surface (inline / summary / copilot / chat / agent) for the job.
- [ ] AI output labelled; editable; undoable; never silently overwrites.
- [ ] Intent Preview for irreversible, financial, data-sharing or bulk actions.
- [ ] Autonomy per task type, defaulting low.
- [ ] Status visible while working; Stop always available; TTFT covered by status text.
- [ ] Rationale ("Because you said...") and sources available.
- [ ] Confidence and scope communicated; low confidence escalates.
- [ ] Activity log with undo/rollback; agents supervised from one control surface.
- [ ] Error paths for network, limits, refusals, tool failures; partial results kept.
- [ ] Data access and usage disclosed; privacy controls; EU AI Act labelling.
- [ ] Generative UI from a constrained, accessible component catalog.
- [ ] Non-voice/non-camera alternatives; screen-reader announcements throttled.
- [ ] Metrics instrumented: acceptance, edits, undo, escalation, feedback.
