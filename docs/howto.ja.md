# How-To ガイド：`s66-mk-skills` の使いこなし方

[English Version](./howto.md)

このガイドでは、`s66-mk-skills` に含まれる全16スキルの全体像、開発ライフサイクルに沿った連携方法、シーン別の実践レシピ、使い込むためのコツをまとめています。

詳しい動作、出力先、承認条件は、各スキルの `SKILL.md` を参照してください。

---

## 1. 全体像：16スキルの役割とつながり

各スキルは「情報の正本（Source of Truth）」が重複しないよう責務が分離されています。仕様・設計・QA・タスク・実装履歴をそれぞれの定位置で管理することで、ドキュメントの陳腐化や矛盾を防ぎます。

- **設計書から仕様書への参照**には、要求IDまたは識別できる要件名・見出しを使います。生成する設計書には仕様書のパス・URL・リンクを書きません。設計書同士のリンクは可能です。
- **QA成果物・不具合記録から仕様書や設計書を参照**するときも、ファイルパスリンクではなく、該当するIDや識別できる見出し・説明を使います。
- **検証レポート・統合監査レポート**にはリポジトリ内の証拠位置を記載できますが、仕様書や設計書の正本側に相互パスリンクを挿入しません。
- **テスト設計・実行・恒久自動テストの分離**: `mk-qa` はテスト設計と計画カバレッジ、`mk-tester` は稼働中のWeb/APIに対する既存ケースの実行と結果サマリ、`mk-implement` は恒久的な自動テストコードを担当します。QAの設計状態（`Confirmed`/`Needs clarification`/`Retired`）と実行判定（`PASS`/`FAIL`/`BLOCKED`/`SKIPPED`/`INCONCLUSIVE`）を混同しません。

```mermaid
flowchart LR
    Idea["mk-idea<br/>(ideas/&lt;slug&gt;/)"] --> Spec["mk-spec<br/>(docs/spec/ 要求入力)"]
    Spec -- "Level 3 で取り込み" --> Design["mk-design<br/>(docs/design/ 唯一の正本＋CHG-*)"]
    Design -- "正本＋CHG-*" --> QA["mk-qa<br/>(docs/qa/)"]
    Design -- "正本＋CHG-*" --> Impl["mk-implement<br/>(コード・テスト・Git)"]
    QA -. "TC-ケースをテスト実装へ活用" .-> Impl
    QA -. "既存のTC-ケース" .-> Tester["mk-tester<br/>(docs/qa/executions/)"]
    Impl -. "稼働中のWeb/API対象" .-> Tester
    Tester -. "FAIL時の不具合候補" .-> Fix
    Tester -. "曖昧・不備ケースの差し戻し" .-> QA
    Impl --> Review["mk-review<br/>(インライン既定)"]
    Review --> Verify["mk-verify<br/>(docs/verify/)"]
    Design -. "正本（DES/FR/AC）の証拠" .-> Verify
    QA -. "テスト設計の証拠" .-> Verify
    Review -. "修正候補" .-> Master
    Verify -. "不足・矛盾の対応候補" .-> Master
    Fix["mk-fix<br/>(docs/issues/)"] -. "原因に応じてルーティング" .-> Spec
    Fix -.-> Design
    Fix -.-> Impl
    Fix -. "回帰テスト設計" .-> QA
    Fix -. "修正後の実機再テスト" .-> Tester
    Reverse["mk-reverse<br/>(docs/reverse/)"] -. "根拠付き引き継ぎ" .-> Spec
    Reverse -.-> Design
    Reverse -.-> QA
    Reverse -. "タスク候補・承認後登録" .-> Master
    Master["mk-master<br/>(tasks/)"] -. "次の作業・スキルの提案" .-> Spec
    Master -.-> Design
    Master -.-> QA
    Master -.-> Impl
    Master -.-> Fix
    Agents["mk-agents<br/>(AGENTS.md)"] -. "開発規約" .-> Impl
    Integrate["mk-integrate<br/>(docs/integration/)"] -. "横断整合性の指摘 (INT-F*)" .-> Master
    Audit["mk-project-audit<br/>mk-dependency-audit<br/>mk-security-review"] -. "指摘事項 (PAUD / DAUD / SEC)" .-> Master
```

### 成果物・ID チートシート

