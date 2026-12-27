# PhotoCraft Skills

## v0.1.0-dev.61

The skills include Chinese task examples, input checks, recovery steps and review criteria. Verify installation, tool availability and the requested output separately. The CLI and MCP runtime versions are unchanged.

Source dev.60 converges the duplicated execution payload of the 13 domain skills into a single built-in **photocraft-harness** skill: the shared scripts (12 documented entry points and execution-contract JSON) now exist once, and domain skills become thin documentation that routes execution to the harness by name (`HARNESS_DIR`). Repository tests and the sync script are updated for the new layout; target-platform and host acceptance remain open; this is a development release.

Source dev.59 candidate adds a public task session for incremental command plans: one owned instance, fixed task root, separate stage outputs, bound capability identity and fail-closed continuation. Actual headless and signed-desktop five-stage create/revise/close/reopen/save use one instance per mode and preserve prior projects. Full shared ownership and V1 remain open. [Contract](docs/PhotoCraft-Task-Session.md).

Source dev.58 candidate preserves validated serve numeric wire forms and native ID echoes, charges actual aggregate response IDs and validates MCP lifecycle before installation. Healthy stdio/TCP and MCP sessions reuse one process; no GUI launches. Fixed installation and full9.6 remain separate. [Contract](docs/PhotoCraft-Numeric-Wire-Lifecycle.md).

Source dev.57 candidate adds pinned MCP initialize type checks, rejects invalid Unicode before side effects, preserves exact JSON error paths and uses compact UTF-8 stream forwarding. Native extension/metadata modes and large Unicode IDs reuse one process per stream; no GUI launches. Fixed installation and full9.6 remain separate. [Contract](docs/PhotoCraft-Wire-Boundary.md).

Source dev.56 candidate validates MCP/serve stdio launch configuration before input, installation or session startup. Native option compatibility and shared-session saves are tested without GUI launches. Fixed publication and full9.6 remain separate. [Contract](docs/PhotoCraft-Stream-Launch-Preflight.md).

dev.55 candidate: owned desktop aggregate timeout reaches the actual MCP session;12 signed GUI cases pass. Fixed installation and full PC-TX-005 input acceptance remain separate. [Contract](docs/PhotoCraft-Desktop-Aggregate-Supervision.md).

Source dev.54 supervises MCP and command-plan aggregates with per-step acknowledgement, bound child receipts and strict pending-reply handling. [Contract](docs/PhotoCraft-MCP-Aggregate-Supervision.md). Fixed installation and full9.6 remain separate.

Source dev.53 adds step-confirmed serve stdio/TCP batches, bounded aggregate responses and preserved saved checkpoints. [Contract](docs/PhotoCraft-Serve-Aggregate-Supervision.md). Fixed publication and complete9.6 remain separate.

Source dev.52 supervises public serve stdio/TCP, with lazy installation, native authentication and one shared session. Reply or delivery faults quarantine all connections; no replay. [Contract](docs/PhotoCraft-Serve-TCP-Supervision.md). Aggregate interiors and full9.6 remain open.

Source dev.51 adds supervised MCP streaming replies and lazy preflight; serve/TCP and aggregate interiors remain open. [Contract](docs/PhotoCraft-MCP-Stream-Supervision.md).

Source dev.50 enables supervised public `run / batch / convert / droplet` on locked craft.5. Each reply is validated before approving the next operation; unknown results are never replayed. Streaming and nested aggregate acceptance remain open. [Contract](docs/PhotoCraft-Public-CLI-Supervision.md).

Source dev.49 pins maintained CLI craft.5. Actual craft.1 → craft.5 → craft.1 lifecycle and separate owned desktop probes pass. Source regression accepts305 full-suite passes plus the single source-identical post-publication recheck (initial cold-download404 retained). Fixed plugin installation is pending; raw/streaming supervisor integration and full V1 remain open. [Version evidence](docs/evidence/runtime-version/source-validation.json). [Contract](docs/PhotoCraft-Runtime-Version-Transition.md).

