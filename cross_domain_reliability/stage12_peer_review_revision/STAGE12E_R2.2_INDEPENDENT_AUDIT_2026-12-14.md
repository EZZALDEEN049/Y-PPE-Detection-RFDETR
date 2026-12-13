# Independent audit of Reviewer 2, Comment 2 (R2.2)

Date: 14 December 2026  
Repository: EZZALDEEN049/Y-PPE-Detection-RFDETR  
Branch: revision/stage12  
Disposition: **EXPERIMENTALLY UNFULFILLED; SCOPE AND LIMITATION DISCLOSED**

## 1. Original reviewer request

The reviewer questioned whether a single YOLO11m architecture is sufficient to support claims about cross-domain reliability across PPE detection systems and asked for evidence beyond one detector family.

## 2. Evidence inspected

- G06 §2.1 Study design and §4.1 Limitations.
- G07 response R2.2.
- Stage 12 R2.2 architecture-comparison gate dated 9 December 2026.
- Stage 5 RF-DETR S17 checkpoint-recovery audit dated 9 December 2026.
- Stage 12D readiness, Stage 12D.1c GPU protocol, and the 9 December Colab GPU-allocation record.
- Available Drive search results for newer RF-DETR run metrics, run_manifest_post, and final last_ema.pth artifacts.

## 3. Current experimental evidence

G06 §2.1 accurately states that the final held-out experiment includes only six completed YOLO11m runs (three seeds per source domain) and that no architecture-comparison claim is made. G06 §4.1 explicitly states that the original plan considered RF-DETR but no completed RF-DETR runs were available for the final held-out analysis or completed during revision.

The recovered Stage 5 RF-DETR S17 audit documents one canonical Y-PPE attempt reaching logged epoch index 49, with validation logs only. The folder lacked the required final last_ema.pth and run_manifest_post. Two earlier attempts were separate interrupted runs and must not be merged with the canonical attempt. The orchestrator record at that audit date listed the remaining five RF-DETR runs as pending. None of these records constitutes a completed second-architecture evaluation.

The 9 December user-provided NVIDIA-SMI screenshot confirms a Tesla T4 was allocated to the active Colab session. It does not establish the PyTorch CUDA runtime, FP16 kernel, package compatibility, training-only smoke, or completion of the six-run RF-DETR matrix. The Stage 12D readiness protocol retains the research-training gate pending those checks and the common held-out evaluator. The architecture gate remains HOLD_RESEARCH_TRAINING.

No newer completed RF-DETR run manifest, final EMA checkpoint, or held-out prediction/evaluation artifact was found in the accessible GitHub tree and Drive searches conducted for this audit. This is a bounded search result, not proof that no external copy exists.

## 4. Manuscript and response alignment

G06 is explicit that the results are limited to YOLO11m, two filtered datasets, and three seeds per source domain. It states that architecture-independent transfer degradation is not established. G07 R2.2 accurately says that the additional architecture experiment was not completed and that the scope limitation is not a substitute for the requested experiment.

The G07 response is appropriately classified as experimentally unfulfilled rather than addressed. It does not claim that a single-architecture limitation statement satisfies the request for cross-architecture evidence.

## 5. Audit decision

- R2.2: **Experimentally unfulfilled; scope and limitation disclosed.**
- No additional architecture training or test inference was launched.
- Do not mark R2.2 addressed until a second-architecture comparison has completed under a frozen, compatible evaluation protocol, or the author explicitly elects to retain the current scope-limited submission and accept the reviewer risk.
- The existing interrupted RF-DETR S17 checkpoints remain provenance/recovery candidates, not completed comparative evidence. Do not run the old Stage 5 orchestrator because its RF-DETR path renames an incomplete run and starts a fresh run rather than resuming the RF-DETR checkpoint.
- No G06 or G07 content change was required for this audit; current statements match the accessible evidence.
- Next reviewer comment in sequence: R2.3 (dataset category mapping and labeling consistency), already closed within the evidence limits documented in the R1.2/R2.3 audit.