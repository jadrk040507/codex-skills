<!-- Codex adaptation: role blocks and model labels below are task descriptions, not API syntax. Inherit the session model. Read paths explicitly relative to the owning skill. Translate any illustrative question schema into the actual available tool: request_user_input_async uses {questions:[{title,options:[string]}]}; otherwise ask concise chat questions. Use existing answers and authorization before asking. -->

# Campaign Mode — Full Reference

Campaign mode is the connective tissue **between** many small plan-sessions stretched over days or weeks. It tracks cross-session state (decisions, SLURM jobs, shifting focus) without replacing or touching the interview/planning/execution phases.

**What campaign mode is NOT:**
- Not a replacement for plan/interview/execution phases — those run as normal within each session.
- Not a SLURM monitoring daemon — job status updates are manual.
- Not for one-shot projects — use the standard workflow for those.
- Not auto-activated — user must explicitly invoke.

## State files (project-local)

Campaign state lives in `.research-work/econ-ra/campaign/` inside the **project directory** (not under `$ECON_RA_WORKDIR`). This is intentional: campaign state is project-scoped and can be committed with the code.

```
.research-work/econ-ra/
├── campaign/
│   ├── campaign.md     # Objective, current focus, open questions — keep in git
│   ├── decisions.md    # Timestamped decision log — keep in git
│   └── jobs.json       # SLURM job list — add to .gitignore (ephemeral)
└── history/
    └── YYYY-MM-DD_<slug>/   # Archived campaigns
```

Recommended `.gitignore` entry:
```
.research-work/econ-ra/campaign/jobs.json
```

## Subcommand protocols

### `/econ-ra campaign start "<objective>"`

Run:
```bash
bash "$SKILL_DIR/scripts/campaign.sh" init "<objective>"
```

Show the returned `campaign_md` path. Remind user to add `.research-work/econ-ra/campaign/jobs.json` to `.gitignore`. Suggest committing `campaign.md` and `decisions.md` so the campaign survives across machines.

### `/econ-ra campaign resume`

Spawn a session-default subagent:
```
Task: [econ-ra:campaign:resume] Import state from reality
model: "session-default"
subagent_type: "general-purpose"

Instructions:
Read prompts/campaign_resume.md for full instructions.

Context: project root is the current working directory.
```

Display the returned summary. Then ask the user (via request_user_input_async (or a concise chat question) or plain text):
> "Want to log any decisions or update campaign.md based on the above?"

If yes, handle with `campaign log` or by asking user to edit campaign.md directly.

### `/econ-ra campaign status`

Run:
```bash
bash "$SKILL_DIR/scripts/campaign.sh" status
```

Pretty-print the returned JSON. If `"exists": false`, tell the user no active campaign was found and suggest `campaign start`.

### `/econ-ra campaign log "<decision>"`

Run:
```bash
bash "$SKILL_DIR/scripts/campaign.sh" log "<decision>"
```

Confirm the entry was appended.

### `/econ-ra campaign job submit <jobid> "<purpose>"`

Run:
```bash
bash "$SKILL_DIR/scripts/campaign.sh" job-add <jobid> "<purpose>"
```

### `/econ-ra campaign job update <jobid> <status> [note]`

Valid statuses: `submitted`, `running`, `succeeded`, `failed`, `oom`, `cancelled`.

Run:
```bash
bash "$SKILL_DIR/scripts/campaign.sh" job-update <jobid> <status> [note]
```

### `/econ-ra campaign job list`

Run:
```bash
bash "$SKILL_DIR/scripts/campaign.sh" job-list
```

### `/econ-ra campaign end`

Run:
```bash
bash "$SKILL_DIR/scripts/campaign.sh" end
```

If the script refuses (active jobs), tell the user which jobs need status updates first. On success, report the archive path.

## Worked example

```
# Day 1 — start campaign
/econ-ra campaign start "Estimate dynamic labor demand model with adjustment costs"
→ .research-work/econ-ra/campaign/campaign.md created
→ User edits campaign.md: fills in "Related paths" and "Open questions"

# Day 1 — run a normal plan-session (unchanged workflow)
/econ-ra tackle @notes/build_gmm_moments.md
... interview → planning → execution (subagents do the work) ...

# Day 1 — log a decision and submit a job
/econ-ra campaign log "Decided to use Rust BFGS wrapper instead of scipy for outer loop"
/econ-ra campaign job submit 4821937 "First pass GMM estimation, 500 bootstrap draws"

# End of Day 1 session — no special action needed

# Day 3 — new session, pick up where we left off
/econ-ra campaign resume
→ session-default reads campaign.md, git log, squeue, recent .out files
→ Returns: "Job 4821937 likely finished (not in squeue). Commits suggest outer loop converged.
   Suggest updating current focus to 'check bootstrap SEs and robustness specs'."

# Day 3 — update job status, log findings
/econ-ra campaign job update 4821937 succeeded "converged in 47 iterations, SE look reasonable"
/econ-ra campaign log "Bootstrap SEs are 20% wider than delta-method — use bootstrap in final tables"

# Day 3 — run another plan-session
/econ-ra tackle @notes/robustness_checks.md
...

# Campaign complete
/econ-ra campaign end
→ Archived to .research-work/econ-ra/history/2025-03-15_estimate_dynamic_labor_demand_model_with/
```
