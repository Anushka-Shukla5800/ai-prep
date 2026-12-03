# Daily 25-minute plan (rebuilt 29 Nov 2026)

Replaces the "Pace" and "Rules" sections of `ai_role_job_prep.md`. The tracker page is the same artifact as before (https://claude.ai/artifact/QYUykZTo8Xt9GLC5bL7zM4). Saved ticks are kept (db `progress/main`, field `done`).

## Her decisions (29 Nov 2026)
- Coding habit comes first. One 25-minute session a day, after dinner, while in India.
- Skip the AI Engineering book reading for now. Keep the LLM theory sessions, because she needs them to understand.
- DSA and the Apply steps are paused, not deleted. Their ticks are still saved.
- On the trip (17 Dec to 5 Jan) she will be flexible, about 4 days a week. Decide later.
- Training is over on 8 Dec. Free of training: Fri 4 Dec and weekends. Travel to Bangalore 12 Dec, office 14 and 15 Dec, packing 16 Dec.
- She found the old page too complex. The new page shows only today's session, a close-it checklist, and the next three titles.
- She has a long gap since the early sessions (done around Oct) and does not remember them well. So the page now starts with 4 refresh sessions.
- She wants the light and dark theme button (same as the old page). Done: button at top right, remembers the choice.
- She was upset the old page content (including the book reading list) disappeared without warning. Lesson: when rebuilding a page she uses, say what is being removed BEFORE doing it, and keep her paused content visible.

## How the new tracker works
- 46 sessions of 25 minutes: Refresh (4, ids v01 to v04), Stage 1 Python (12), Stage 2 FastAPI (15), Project 1 RAG service (15). Later ids n01 to n42.
- Each session: Start (2 min), Learn or Look back (with exact Educative lessons and links), Build or Say it back, Close it (4 min).
- Refresh sessions: open her own old file from `ai-prep` (s03 to s07), read it, close it, rebuild from a blank file in `ai-prep/refresh/`. v04 is theory: Azure login check plus three lines on how LLMs work, from memory.
- Close it is exact: stop at the timer, save, run once, `git add -A && git commit -m "<message>" && git push`, add "Next:" to `notes.md`, press the button.
- Bad day: Start step plus first Build step only (about 5 minutes), do not tick.
- Old 50-minute sessions s1 to s7 and l1 are shown as "Done earlier". Stage 3, Stage 4 and Project 3 are listed under "Later" and are NOT split yet. Split them when she nears the end of Project 1, and check the lessons first.
- Reading fold: the AI Engineering book (Chip Huyen) as 10 chapters, ids bk1 to bk10, paused. Her 6 earlier reading ticks (r0a, r0b, r1 to r4) are still saved. The old day-by-day reading list (r5 onward) could not be recovered, because old page versions can't be read with the available tools.
- Next unticked session at 29 Nov 2026: v01, Refresh: functions, lists, dicts and JSON.

## Educative courses (slugs checked 29 Nov 2026)
- Python: `learn-python-3-complete-guide` (lessons used: Ch 9, 13, 16, 17, 19)
- REST + Azure: `rest-api-python-microsoft-azure` (Ch 2, 3, 7)
- Docker: `beginners-guide-to-docker` (Ch 2, 8, 10)
- LangGraph: `langgraph-from-langchain-user-to-agent-builder` (for Project 3, 22 lessons)