| スキル | 役割（情報の正本） | デフォルト出力先 | 管理ID | コード変更 |
| :--- | :--- | :--- | :--- | :--- |
| **mk-reverse** | 既存コードの段階的・根拠付き解析、現行構造の復元、各mkスキルへの引き継ぎ | `docs/reverse/` | `REV-FR-0001`, `REV-DES-0001`, `REV-Q-0001`, `REV-CON-0001` | しない（解析成果物のみ） |
| **mk-idea** | アイディア出し・構想の壁打ち記録 | `ideas/<slug>/` | `IDEA-001`, `DEC-001` | しない |
| **mk-spec** | 要求・変更要望の過不足ない整理（`mk-design` へ渡す確定インプット。取り込み後は下流スキルから既定参照しない）、設計着手判定 | `docs/spec/<feature-name>.md` | `FR-001`, `NFR-001`, `UC-001`, `AC-001`, `Q-001` | しない |
| **mk-design** | **プロジェクト唯一の正本**（現行の振る舞い・契約・統合済み `FR-*`/`AC-*`・構成図・データモデル・ADR）＋変更差分 `CHG-*` 発行、単独の技術調査（research） | `docs/design/`（技術調査: `docs/design/research/RES-NNNN.md`） | `DES-AREA-001`, `CHG-0001`, `ADR-0001`, `RES-0001`（`FR-*`/`AC-*` を保持） | しない（承認時のPoCは `research/RES-NNNN/poc/` に隔離） |
| **mk-implement** | 正本 `docs/design/`（＋対象 `CHG-*`）に基づく機能実装・自動テスト作成・検証 | リポジトリのコード・テスト | `CHG-NNNN`, `DES-*`, `FR-*`/`AC-*`, `TC-*` を参照 | **する** |
| **mk-qa** | 正本 `docs/design/`（＋対象 `CHG-*`）に基づくテスト方針・シナリオ・ケース・要求カバレッジ | `docs/qa/` | `SC-AREA-001`, `TC-AREA-001`, `QA-REF-001`, `QA-Q001` | しない（テスト実行・テストコード作成もしない） |
| **mk-tester** | 既存 `mk-qa` ケースの稼働中 Web UI / HTTP API に対する実行 | `docs/qa/executions/<run-id>/report.md`、ローカル詳細は `.runner/<run-id>/` | `RUN-<PREFIX>-<YYYYMMDDhhmmss>`（UTC） | しない（テスト設計変更・恒久テストコード作成もしない） |
| **mk-review** | Git差分・コード・設計の根拠付き品質レビュー、重大度別指摘と修正提案 | チャット内インライン既定（任意で `docs/review/REV-NNN.md`） | `REV-F001`（報告書内の指摘ID） | しない（報告書のみ） |
| **mk-verify** | 正本 `docs/design/`（`DES-*` / `FR-*` / `AC-*`）を主軸とした実装・QA・タスクへの静的トレーサビリティ検証 | `docs/verify/VER-NNN.md` | `V-R001`（報告書内の要件行）, `VER-F001`（指摘ID） | しない（報告書のみ） |
| **mk-fix** | バグ調査・原因特定・承認ゲート付き修正計画 | チャット内インライン既定（任意で `docs/issues/<id>/`） | `BUG-001`（または既存ID） | しない（委譲する） |
| **mk-master** | エピック・タスク・依存関係・セッション引き継ぎ | ルートの `tasks/`（既定） | `EPIC-0001`, `TASK-0001`, `DEC-0001` | しない |
| **mk-agents** | AIコーディングエージェント向けプロジェクト規約・ローカル `.developer` オンボーディング | `AGENTS.md`（承認時のみ `.gitignore` 済み `.developer`） | — | しない |
| **mk-project-audit** | 構成・規約・`.gitignore`・現行ファイル機密監査 | `docs/audit/project-audit.md` | `PAUD-001` | 承認済みの `fix` のみ（機密は提案のみ） |
| **mk-dependency-audit** | 脆弱性（OSV/NVD）・ライセンス・依存更新監査 | `docs/audit/dependency-audit.md` | `DAUD-001` | 承認済みの `fix` のみ |
| **mk-security-review** | ローカルIaC・Web API・モバイルのセキュリティ監査 | `docs/security/` の `security-review.md`、`threat-model.md`、`security-test-plan.md` | `SEC-001`, `ST-001` | 個別承認済みのローカル `fix` のみ |
| **mk-integrate** | チーム開発におけるコード・設計・用語・ライブラリ選定の横断整合性監査 | `docs/integration/reports/INT-NNN.md`、`docs/integration/findings.md` | `INT-01`〜`INT-07`（分類）, `INT-F001`（指摘ID） | しない（報告書・台帳のみ） |

`mk-review` の `REV-F*` は `mk-reverse` の `REV-FR-*` 等とは別の名前空間です。`mk-verify` の「Aligned (static)」は静的証拠の整合を意味し、テスト成功や実行時の正しさを保証しません。

`mk-master` は、明示指定があるか、既存の正本である場合はルートの `issues/` を使います。`tasks/` と `issues/` が両方ある場合や、旧 `doc/master/` がある場合は、書き込む前に正本を確認します。

---

## 2. 段階導入のおすすめ（最初から全部使わなくてOK）

規模やフェーズに合わせて、必要なセットから使い始めるのがコツです。

- **ステップ1：最小スタートセット（3〜4スキル）** — `mk-agents` + `mk-design`（要件が曖昧な場合は先に `mk-spec`）+ `mk-implement`
  - リポジトリ規約を整え、`docs/design/` に現行の正本と `CHG-*` 差分を作ってから実装・検証します。要件の整理や質問出しが必要な新機能では、先に `mk-spec` で Level 3 まで詰めてから `mk-design` へ取り込みます。