Source dev.44 places PSD gate references inside public-schema output observations, preserving required-feature refusal and readonly legacy root-gate compatibility. [Contract](docs/PhotoCraft-Exchange-Protocol-Contract.md).

Source dev.43 rejects integer literals outside the native finite-number range before installation, retaining exact field paths even beyond Python integer-length limits. All13 independent public entries are covered. Internal droplet supervision is packaged as a candidate; public runtime remains craft.1. [Contract](docs/PhotoCraft-Integer-Overflow-Contract.md). Fixed publication acceptance is tracked separately; full V1 remains open.

Source dev.43 packages original-engine droplet supervision as an unactivated runtime candidate, preserving native scratch sessions and JPEG quality semantics. Public runtime remains craft.1. [Design and reproduction](docs/PhotoCraft-Supervised-Droplet-Candidate.md). Streaming, public integration and fixed candidate acceptance remain open.

Source dev.42 packages supervised run/batch/convert candidates and a read-only capability gate. Public runtime craft.1 and public entry behavior remain unchanged; candidate craft.4 is not activated. [Scope and reproduction](docs/PhotoCraft-Supervised-Convert-Candidate.md). Fixed candidate installation and full V1 remain open.

Source dev.41 validates native delivery/checkpoint read-only tool semantics and reports stable recovery fields; parseable JSON alone cannot confirm reopening. Fourteen actual native faults and two healthy paths pass; full candidate and fixed publication validation are recorded separately. [Contract](docs/PhotoCraft-Readonly-Reply-Contract.md). Complete9.6 and V1 remain open.

Source dev.40 adds pre-install argv and strict JSON validation for native run/batch/droplet/convert, preserving valid pinned-runtime formats. Complete entry reply contracts, Harness create/revise and full V1 acceptance remain open.

Source dev.39 rejects invalid alias/command types with field paths and stable recovery fields. Save/export replies must prove their path and warning structure before success or reference binding; unknown replies stop editing. Candidate and fixed-installed native/desktop fault acceptance are recorded separately; full V1 remains open.

Source dev.38 binds verified runtime version/build output/platform and owned desktop version/binary to capability snapshots. Headless and desktop discovery-reply drift stops before the next edit while retaining a saved native checkpoint. Fixed dev.42 acceptance is tracked separately; full upgrade/rollback remains open.

Source dev.37 adds actual flat-export color/ICC/alpha checks and bound provider receipt preservation, with generation usage separate from local editing. [Contract and evidence limits](skills/photocraft-use/references/flat-export.md). Fixed dev.41 RGB8 acceptance is recorded in the plugin evidence.

Source dev.36 adds required PSD feature gates, exact source-bound loss acceptance and fresh PSD reopening. Actual smart-to-PSD loss is refused; explicit accepted loss stays distinct from fidelity. Fixed release/installation acceptance is tracked separately. [Design and usage](docs/PhotoCraft-PSD-Policy-Architecture.md).

Development source dev.36 includes: strict preflight, explicit routing, capability snapshots, recursive preservation, PSD feature observations and filter context contracts. Historical fixed-release evidence keeps its original scope; acceptance of this version is recorded separately from host-model and full V1 acceptance.
Source dev.36 also adds strict parameter and batch checks, saved-mask ownership/state, native text lines/tracking/leading, and explicit accepted font substitutions. Exact overflow/glyph coverage and full V1 acceptance remain open.


The complete PC-DM-004 size-variant contract passes fixed installed first use: padding, crop, resample, editable native/PSD layers, safe-area/size refusal, preserved source and failed stages. [Acceptance architecture](docs/PhotoCraft-Complete-Variant-Contract-Architecture.md). FullV1 remains open.

Turn images, text and layer-design requirements into `.pcraft`, applicable PSD and flat exports.

Current source candidate: `0.1.0-dev.60`; target plugin candidate: `0.1.0-dev.75`; 14 independent skills (13 domain skills + 1 built-in execution harness).

