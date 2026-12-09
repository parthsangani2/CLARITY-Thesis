# CLARITY: generated experimental summary

Dataset SHA256: 760f6a54019189ed83e8909b4ccf008736b700ff2925589d8475eca4c6965e58

Primary seed: 42. Descriptive results, not final scientific interpretation.

## RQ1

LR_plain_raw: ROC-AUC 0.7706, AP 0.5739, Brier 0.1228, log loss 0.4026.

RF_plain_raw: ROC-AUC 0.9358, AP 0.8187, Brier 0.0793, log loss 0.2661.

constant: ROC-AUC 0.5000, AP 0.1997, Brier 0.1598, log loss 0.4999.

## RQ2: raw indicator effects

LR_flags_raw: ΔBrier -0.0386 (95% paired CI -0.0481 to -0.0295), ΔAUC 0.1285.

RF_flags_raw: ΔBrier -0.0012 (95% paired CI -0.0044 to 0.0021), ΔAUC 0.0004.

## RQ3: sigmoid effects

LR_plain_sigmoid: ΔBrier 0.0000 (95% paired CI -0.0009 to 0.0009), ΔECE10 -0.0023.

LR_flags_sigmoid: ΔBrier 0.0000 (95% paired CI -0.0004 to 0.0005), ΔECE10 0.0017.

RF_plain_sigmoid: ΔBrier -0.0024 (95% paired CI -0.0063 to 0.0017), ΔECE10 -0.0248.

RF_flags_sigmoid: ΔBrier 0.0006 (95% paired CI -0.0025 to 0.0039), ΔECE10 -0.0124.

## RQ4: 30% masking, mean change across three masks

LR_plain_raw: ΔAUC -0.0321, ΔBrier 0.0109.

LR_plain_sigmoid: ΔAUC -0.0321, ΔBrier 0.0113.

LR_flags_raw: ΔAUC -0.1913, ΔBrier 0.1872.

LR_flags_sigmoid: ΔAUC -0.1913, ΔBrier 0.1818.

RF_plain_raw: ΔAUC -0.0876, ΔBrier 0.0383.

RF_plain_sigmoid: ΔAUC -0.0876, ΔBrier 0.0511.

RF_flags_raw: ΔAUC -0.1243, ΔBrier 0.0728.

RF_flags_sigmoid: ΔAUC -0.1243, ΔBrier 0.0839.

## RQ5: group sizes and observed outcome rates

0: n=652, BAD rate=0.0951

1–2: n=424, BAD rate=0.3679

3+: n=116, BAD rate=0.1724

## RQ6: 10% queue capture by model and rule (descriptive)

LR_flags_raw: random 10.0%, highest risk 13.5%, missingness 6.8%, borderline 36.8%, combined 34.6%

LR_flags_sigmoid: random 9.9%, highest risk 13.4%, missingness 6.7%, borderline 35.1%, combined 34.3%

RF_flags_raw: random 10.0%, highest risk 14.6%, missingness 8.1%, borderline 31.7%, combined 33.3%

RF_flags_sigmoid: random 9.9%, highest risk 14.5%, missingness 9.7%, borderline 33.9%, combined 34.7%

## RQ7: inspect Table 13 for coverage, remaining errors and threshold sensitivity; Table 14 for resources.

## Phase 4 supplementary diagnostics: missingness-only baseline, feature associations and review robustness are exploratory follow-ups to Phase 3, not independent confirmatory evidence.

## Limitations: historical granted loans, single dataset, unknown natural missingness mechanism, no real reviewer or prospective lending validation. No positive result is required. Review differences, five-seed stability, and uncertainty before any scientific claim.