- **ステップ2：チーム・中規模開発セット（7スキル）** — `mk-agents`, `mk-spec`, `mk-design`, `mk-implement`, `mk-qa`, `mk-fix`, `mk-master`
  - 要求整理（`mk-spec`）→ 単一正本化と変更差分（`CHG-NNNN`）→ テスト設計、根拠あるバグ調査、バックログ運用までを一貫管理。
- **ステップ3：フル活用セット（全16スキル）** — 上記 + `mk-idea`, `mk-reverse`, `mk-tester`, `mk-project-audit`, `mk-dependency-audit`, `mk-security-review`, `mk-review`, `mk-verify`, `mk-integrate`
  - 0→1の企画検討、既存コードの引き継ぎ、稼働中Web/APIのQAケース実行、定期的な品質・依存関係・セキュリティ監査に加え、コード・設計レビュー、成果物間の整合性確認、横断的な統合監査まで網羅。

何を使うか迷ったら `mk-master` に相談し、目的が明確なら専門スキルを直接呼びます。`mk-master` は次の作業やスキルを提案しますが、他スキルの自動実行は前提にしません。

---

## 3. シーン別・実践レシピ

### シーンA：新規プロジェクトの立ち上げ（0 → 1）

1. **ぼんやりした構想を広げる（`mk-idea`）**
   > 「`mk-idea` で、ローカルのメモを整理するCLIツールのアイディア出しをしたい」
   - 対話で方向性を絞り、固まったら「`mk-spec` への引き継ぎ資料を作って」と依頼します。
2. **設計着手できる仕様に詰める（`mk-spec`）**
   > 「`ideas/note-cli/handoff-to-mk-spec.md` を元に `mk-spec` で仕様をまとめて」
   - `Q-001 [高]` などの重要質問に回答し、判定が **Level 3（設計着手可能）** になるまで磨きます。
3. **エージェント向け規約を作る（`mk-agents`）**
   > 「リポジトリを確認して `mk-agents` で `AGENTS.md` を作成して」
4. **設計書を作成する（`mk-design`）**
   > 「`docs/spec/` を元に `mk-design` で新規設計して」
   - 提案された設計構成を確認・承認すると、`docs/design/` 一式と初回変更履歴 `CHG-0001` が作成されます。
5. **タスク整理（`mk-master`）とテスト設計（`mk-qa`）**
   > 「`mk-master` で正本設計書（`docs/design/`）と `CHG-0001` から初期タスク案を出して」
   > 「`mk-qa` で `docs/design/` を元に `docs/qa/` にテスト方針とテストシナリオを設計して」
6. **実装と検証（`mk-implement`、必要に応じて `mk-tester`）**
   > 「`mk-implement` で `CHG-0001` を設計書と `docs/qa/` に沿って実装して」
   - ビルド・テスト結果を確認します。稼働中の Web UI / HTTP API に対して `mk-qa` のケースを実行する場合は、`mk-tester` で `docs/qa/executions/<run-id>/report.md` に結果のサマリを残せます。コミットやプッシュを行う場合は、必要な Git 操作を明示的に指示します。
7. **レビューと整合性確認（`mk-review`、`mk-verify`）**
   > 「`mk-review` でGit差分をレビューして（コードは変更しないで）」
   > 「`mk-verify` で要件・設計・実装・QA・タスクの整合性を確認して」
   - レビュー・検証レポートは実際のテスト実行結果の代替にはなりません。

---

### シーンB：既存プロジェクトへの途中導入

1. **現状の規約を言語化する（`mk-agents`）**
   > 「このリポジトリの構成・コマンド・規約を調べて `AGENTS.md` を作成して」
2. **現状の健康診断を行う（監査系3スキル）**
   - 構成・機密・Git衛生：「`mk-project-audit` でプロジェクト監査をして」
   - 依存関係・CVE・ライセンス：「`mk-dependency-audit` で依存関係の監査をして」。OSV/NVD照合に限らず、レジストリやライセンス情報の取得など、外部通信には事前承認が必要です。承認しない場合はローカル情報で確認し、情報鮮度の制約を報告します。
   - セキュリティ・IaC：「`mk-security-review` でローカルのセキュリティレビューをして」
3. **見つかった課題をバックログ化する（`mk-master`）**
   > 「`docs/audit/` と `docs/security/` の指摘（`PAUD-*`, `DAUD-*`, `SEC-*`）から対応タスク候補を `mk-master` で整理して」
   - 提案された候補のうち、対応するものだけを承認して `tasks/backlog.md` に登録します。

---

### シーンB-2：仕様書・設計書が不明な既存プロジェクトの引き継ぎ（`mk-reverse`）

ソースコードしかない、または文書の信頼性が分からない場合は、監査や実装に入る前に **`mk-reverse` で現行状態を把握する**のがおすすめです。既存の `docs/wiki/` は参照するだけで、削除・上書きしません。

