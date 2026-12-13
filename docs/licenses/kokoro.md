# Third-party: Kokoro-82M

Decided 28 Nov 2026. This studio is arthouse. That word describes the films. It does not relicense them, and it does not relicense this repository.

The spoken lines are synthesized with Kokoro-82M v1.0 (hexgrad). The weights are Apache License 2.0:

- https://huggingface.co/hexgrad/Kokoro-82M
- https://www.apache.org/licenses/LICENSE-2.0.txt

Voices used: the English pack in `voices-v1.0.bin` (`am_onyx`, `am_fenrir`, `af_bella`, `bf_alice`, `bm_lewis`, and the British Pam voices chosen per episode). The weights and voice pack are not committed. They live in `src/models` or `$KOKORO_DIR`.

The ONNX runtime is the separate package `thewh1teagle/kokoro-onnx`. Its license is that package's license.

Training-data credits published on the model card, kept here so the notice travels with the repo: Koniwa `tnc` (under 1 hour, CC BY 3.0) and SIWIS (under 11 hours, CC BY 4.0).

The drawings, the code, and the finished films stay all rights reserved unless a file says otherwise.
