# VisionPsy submission checklist (prepared 2026-12-26, window not open)

## Verified rules (official page https://dorahacks.io/hackathon/visionpsy/detail, read 2026-12-26)
- Online, submit on DoraHacks **11 Jan 2027 12:00 UTC → 17 Jan 16:00 UTC**
  (Beijing 11 Jan 20:00 → 18 Jan 00:00). Judging 18–19 Jan.
- Early start allowed: team, plan, test VisionPsy2, datasets, prototype before
  11 Jan. During the window: build new or meaningfully improve; **cannot submit
  an earlier project unchanged** — disclose what pre-existed vs built in-window.
- Three tracks, one shared prize pool: 01 Everyday apps / 02 Computer use /
  03 Fine-tuning for games. **We pick 01.**
- Prizes: 1st 1,250 / 2nd 750 / 3rd 500 USDT + Community Reach 250 USDT
  (public link of someone trying/feedback + what you learned; likes alone don't
  decide). Host/organiser bonuses irrelevant (online only).
- Must use QVAC VisionPsy2 (850M recommended, 490M allowed); other models/tools
  allowed additionally. Show what VisionPsy2 saw, how the app used the answer,
  what happened next, and any human correction.
- Deliverables: DoraHacks Build with (1) project description — who it helps,
  what was reused, what was built/improved in-window; (2) **demo video ≤2 min**,
  public link (YouTube recommended), task start-to-finish incl. one tricky case;
  (3) public repo link (GitHub/GitLab/Bitbucket) with setup+run commands, device,
  model version, prompt, what each tool did; (4) results (RESULTS.md in repo):
  for Everyday apps three examples incl. one blurry/incomplete/confusing, each
  with image, expected, original model answer, final result, corrections marked.
- Form questions: model setup, where results live, one difficult case for Research.
- Judging /100: task completion 40, VisionPsy2 contribution 25, reproducibility
  20, difficult cases 10, demo clarity 5. Tie → task, then reproducibility.
- Payout: USDT prizes stated; chain/timing/KYC not specified on the page —
  confirm with organisers if placed (mainland cash-out unverified, same as Bytex).
  No entry fee found; registration on DoraHacks page.
- Safety: fictional/permissioned examples only, no personal data or keys in
  code/video/results. (Computer-use track extra rules don't apply to us.)

## Model facts (official repo github.com/tether-ai-research/qvac-visionpsy2)
- VisionPsy2-850M / 490M, fine-tuned from Qwen3.5-0.8B, stock Transformers
  (`AutoModelForImageTextToText`, no trust_remote_code), Apache 2.0.
- Requires Python ≥3.10, transformers ≥5.9, PyTorch ≥2.4, torchvision.
  Image before question, `enable_thinking=False`.
- GGUF builds (q4_k_m-imat recommended) for llama.cpp / QVAC SDK — lighter
  local path (~578MB 4-bit 850M) if RAM is tight.
- Claimed strengths: DocVQA 95.6 / OCRBench 87.5 (850M) — document extraction
  is the model's home turf, hence InvoiceSnap over pet-photo scoring.

## Project choice
**InvoiceSnap (Track 01)** over pet-photo scoring: document/OCR is VisionPsy2's
strongest suit; output is objectively checkable (sums must balance to 0.00),
which scores on task completion (40) + difficult cases (10) and gives honest
failure material. Reuses Ji Builds ProfitRecon reconciliation + sample-first
service motion. Pet scoring is subjective and would waste the model's strength.

## Checklist
- [ ] Register on DoraHacks VisionPsy page (account exists) — before 17 Jan 16:00 UTC
- [ ] In-window (11–17 Jan): run real VisionPsy2-850M (or 490M/GGUF if RAM-bound)
      on all 3 samples; record verbatim answers in RESULTS.md
- [ ] In-window improvement to disclose: correction flow (flag → human fix →
      ledger row), maybe rotated-photo sample #4
- [ ] Public GitHub repo under liu757ji-spec (push this folder; README setup/run)
- [ ] Demo video ≤2 min, public YouTube link, plays without login
- [ ] Submit Build in window: description (reused vs in-window), +Video, +GitHub
      Repo, results path, 3 form answers; AI assistance disclosed
- [ ] Optional Community Reach: public post + one real user/feedback link

## Video script outline (≤2:00, English voiceover, burn subtitles)
- 0:00–0:15 Hook: "Supplier invoices arrive as photos. Retyping them is where
  profit goes to die." Show messy phone-photo invoice.
- 0:15–0:45 Clean case: run InvoiceSnap, VisionPsy2 reads it locally, fields
  appear, checks pass, ledger CSV row. Overlay: model + device + "offline".
- 0:45–1:20 Tricky case (blurry): model misreads a digit → validator flags
  "62.12 != total" → one-field human correction → row accepted. This is the
  honesty shot judges reward.
- 1:20–1:45 Confusing layout (INR cash memo, total first): extraction + checks.
- 1:45–2:00 Close: what VisionPsy2 contributed, what code guarantees, repo link.