1. **静的解析から始める**
   > 「`mk-reverse` の `initial` モードでこのリポジトリを段階的に解析して。主要機能・API・DB・インフラ・テスト・外部連携を根拠付きで整理し、未解析範囲も明示して」
   - 原則としてコードや実環境は変更せず、ビルド・テスト・アプリ起動も自動実行しません。
   - 大規模なリポジトリは重要機能単位で段階的に完了させます。
2. **解析結果をレビューする**
   - `docs/reverse/README.md` で解析範囲と制約を確認します。
   - `features.md`、`architecture.md`、`evidence.md` などで実装の根拠を確認します。該当しないページは省略されます。
   - `questions.md` と `conflicts.md` で未確定事項と矛盾を確認します。
   - `Observed`（コード上の観測）、`Documented`（既存文書）、`Inferred`（推測）、`Unknown`（不明）、`Conflict`（矛盾）を区別します。**現行動作をそのまま正式な仕様とみなさない**ことが重要です。
3. **専門スキルへ引き継ぐ**
   > 「`docs/reverse/handoff/mk-spec.md` を元に `mk-spec` で現行要件のドラフトと確認事項を整理して」
   > 「`docs/reverse/handoff/mk-design.md` を元に `mk-design` で現行設計の文書化を進めて」
   > 「`docs/reverse/handoff/mk-qa.md` を元に `mk-qa` でテスト設計と不足ケースを整理して」
   > 「`docs/reverse/handoff/mk-master.md` のタスク候補を確認して。登録は承認したものだけにして」
   - 引き継ぎファイルは**ドラフト**です。正式な仕様・設計・QA・タスク正本は各専門スキルで確定します。他スキルの自動実行は前提にしません。
4. **後日、差分再解析する**
   > 「`mk-reverse` の `update` モードで前回からの差分を解析し、`docs/reverse/changes.md` に記録して」
   - 既存の `REV-*` IDと人間の追記を保護します。追記部分の所有者が曖昧なら差分提案を行い、無断で上書きしません。
   - `full` は全体再調査、`handoff` は引き継ぎ資料の再構成に使います。

**使い分け：** `mk-reverse` は「何が実装されているか」、監査系スキルは「何に問題・リスクがあるか」、`mk-spec` / `mk-design` は「何を正式な仕様・設計として管理するか」を担当します。

---

### シーンC：機能追加・仕様変更の回し方

運用開始後の変更は、IDで追跡できるループで回すと手戻りが激減します。

影響が広い場合は、最初に `mk-master` へ影響範囲・必要な文書・テスト・タスクの整理を依頼します。

1. **要求を整理・更新する（`mk-spec`、明確な小〜中変更は省略可）**
   > 「`docs/spec/auth.md` にパスキーログインの要求を追加して、設計着手判定（Level 3）まで詰めて」
2. **正本設計の更新と変更差分 `CHG-*` の発行（`mk-design`）**
   > 「要求変更の影響を `mk-design` で分析して、正本設計（`docs/design/`）の更新案を出して」
   - 影響範囲と変更案を確認し、承認してから正本設計と新しい `CHG-NNNN` 差分を反映させます。
3. **QAテスト設計の差分更新（`mk-qa`）**
   > 「`CHG-0002` の変更に合わせて `mk-qa` でテストケースと回帰影響を整理して」
   - 検証の意図が変わらないケースのIDは維持し、追加・変更・廃止とその影響を記録します。
4. **設計変更を実装する（`mk-implement`）**
   > 「`mk-implement` で `CHG-0002` を実装して」
   - コミットやプッシュの明示指示とは別に、関連する変更ID（例：`[CHG-0002]`）をコミットメッセージやPRの説明に記載します。
5. **変更内容をレビューする（`mk-review`）**
   > 「`mk-review` で `CHG-0002` のGit差分をレビューして。重大度と根拠を付け、修正はしないで」
   - デフォルトではチャット内にインライン出力します（明示的に保存を依頼した場合のみ `docs/review/REV-NNN.md` に保存）。原則としてコードは変更せず、テストも実行しません。
6. **成果物間の整合性を確認する（`mk-verify`）**
   > 「`mk-verify` でパスキーログインの正本設計（`docs/design/`）・実装・QA・タスクの整合性を確認して」
   - `docs/verify/VER-NNN.md` に追跡表と不足・矛盾を記録します。未確認を合格とみなさず、修正は担当スキルへ提案します。
7. **タスク状態の更新（`mk-master`）**
   > 「レビュー・整合性検証の未解決事項を確認してから `TASK-0012` の完了条件を判定して」

---

### シーンC-2：設計前の単独技術調査・ライブラリ比較（`mk-design` `research` モード）

正式な設計書や ADR を確定する前に、ライブラリ比較・実現可能性検証・公式仕様調査を行いたいときに使います。

