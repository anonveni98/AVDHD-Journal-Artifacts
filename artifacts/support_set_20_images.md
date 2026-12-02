# Few-Shot Reference Support Set ($N = 20$ Memory Images)

The AVDHD Few-Shot Prototypical Memory-Image Classifier is calibrated on a balanced support set of **10 Benign** clean Windows baselines and **10 Malicious** malware-infected memory dumps.

## Benign Reference Images ($N = 10$)

| Sample ID | Reference Image Name | Class | Description |
| :--- | :--- | :---: | :--- |
| `BENIGN_01` | `Clean_njRAT.dmp` | BENIGN | Clean Reference Image (`Clean_njRAT`) |
| `BENIGN_02` | `DESKTOP-BHAU49S-20261005-092145.dmp` | BENIGN | Clean Reference Image (`DESKTOP-BHAU49S-20261005-092145`) |
| `BENIGN_03` | `DESKTOP-FP0CBD7-20260923-090410.dmp` | BENIGN | Clean Reference Image (`DESKTOP-FP0CBD7-20260923-090410`) |
| `BENIGN_04` | `ShadowHammer_CLEAN.dmp` | BENIGN | Clean Reference Image (`ShadowHammer_CLEAN`) |
| `BENIGN_05` | `Shylock_Clean.dmp` | BENIGN | Clean Reference Image (`Shylock_Clean`) |
| `BENIGN_06` | `TrojanCovter_CLEAN_11.dmp` | BENIGN | Clean Reference Image (`TrojanCovter_CLEAN_11`) |
| `BENIGN_07` | `Poweliks_11.dmp` | BENIGN | Clean Reference Image (`Poweliks_11`) |
| `BENIGN_08` | `URLSnif_WikiLoader_DESKTOP-BHAU49S-20261005-102354.dmp` | BENIGN | Clean Reference Image (`URLSnif_WikiLoader`) |
| `BENIGN_09` | `PlugXzoo.dmp` | BENIGN | Clean Reference Image (`PlugXzoo`) |
| `BENIGN_10` | `AgentTesla.dmp` | BENIGN | Clean Reference Image (`AgentTesla`) |

## Malicious Reference Images ($N = 10$)

| Sample ID | Reference Image Name | Class | Description |
| :--- | :--- | :---: | :--- |
| `MALICIOUS_01` | `ACRStealer_LummaStelaer_ValleyRAT_DESKTOP-TEQHNA3-20261006-093241.dmp` | MALICIOUS | Multi-Threat Stealer/RAT (Lumma/ACR/ValleyRAT) |
| `MALICIOUS_02` | `BumbleBee.dmp` | MALICIOUS | BumbleBee Loader & In-Memory Payload |
| `MALICIOUS_03` | `DarkME_hydra.dmp` | MALICIOUS | DarkME Trojan / Hydra RAT |
| `MALICIOUS_04` | `Emotet-6217dc5a.dmp` | MALICIOUS | Emotet Banking Trojan / Botnet |
| `MALICIOUS_05` | `LokiBot.dmp` | MALICIOUS | LokiBot Credential & Info Stealer |
| `MALICIOUS_06` | `PikaBot_DESKTOP-5NGUJT2-20260924-053038.dmp` | MALICIOUS | PikaBot Initial Access Loader |
| `MALICIOUS_07` | `VIDAR_DESKTOP-FP0CBD7-20260923-101607.dmp` | MALICIOUS | Vidar InfoStealer & Browser Scraping |
| `MALICIOUS_08` | `DarkHydrus.dmp` | MALICIOUS | DarkHydrus APT PowerShell & Injected DLLs |
| `MALICIOUS_09` | `njRAT.dmp` | MALICIOUS | njRAT Dynamic In-Memory Backdoor |
| `MALICIOUS_10` | `wannacry.raw` | MALICIOUS | WannaCry Ransomware & Kernel Exploitation |