Verified first-use platform: macOS arm64 and Python 3.11+. Pinned runtimes install into the user data directory; skill files stay in their host-loaded directory. These are development releases; complete V1 acceptance and generic Skills CLI installation remain open.

## First use

Invoke **`photocraft-use`** in your host. All execution goes through the built-in **photocraft-harness** skill: set `HARNESS_DIR` to its actually loaded absolute directory, and `SKILL_DIR` to the domain skill directory (for example photocraft-use). Each entry below installs/verifies its locked runtime before invoking it.

<!-- CRAFT_FIRST_USE_START -->
```bash
: "${HARNESS_DIR:?Set to the actually loaded photocraft-harness skill directory}"
python3 -I -B "$HARNESS_DIR/scripts/cli.py" -- --version
python3 -I -B "$HARNESS_DIR/scripts/cli.py" -- commands --json
```
<!-- CRAFT_FIRST_USE_END -->

Read the [editable workflow](skills/photocraft-use/references/workflow.md) for inputs, native projects and targeted revisions. [Setup and skill entry](skills/photocraft-use/SKILL.md) · [version-bound history](RELEASE-HISTORY.md). Command/version queries verify installation and discovery; they do not constitute creative completion.

[First-use navigation evidence](docs/evidence/craft-readme-first-use-navigation-20261007.json).

Fixed installed path acceptance: standalone skills and Art mixed work pass native creation/reopen, targeted revision and export under Chinese-and-space paths; Art also verifies moved delivery. Skills/runtime identities stay unchanged. This is bounded macOS arm64 first-use evidence. [Path acceptance evidence](docs/evidence/craft-fixed-unicode-path-first-use-20261007.json).

Historical source candidate before the fixed release: structurally invalid runtime/Node locks now return local setup diagnostics before runtime writes/downloads. Five candidate native first-use checks pass; published plugin snapshots remain unchanged until separate immutable release acceptance. [Lock diagnostics candidate](docs/PhotoCraft-Lock-Shape-Architecture.md).

Saved-selection source candidate: the independent skill classifies all 49 owned selection/channel commands and carries create/reopen/revision plans. Native checks verify active-selection persistence, named alpha coverage, protected tiles and targeted mask revision. Immutable release and actual installed acceptance remain open. [Technical design](docs/PhotoCraft-Saved-Selection-Architecture.md).

---

Fixed native first-use and complete-command recovery acceptance passed:58 standalone cold installations, ten Art all-domain cold installations, four partial-download SSL EOF recoveries,72 post-save faults, four healthy command revisions and mixed HD revision/recovery/moved delivery. Installed identities remain unchanged. Only domain2.10/8.11 and Art4.10 close; exhaustive2639-command, GUI, model, generic Skills CLI and fullV1 gates remain open. [Version-bound evidence](docs/evidence/codex-native-download-first-use-20261007.json).

Historical candidate observation before fixed acceptance: Native download recovery candidate: up to three read-only attempts discard partial archives. Earlier fixed cold installs failed on SSL EOF; new fixed installed acceptance remains open.

Historical release record: Current standalone source: `0.1.0-dev.19`; native adjustment/mask recipes included; fixed installed acceptance pending; full V1 remains open.

Previous version-bound failed-stage acceptance: plugin dev.17, standalone source dev.15. All58 independent CLI cold starts,24 original-stage native fault cases and37 native scene tests plus6 contracts pass. Art77 bundle upgrade remains open. [Evidence](docs/evidence/codex-failed-stage-first-use-20261007.json).