1. **正式設計を変更せずに根拠付き調査を行う**
   > 「`mk-design` の `research` モードで、ローカル分析用途に SQLite と DuckDB を比較調査して。事実・トレードオフ・未解決事項を分けてまとめて」
   - 非正本レポート `docs/design/research/RES-NNNN.md`（`.developer` 有効時は `RES-<PREFIX>NNNN.md`）を出力し、正式設計・ADR・`CHG-*` は自動更新しません。
   - PoC が必要な場合は**別途明示承認**を得たうえで `docs/design/research/RES-NNNN/poc/` に隔離します。
2. **採用決定後のみ設計モードへ移行する**
   > 「`RES-0001` の推奨案を採用するので、`mk-design` の `design` モードで設計書と ADR を更新して」

---

### シーンD：バグ調査・不具合修正の回し方

不具合の規模や原因の明確さに応じて、`mk-fix` と `mk-implement` を使い分けます。

- **原因が不明・仕様/設計への影響がありそう・調査記録を残したい → `mk-fix`**
  1. 調査と方針策定：「`mk-fix` で同時リクエスト時にトークン更新が失敗するバグを調査し、修正計画を提案して」（記録を残したい場合は「`docs/issues/` に保存して」と明示します）
  2. デフォルトではチャット内に調査結果と修正計画を提示します（保存を指定した場合や既存記録を再開する場合は `docs/issues/BUG-001/` の `investigation.md`、`fix-plan.md`、`verification.md` を確認します）。最初に「修正して」と伝えた場合でも、計画の提示後、レビューした範囲の実行を明示的に依頼するまでは、仕様・設計・QA・コードを変更する後続作業には進みません。
  3. 実行を明示指示：「レビュー済みの修正計画を実行して。必要なら計画に沿って設計更新と `mk-qa` の回帰テスト設計を行い、`mk-implement` で修正とテストを実装して」
     - `docs/issues/<id>/` に保存している場合、`mk-fix` は `mk-implement` へ引き継ぐ**前**に `fix-plan.md` の `## Execution approval`（`State: Approved`・承認根拠・承認スコープ）を更新し、`mk-implement` 側がその承認記録を確認して着手します。
  4. 修正とテスト（必要に応じて `mk-tester` による稼働中 Web/API 再実行）の完了後、`mk-fix` の **Review モード** で実際に行った検証・未実施の検証・残存リスクを報告（保存時は `verification.md` に記録）します。環境が他スキルの呼び出しに対応しない場合は、引き継ぎ情報を受け取って対象スキルを個別に呼びます。
  5. 必要に応じて、修正パッチに `mk-review` を、複数成果物にまたがる変更に `mk-verify` を実行します。
- **原因が明確で局所的な実装ミス（仕様・設計の変更なし） → `mk-implement` を直接利用**
  > 「`mk-implement` でこの境界値バグを修正して、回帰テストを追加して」

---

### シーンE：日々の作業再開とセッション引き継ぎ

`mk-master` を軽量なスクラムマスターとして使うと、日をまたいだ再開がスムーズになります。

- **作業開始時：**
  > 「`mk-master` で今の進捗と、次やることを教えて」
  - 台帳の `backlog.md` を再読込し、他スキルの現行成果物（未反映の `docs/spec/`、正本 `docs/design/` と最新の `CHG-*`/`RES-*`、`RUN-*`、`VER-*`、`INT-F*`、`PAUD-*`/`DAUD-*`/`SEC-*`、および明示・アクティブな `REV-*`/`BUG-*`）と読み取り専用の Git 状態を横断スキャンして未反映の動きを更新案として提示しつつ、依存関係・ブロッカーを踏まえて最大3件の次タスクを提案します。
  - *（任意オプション）* 大きな区切りごとにチャット末尾へ `mk-master` 向け引き継ぎサマリーを出させたい場合は、`mk-agents` 経由で `AGENTS.md` にその任意ルールを追加できます（いずれの場合も他スキルが承認なく `tasks/` を直接書き換えることはありません）。
- **作業終了時：**
  > 「今日はここまで。`mk-master` で引き継ぎを保存して」
  - 台帳の `current.md` に確認済みの進捗・残課題・次のアクションが保存されます。タスク状態の正本は `backlog.md` です。
- **アイディア出しの中断・再開：**
  > 「今日はここまでにして保存して」 → 次回「前回のアイディアの続きを `mk-idea` で進めたい」

---

### シーンF：定期監査と安全な修正サイクル

監査系3スキル（`mk-project-audit`, `mk-dependency-audit`, `mk-security-review`）は共通のモード体系を持っています。

- **`audit`（既定）**: 監査対象を変更せずに検査し、必要に応じてレポートを作成・更新する。
- **`plan`**: 修正は適用せず、優先度付きの修正案・リスク・検証手順・ロールバック手順をまとめる。
- **`fix`**: 明示承認された範囲だけ最小限に修正する。
- **`verify`**: 既存の指摘ID（`PAUD-*`, `DAUD-*`, `SEC-*`）を再検証し、解消・未解消・新規・未検証を報告する。

`mk-security-review` には、仕様やアーキテクチャの脅威を確認する **`design`** もあります。**`cloud` は未対応**です。`fix` を含めてローカルに限定し、実クラウドへの接続・デプロイ・動的テストは行いません。

利用例：
1. 「`mk-dependency-audit` を `audit` モードで実行して」
2. 「`DAUD-001` と `DAUD-002` の修正計画（`plan`）を作って」
3. 「`DAUD-001` のパッチ更新だけ `fix` モードで適用して再検証（`verify`）して」

### シーンF-2：マージ前レビューと成果物の整合性確認

1. **差分をレビューする（`mk-review`）**
   > 「`mk-review` で現在の staged・unstaged・未追跡ファイルを含む変更をレビューして。変更による不具合を優先して」
   - 対象・比較元を明示し、`Critical` / `High` / `Medium` / `Low` / `Info` に分類します。各指摘に場所・発生条件・影響・推奨修正・確信度を付けます。
   - 原則読み取り専用です。デフォルトではチャット内にインライン出力し（明示指示時のみ `docs/review/REV-NNN.md` を保存）、コードの変更やテスト実行は既定では行いません。
2. **指摘への対応を判断する**
   > 「`REV-F001` の根拠を確認し、修正が必要なら `mk-implement` に引き継ぐ案を出して」
   - 不具合原因の追加調査は `mk-fix`、正本設計・要件の修正は `mk-design` / `mk-spec` が担当します。自動修正はしません。
3. **正本設計から成果物への追跡を確認する（`mk-verify`）**
   > 「`mk-verify` で `DES-AUTH-001`（`FR-001`）と関連する実装・QA・タスクを追跡し、矛盾や証拠不足を報告して」
   - `Aligned (static)`、`Mismatch`、`Missing evidence`、`Ambiguous`、`Stale`、`Not applicable` を区別します。
   - 仕様書と設計書に相互パスリンクを追加せず、要求IDや内容から対応付けます。報告書には証拠位置を記録できます。
4. **修正後に必要な範囲を再確認する**
   > 「修正後の差分を `mk-review` で再レビューし、`mk-verify` で該当要件の整合性を再確認して」
   - いずれも実際の動作検証の代替ではありません。テスト結果は `mk-implement` の実行記録を参照します。

**使い分け：** `mk-review` は「変更の品質・欠陥」、`mk-verify` は「複数成果物の対応関係・矛盾」、`mk-integrate` は「プロジェクト全体の構造的一貫性・重複実装・ライブラリ選定の重複」、`mk-qa` は「どうテストするか」、`mk-tester` は「既存 `mk-qa` ケースの稼働中 Web/API での実行と証跡記録」、`mk-implement` は「修正と恒久自動テストの実装・実行」を担当します。

### シーンF-3：稼働中 Web/API の QA ケース実行（`mk-tester`）

`docs/qa/scenarios/*.md` に設計済みケースがあり、許可された検証環境でアプリや HTTP API が稼働しているときは、恒久テストコードを作らずに `mk-tester` でその場実行と証跡記録を行えます。

1. **対象ケースと環境を指定して実行する**
   > 「`mk-tester` で `SC-AUTH-001` を `http://localhost:3000` に対して実行し、結果のサマリと失敗概要を残して」
   - 対象URL、環境、認証、許可された操作範囲、利用可能なツール（Playwright CLI/MCP や HTTP クライアント/`curl` 等）を確認します。前提不足やツール未導入時は実行を装わず `BLOCKED` として記録します。
2. **`docs/qa/executions/<run-id>/report.md` を確認して引き継ぐ**
   - 共有側は判定別の件数と失敗ケース概要のみです。マスク済みスクリーンショットや一時スクリプトなどの詳細は Git 管理対象外の `.runner/<run-id>/` を確認します（`.gitignore` に `/.runner/` が無い場合はユーザー承認を得てから追記し、除外保護が確認できない場合はローカル詳細を保存しません）。
   - Web UI では `docs/qa/examples/` に適切な Playwright の操作例があれば、読み取り専用で参照します。
   - `.developer` が存在するが不正書式の場合は、無断で `LOCAL` にフォールバックせず警告・確認します。
   - `FAIL` は不具合候補として `mk-fix` へ、期待結果の曖昧さやケース不備（`Needs clarification` / `INCONCLUSIVE`）は `mk-qa` へ引き継ぎます。

### シーンF-4：定期的な横断統合監査（`mk-integrate`）

複数機能や複数メンバーで並行開発が進んだ段階で、コードを変更せずに重複ロジック・設計ドリフト・用語ゆれ・重複ライブラリを点検します。

1. **監査を実行する（`incremental` / `full` / `scope`）**
   > 「`mk-integrate` を `incremental` モードで実行して（初回は `full` または `scope` を確認）、重複ロジック・重複ライブラリ・設計上のズレを監査して」
   - 不変レポート `docs/integration/reports/INT-NNN.md` を作成し、指摘台帳 `docs/integration/findings.md` を更新します。