Fixed domain-client first use: Film plugin dev.16 / source dev.15; Effect/Photo/Vector plugin dev.15 / source dev.14. Codex discovers 58 skills without errors. Actual installed copies pass 24 post-save faults and four healthy public workflows; the published Art engine with the installed Vector client passes six faults. All58 installed identities remain unchanged. Art dev.75 still bundles earlier domain sources; exhaustive command/GUI/model acceptance remains open. [Version-bound evidence](docs/evidence/codex-public-workflow-session-first-use-20261007.json).
Historical release record: Current standalone source: `0.1.0-dev.18`; bounded fixed native gateway first use passes; full V1 remains open.
Previous version-bound protocol recovery acceptance passed: 288 cases across 48 standalone source skills, 24 cases in actual installed copies, four healthy revision cases, and 58 unchanged installed skill identities. See [fixed evidence](docs/evidence/codex-protocol-fault-first-use-20261007.json). Exhaustive command/GUI acceptance and the Art domain-bundle upgrade remain open.

Protocol fault repair candidate: all 12 independently copied skills pass separate empty public-runtime installation and six faulty replies after real native save (72 cases; zero skips). Requests are not replayed; unknown receipts, saved-project reopening and delivery/skill preservation are checked. [Evidence](docs/evidence/protocol-fault-first-use-20261007.json). Fixed installed release and Art bundle upgrade remain separate gates.

Fixed plugin 0.1.0-dev.13 / skills 0.1.0-dev.12 installed revision acceptance passes: isolated Codex discovers all 58 skills without loading errors; this installed domain skill completes the documented cold creation/revision plans, saved-project reopening and non-target preservation. All58 installed digests remain unchanged; current fixed release CI passes. [Fixed revision evidence](docs/evidence/codex-complete-command-revision-first-use-20261007.json). Full command/GUI/model acceptance remains open.

All 12 domain skills pass the paired revision plans when copied alone and installed from separate empty public runtimes (62.759 seconds; zero skips). [Revision evidence](docs/evidence/complete-command-revision-first-use-20261007.json). Fixed installation of the updated snapshot remains a separate gate.