2. **指摘を整理し担当スキルへ引き継ぐ**
   - `INT-FNNN` の状態（`New`, `Existing`, `Resolved`, `Reopened`, `Accepted`, `Unverified`）を確認します。
   - 承認した対応のみ担当スキル（アーキテクチャ・ライブラリ方針は `mk-design`、コード整理は `mk-implement`、脆弱性・ライセンス・更新は `mk-dependency-audit`、タスク登録は `mk-master`）へ引き継ぎます。

---

### シーンG：何から始めるか迷う場合

> 「`mk-master` で現状とブロッカーを確認し、次に優先すべき作業、使うスキル、実施順序を提案して。まず方針だけ見せて」

---

## 4. 変更規模別の使い分け

| 変更 | 推奨ルート |
| :--- | :--- |
| 仕様・設計が不明な既存コードの引き継ぎ | `mk-reverse` → 根拠と質問のレビュー → `mk-spec` / `mk-design` / `mk-qa` → 承認後 `mk-master` |
| 既存コードの再解析 | `mk-reverse update` → 差分・矛盾確認 → 必要な専門スキルで更新 |
| 新規機能 | `mk-spec` → `mk-design` → `mk-qa` → `mk-implement` → `mk-review` → `mk-verify` |
| 単独の技術調査・ライブラリ比較 | `mk-design`（`research` モード → `RES-NNNN.md`、必要時は承認済み PoC）→ 承認後に `mk-design`（`design` モード）へ移行 |
| 大きな仕様変更 | `mk-master` で影響整理 → `mk-spec` → `mk-design`（正本更新＋`CHG-*`）→ `mk-qa` → `mk-implement` → `mk-review` → `mk-verify` |
| 小〜中規模の明確な仕様変更 | （曖昧な場合のみ `mk-spec`）→ `mk-design`（正本更新＋`CHG-*`）→ 必要に応じて `mk-qa` → `mk-implement` → `mk-review` |
| 軽微なUI修正・局所的なリファクタリング | `mk-implement`。仕様・設計・回帰への影響があれば該当スキルを追加 |
| 原因不明のバグ | `mk-fix` で調査・計画 → 実行指示 → 必要な仕様・設計・QA更新 → `mk-implement` → `mk-fix` で検証記録（必要に応じて `mk-review` / `mk-verify`） |
| Git差分・PRのレビュー | `mk-review` → 指摘を確認 → 承認後に `mk-implement` / `mk-fix` 等で対応 → 再レビュー |
| 稼働中 Web UI / HTTP API のQAケース実行 | `mk-qa`（既存 `SC-`/`TC-` ケース）→ `mk-tester`（`RUN-*`）→ `FAIL` 候補は `mk-fix`、曖昧ケースは `mk-qa` へ引き継ぎ |
| 仕様・設計・実装・QAの整合性確認 | `mk-verify` → トレーサビリティと証拠不足を確認 → 各正本の担当スキルへ引き継ぎ |
| チーム開発の横断整合性・重複ライブラリ監査 | `mk-integrate`（`incremental` / `full` / `scope`）→ `INT-FNNN` を整理 → `mk-design` / `mk-implement` / `mk-dependency-audit` / `mk-master` へ引き継ぎ |
| 依存関係更新 | `mk-dependency-audit` で影響を確認 → 承認済みの修正・検証 |
| セキュリティ改善 | `mk-security-review` でローカルレビュー → 必要に応じて仕様・設計・QA・実装へ引き継ぎ |

## 5. 使い込むための8つのコツ

1. **`mk-spec` の Level 3 を設計着手の目安にする**
   - Level 1〜2 の段階でもドラフトとして有用ですが、`Q-xxx [高]` が残ったまま設計に進むと手戻りが増えます。Level 3 到達を一つの区切りにすると安定します。
2. **承認ゲートと「任せる／決めて」の安全境界を活かす**
   - 「決めて」「任せる」は低リスクで可逆的な判断の委任です。`mk-implement` の大規模変更や、規模にかかわらず公開API・認証認可の変更、データ損失のおそれなどがある場合は、実装前に確認します。コミット・プッシュには明示指示が必要です。
   - `mk-dependency-audit` のメジャー更新はパッケージごとに明示確認が必要です。`mk-project-audit` の機密関連の修正は提案のみで、ディレクトリ移動には別途承認が必要です。
3. **情報の正本を混ぜない**
   - 実装中に正本設計の矛盾に気づいたら、`mk-implement` で勝手に `docs/design/` を書き換えず `mk-design`（要件自体が曖昧なら `mk-spec`）に差し戻します。タスク状態は台帳の `backlog.md`、実装履歴は Git に記録します。`docs/design/history/` は設計変更の差分引き継ぎに使い、`implementation/pending.md` のような実装進捗台帳は設計書側に作りません。
   - 既存プロジェクト（`docs/design/` が `FR-*`/`AC-*` を ID 参照のみで本文が `docs/spec/` 側に残っている状態）からの移行では、下流スキルが自動的に `docs/spec/` をフォールバック参照するため一括書き換えは不要です。次の機能変更のタイミングで順次 `mk-design` へ正本統合していけます。
4. **プロンプトやコミットにIDを明記する**
   - `FR-001`、`DES-AUTH-001`、`CHG-0002`、`RES-0001`、`TC-AUTH-001`、`RUN-LOCAL-20261213054205`、`BUG-001`、`TASK-0005`、`PAUD-001`、`DAUD-001`、`SEC-001`、`REV-F001`、`VER-F001`、`INT-F001` のように安定IDを指定して指示すると、エージェントが迷わず正確なファイル・範囲を参照できます。
5. **付属の検証スクリプトを活用する**
   - `mk-design` の `scripts/validate_design.py` / `scripts/check_traceability.py` にはプロジェクトルートを、`mk-master` の `scripts/validate_backlog.py` / `scripts/analyze_dependencies.py` には台帳の `backlog.md` を渡します。ID重複、ローカルリンク切れ、依存ループなどを検出する構造チェックであり、仕様や設計の内容が正しいかは別途レビューします。

6. **既存コードの解析と正式仕様の確定を分ける**
   - `mk-reverse` が示す実装事実は「正しい要求」の証明ではありません。`REV-*` とコード上の根拠を確認し、推測や矛盾は `mk-spec` / `mk-design` で解決してから正式化します。再解析時は人間の確認済み記述を保護し、未解析部分を明示します。

7. **レビュー・静的検証・テスト設計と、動作確認を混同しない**
   - `mk-review` は差分評価、`mk-verify` は成果物の静的追跡、`mk-qa` はテスト設計と計画カバレッジ（`coverage.md`）であり、いずれもテスト実行は行いません。恒久自動テストの実行は `mk-implement`、稼働中 Web/API に対する既存 QA ケースの実行は `mk-tester` を使い分け、未実施項目を明記します。
8. **複数人開発では `.gitignore` 済みの `.developer` プレフィックスを使う**
   - ブランチ間のファイル名・ID衝突を防ぐには、`mk-agents` で `AGENTS.md` に複数人モードを有効化する（または `.developer` を必須とする既存プロジェクトでオンボーディングを実行する）のが安全です。`mk-agents` は `/.developer` の `.gitignore` 設定と `git ls-files` を確認したうえでプロジェクト直下に `.developer`（例: `prefix=KOU`、先頭英大文字の `[A-Z][A-Z0-9]{1,5}`）を作成し、オンボーディングのみの実行時は共有 `AGENTS.md` を変更しません。
   - `.developer` は絶対にコミットせず、`AGENTS.md` に個人のプレフィックス値を書かないでください。複数人モードで `.developer` が未設定の場合や不正書式の場合、他スキルは ID 採番を一時停止して警告・確認し、`mk-agents` での設定を案内します（読み取り専用スキルは `.developer` や `.gitignore` を直接編集しません）。`mk-tester` の RUN ID は連番ではなく UTC 時刻ベース（例: `RUN-KOU-20261213054205`）です。

---

## 6. 付属コーディングルールと補助ツールの活用

16スキルに加えて、リポジトリには **14本の再利用可能なコーディングルール** と **補助ツール群** が同梱されています。

- **共通ルール（`rules/core/`）**: `ai-agent-general.md`、`architecture.md`、`change-management.md`、`security-general.md`、`testing.md`（スキルの読み取り専用境界・承認ゲート・Git 安全規則と整合）。
- **言語別ルール（`rules/language/`）**: `bash.md`、`c.md`、`cpp.md`、`go.md`、`kotlin.md`、`python.md`、`rust.md`、`swift.md`、`typescript.md`（拡張子 glob で自動適用。既存リンタ/フォーマッタ優先・check-only 検証方針）。
- **ルール生成とスキル一括配置（`tools/rule-gen/`）**:
  ```sh
  uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../my-project --with-skills --with-claude --dry-run
  ```
  GitHub Copilot（`.github/copilot-instructions.md`・`.github/instructions/*.instructions.md`）、Antigravity（`.agents/rules/*.md`）、および `--with-claude` 指定時の Claude Code（`.claude/rules/*.md`）向けルールを生成します。`--with-skills` を付けるとスキルも同時配置します。出力先に内容の異なる対象ファイルがある場合は強制上書きします（自動生成コメントを持たない無関係な独自ファイルは保持、シンボリックリンクは拒否）。
- **生成済み `.github` / `.agents` のコピー（`tools/copy-skills/`）**: 生成済みの `.github` / `.agents` 一式を別プロジェクトへ上書きコピーします。
- **メンテナ向けツール**: `tools/sync-artifact-dictionary/` で `docs/artifact-dictionary.md` を全16スキルへ同期でき、`tools/refactor-skill/SKILL.md` で過剰圧縮を避けつつスキルのモダナイズ・最適化監査を行えます。