The complete-command entry now includes paired executable creation/revision recipes, explicit selection prerequisites after reopening, and native persisted-state/non-target checks. Each standalone skill includes both JSON plans. [Usage](skills/photocraft-use/references/command-usage.md#7-可执行局部返工--executable-targeted-revision). Full per-command and GUI acceptance remains open.

Previous fixed Codex snapshot first use passes: five plugins / 58 skills discovered, independent public cold runtime installs for all 58 installed skills, four complete-command native samples, Art HD revision/recovery/package checks, unchanged installed digests and fixed release CI. [Evidence](docs/evidence/codex-complete-command-first-use-20261007.json). This remains bounded native acceptance; generic Skills CLI installation and exhaustive command/GUI acceptance are open.

## Complete native command entry

All 12 standalone skills now pass separate empty-runtime installation from locked public CLI archives, followed by native creation, save/reopen, domain assertions and rendered image checks (74.187 seconds; zero skips). [Cold-first-use evidence](docs/evidence/complete-commands-cold-first-use-20261007.json). This verifies this complete-command sample in every skill; exhaustive command/GUI and actual host installation remain separate.

Published development snapshot: skills dev.11 / plugin dev.12; bounded fixed-host first use passed.

All 748 commands now have verbatim parameters, skill routing, and same-session invocation through `commands.py list / describe / check / run`. Live enabled state is checked; the existing 32-operation delivery workflow remains bounded. GUI commands require explicit bridge mode. Complete registry coverage does not establish full command acceptance.

[Architecture and usage](docs/PhotoCraft-Complete-Commands-Architecture.md) · [Complete reference](skills/photocraft-use/references/command-reference.md) · [Runnable example](skills/photocraft-use/examples/commands-advanced.json)

Independent PhotoCraft skills. Implementation is in progress; this repository is not a completed plugin release.

The `photocraft-use` skill contains a self-contained Python 3.11+ bootstrap installer for the pinned maintained macOS arm64 CLI. It verifies the archive and executable, retains license files, atomically installs a new version, and reuses an intact installation without downloading again.

Run tests with `python3 -m unittest discover -s tests -v`. Full creative workflow and host acceptance remain pending.

Normative requirements and implementation tracking: [PhotoCraft plugin OpenSpec](https://github.com/full-aigc-plugins/photocraft-plugin/tree/main/openspec/changes/establish-v1-plugin).

[简体中文](README.zh-CN.md)

The independent skill now includes a scoped native workflow helper for raster assets, editable text, masks, native/PSD exports and immutable size variants. Live tests verify protected pixels and exact PSD roundtrip pixels for the synthetic fixture. Full plugin Harness and host acceptance remain pending.

Development version `0.1.0-dev.1` fixes concurrent first-use/reuse install-lock contention: wait up to 120 seconds, then verify and reuse; timeout preserves installations and never replays editing tasks.

Development version dev.2 includes hash-bound exchange-loss.json with every native delivery. Reports distinguish format losses, observed structure and unknown font/effect fidelity; exported derivatives never replace the retained native project.

## CLI and task skill suite

[PhotoCraft Skill Suite Architecture](docs/PhotoCraft-Skill-Suite-Architecture.md)

| Skill | Purpose |
| :--- | :--- |
| `photocraft-use` | use |
| `photocraft-harness` | built-in execution harness shared by all domain skills |
| `photocraft-cli` | cli |
| `photocraft-cli-setup` | cli setup |
| `photocraft-cli-project` | cli project |
| `photocraft-cli-layers` | cli layers |
| `photocraft-cli-selection` | cli selection |
| `photocraft-cli-masks` | cli masks |
| `photocraft-cli-adjustments` | cli adjustments |
| `photocraft-cli-retouch` | cli retouch |
| `photocraft-cli-text` | cli text |
| `photocraft-cli-resize` | cli resize |
| `photocraft-cli-export` | cli export |

`npx skills add full-aigc-skills/photocraft-skills --skill <skill-name>`

Execution resources live once in `photocraft-harness`; domain skills are thin documentation skills that route through it and still install independently. Commands use `SKILL_DIR` (domain knowledge) and `HARNESS_DIR` (shared execution), the absolute directories actually loaded by the host. User/project `.agents/skills` and plugin-internal/cache layouts are supported; the CLI runtime is installed separately in the user data directory. Each skill was copied alone into all three layouts, including paths with spaces, and its documented script entry points ran `--help`. [Path verification](docs/evidence/installed-skill-paths.json). Existing host caches need an explicit update to receive the corrected documentation.

Version dev.5 adds explicit selection/mask prerequisites for local adjustments and target-layer selection plus distinct brush/clone/healing units. Nine focused task skills each cold-installed only their own copied skill and completed native edits with structural/pixel checks. The full regression passed 36 tests with no skips. [Evidence](docs/evidence/task-skill-first-use.json). This does not prove all 748 commands, complex retouch quality or GUI/model dispatch.

Frozen plugin dev.6 / skills dev.5 pass actual installed single-text-skill Chinese poster cold start and headline revision (1 test, 5.927 seconds). Source and protected pixels remain unchanged, PSD preserves Type text and decodes identically to PNG, unknown layers and missing fonts fail. Human acceptance remains NOT_RUN. [Architecture](docs/PhotoCraft-Chinese-Text-Architecture.md), [evidence](docs/evidence/chinese-text-first-use.json).

Source candidate dev.6 adds explicit protectedRegions for source revisions. Real native RED reproduced unauthorized protected changes being published; the fix rejects them before publication while preserving the source. All 44 tests pass with no skips; a standalone system-Python online single-skill proof passes. Fixed-plugin acceptance remains pending. [Architecture](docs/PhotoCraft-Protected-Region-Architecture.md), [proof](docs/evidence/protected-regions-first-use.json).

Fixed PhotoCraft plugin dev.7 / skills dev.6 and ArtCraft plugin dev.30 / skills dev.26 pass installed native protection/handoff proof; all 58 installed skill hashes remain unchanged. Only the scoped protection tasks are complete; overall implementation and creative acceptance remain incomplete. [Proof](docs/evidence/codex-release30-protected-native-20261006.json).

Historical source-candidate note: Source candidate: the PhotoCraft public workflow now supports brush stroke, clone stamp and healing brush with declared protected regions. A fresh single-skill online-native test passed; fixed release, plugin vendoring and installed-plugin revalidation are pending. See [bounded source evidence](docs/evidence/retouch-workflow-first-use.json).

Fixed PhotoCraft plugin dev.8 / skills dev.7 and ArtCraft plugin dev.31 / skills dev.27 pass installed native retouch/handoff testing (13.260s and 23.264s). All 58 installed skill hashes remain unchanged. Only scoped retouch tasks are complete; the full goal remains incomplete. [Proof](docs/evidence/codex-release31-retouch-native-20261006.json).

尺寸变体增量 / Layout variants: source-bound crop, padding and resampling records, editable role identities, and final-canvas safe-area gates. See `docs/PhotoCraft-Layout-Variant-Architecture.md` and `docs/PhotoCraft-Layout-Variant-Architecture.zh_CN.md`. Native runtime remains 0.2.0; skills development version is 0.1.0-dev.8.

Installed plugin dev.9 / skill source dev.8 supplementary first-use acceptance verifies a layered masked poster, text revision and cover, with independent Pillow decoding of each opaque PSD merged image against all PNG RGB pixels. This is separate from native layer inspection and does not claim live editing in Photoshop. [Acceptance](docs/PhotoCraft-Independent-PSD-Acceptance.md).

Image-only workflow font preconditions: [architecture](docs/PhotoCraft-Font-Preconditions-Architecture.md). Source dev.9 candidate passes public cold native image-only create/revision and independent PNG/PSD checks; actual fixed-plugin revalidation remains pending.

Fixed plugin dev.10 / source dev.9 passes actual Codex 0.153.4 installation and copied-alone image-only cold native acceptance (5.601s). All 58 discovered installed skill hashes remain unchanged. ArtCraft upgraded fixed mixed acceptance remains separate. [Proof](docs/evidence/codex-photo10-fontless-first-use-20261006.json).

Fixed installed matrix Film9 / Effect8 / Photo10 / Vector11 / Art61 passes registered PNG/JPEG Vector→Photo replacement/reuse (1 test), four-domain native first use/recovery/package (3 tests), and all 22 updated Photo/Art single-skill cold CLI starts (190.051s). All 58 installed skill hashes are preserved. SVG mixed input, dynamic transparent sequence and full creative acceptance remain open. [Proof](docs/evidence/codex-release61-vector-photo-first-use-20261006.json).

Source `0.1.0-dev.10` pins maintained CLI `0.2.0-craft.1`. Registered smart placement, replacement and relink collection preserve editable embedded content, transform and masks. Public copied-alone source cold first use passes; immutable installed plugin and Art mixed acceptance remain pending. [Evidence](docs/evidence/smart-public-source-first-use-20261006.json).

Fixed Photo plugin dev.11 / source dev.10 / maintained CLI 0.2.0-craft.1 now passes installed copied-alone smart placement/replacement/relink collection and moved revision (4.633s), PSD independent decoding and fontless regressions (two passes), twelve independent cold starts (51.647s), all 58 installed digests, public archives and four exact-tag CI runs. The default maintained runtime coexists with unchanged official 0.2.0. [Version-bound evidence](docs/evidence/codex-photocraft11-smart-first-use-20261006.json). Art mixed upgrade is verified below; full V1 remains open.

Fixed smart mixed acceptance (2026-10-06): Art plugin dev.70 / source dev.47 / runtime dev.68 and Photo plugin dev.11 / source dev.10 / maintained CLI 0.2.0-craft.1 pass one installed native test (64.957s), ten independent Art cold starts, all 58 installed digest checks, five fixed bundle rebuilds and four exact-commit CI runs. Logo replacement preserves the poster smart transform, mask and non-target layers; affected logo/poster/intro/film rebuild, independent work is reused, twelve film frames are decoded independently, corrupt-frame recovery and moved five-child package verification pass. [Evidence](docs/evidence/codex-artcraft70-smart-mixed-first-use-20261006.json). Full V1, generic Skills CLI, GUI/model dispatch, persistent external links and external PSD fidelity remain open.

Public-workflow reply validation is synchronized in the domain source candidates and has bounded native/Art protocol evidence. Fixed updated domain and Art distributions are still pending. [Candidate architecture](docs/PhotoCraft-Complete-Commands-Architecture.md) · [Evidence](docs/evidence/public-workflow-session-candidate-20261007.json).

Failed-stage candidate: public workflows retain original native staging paths, dependency hashes, last submitted requests and completed receipts; replay is prohibited. Fixed releases and installed-host acceptance remain open. [Architecture](docs/PhotoCraft-Failed-Stage-Architecture.md).

Fixed domain failed-stage first use passes: Film plugin18/source16 and other domain plugins17/source15; five plugins/58 skills without loading errors; all58 independent empty-runtime CLI starts (417.646s); actual installed24 post-save faults reopen product-retained original projects and dependencies; four healthy native creation/revision cases pass. All installed identities and16 fixed plugin CI runs pass. Source repositories have no CI runs, only local regression. Only domain OpenSpec3.12 closes; Art77 bundles older domain sources, task4.9 and fullV1 remain open. [Evidence](docs/evidence/codex-failed-stage-first-use-20261007.json).

Fixed installed scene matrix passes37 native scenarios and6 contract checks with zero skips. The Photo fixture now resolves the maintained native version from the installed skill lock; the CLI and installed skills are unchanged. [Evidence](docs/evidence/codex-failed-stage-first-use-20261007.json).


Candidate complete-command inner JSON fix: nonfinite values, overflow and duplicate keys now retain unknown receipts before binding results. All nine real post-save fault classes pass with original reopen; this is candidate-source evidence, fixed releases and installed-copy acceptance are pending. Complete per-command/GUI acceptance stays open.

## Desktop installation component (source candidate)

The 48 standalone domain skills now have their own pinned official desktop installers. See the [installation architecture](docs/Craft-Desktop-First-Use-Architecture.md) and [48-skill installation evidence](docs/evidence/craft-desktop-source48-first-use-20261007.json). Existing release-tag skill copies do not yet contain this candidate component. Desktop startup, GUI edits/save/reopen and complete command execution remain open acceptance gates.

Source candidate now includes owned standalone desktop startup: 48/48 single-skill cold GUI save/reopen and cleanup cases passed. See [runtime evidence](docs/evidence/craft-owned-desktop-first-use-20261007.json). Fixed-release installation and complete command execution remain open.

Command-plan JSON source candidate: duplicate keys are rejected before installation and output creation. All 13 domain skills pass standalone-copy rejection and valid-plan checks. Three focused tests pass; fixed-plugin publication and installed acceptance remain NOT_RUN. [Evidence](docs/evidence/command-plan-json-candidate-20261007.json).

Fixed strict-plan installed verification passes: 64 CLI probes, 324 duplicate-key rejections across54 independently copied installed domain skills, 54 unique-plan structure checks and four cold native save/reopen/render samples. All64 installed skill hashes remain unchanged. Only the bounded strict-plan publication gate closes; generic Skills CLI, Art domain-bundle upgrade, exhaustive contexts and fullV1 remain open. [Evidence](docs/evidence/command-plan-json-fixed-first-use-20261007.json).

Six scenario directory examples were corrected across the four domains; this package’s runtime identity matches every bundled runtime lock. Native CLI archives are unchanged.

Fixed installed own-directory acceptance passes for the updated scenario skills; 64 host identities match. Complete V1 remains open. [Evidence / 证据](https://github.com/full-aigc-plugins/photocraft-plugin/blob/main/docs/evidence/craft-scenario-paths-fixed-first-use-20261008.json).

Fixed PhotoCraft plugin dev.35 / source dev.33 passes 64 installed skill identities/discovery, and 13 fresh standalone Photo public cold native save/reopen/targeted revision/error cases plus CLI command/parameter queries. The other 51 cold records are retained byte-identical historical runs. Full V1 remains open. [Fixed saved-selection evidence](docs/evidence/photocraft-saved-selection-fixed-first-use-20261008.json).

Independent-install dependency boundary: current byte-identical cold-install records and 128 new fixed-copy bootstrap/CLI failure checks qualify four domain SK-002 requirements. Art and generic Skills CLI installation stay open. [Design and evidence](docs/Craft-Independent-Setup-Boundary-Architecture.md).

Current fixed protocol-reference release matrix (Film/Effect dev.37, Photo dev.36, Vector dev.34, Art dev.107) passes actual isolated Codex installation/discovery of 64 skills, 16 installed authority-file digest checks, and 64 independent public CLI probes using five fresh domain caches. Historical native scene proof is reused only for byte-identical skills; full V1 remains open. [Fixed release evidence](docs/evidence/craft-protocol-authority-fixed-first-use-20261008.json).

[Read-only delivery verification](docs/PhotoCraft-Delivery-Integrity-Architecture.md) checks every manifest file before revisions; same-name replacement invalidates the prior integrity result. Fixed plugin38 qualification remains separate.

Historical supervised-run runtime candidate (internal modules packaged in dev.42; public runtime unchanged): an explicit acknowledgment boundary in the maintained native CLI stops later commands after invalid replies while retaining the original trusted-local session. Public `cli.py` and runtime `0.2.0-craft.1` remain unchanged; fixed installation, batch/droplet and streaming acceptance are open. [Candidate design and reproduction](docs/PhotoCraft-Supervised-Run-Candidate.md).

The historical batch runtime candidate (modules packaged in dev.42; public runtime unchanged) binds native input/action plans and acknowledges each file operation, with legacy stdout preserved for healthy batches. Public runtime integration and fixed-install acceptance remain open. [Batch candidate](docs/PhotoCraft-Supervised-Batch-Candidate.md).

Checkpoint recovery candidate: hash-bound saved-project forks and explicit Harness recovery revisions; full recovery acceptance remains open. [Contract](docs/PhotoCraft-Checkpoint-Recovery.md).

## 场景技能开发候选

已增加 6 个领域场景技能及 1 个内嵌编辑器入口。详见 [场景目录](docs/scene-skills.md)。本地未发布候选，不代表全部场景的创作质量已验收。

## 场景操作手册

新增 `photocraft-scenario-playbooks`，包含 50 条具有实际命令、参数和结果检查的原创场景，覆盖修复、影调、人像、商品、版式和交付。入口见 [场景技能](skills/photocraft-scenario-playbooks/SKILL.md)。命令存在性已依据官方 Windows CLI 0.9.0 目录核对，完整场景效果仍需逐项运行与看图验收。

## main导出预设工作流 / main export presets

新增[预设到实际JPEG交付](skills/photocraft-scenario-playbooks/references/main-export-presets.md)：真实Codex宿主同会话执行四个预设方法，映射到320×240 JPEG并核对母版不变。仅适用于支持对应方法的main候选；持久化和中文字体分别验收。

The main-candidate guide maps named JPEG settings to the actual export command. Native Codex host calls, same-session editing and JPEG dimensions were checked; persistent reload and Chinese UI fonts have separate acceptance states.


## 老照片修复分阶段操作候选 / Staged restoration candidate

完善[老照片修复技能](skills/photocraft-restore-old-photo/SKILL.md)：独立包含具体CLI/MCP方法与参数、局部修补检查点、可选全局调色和原层核验；复用既有old-photo-conservative流程，不增加场景计数。合成损伤检查与真实照片质量、MCP业务及同画面同步分别记录，冻结基础技能版本不变。

The batch image delivery skill now includes an original PhotoCraft CLI contact sheet workflow: embedded image layers, editable filename captions, aspect-preserving placement and pagination. macOS synthetic inputs were exercised; Windows native CLI and Codex shared-editor acceptance passed for synthetic fixtures; real-photo quality and other hosts remain pending.
