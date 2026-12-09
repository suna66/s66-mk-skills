# How-To ガイド：`s66-mk-skills` の使いこなし方

[English Version](./howto.md)

このガイドでは、`s66-mk-skills` に含まれる全11スキルの全体像、開発ライフサイクルに沿った連携方法、シーン別の実践レシピ、使い込むためのコツをまとめています。

---

## 1. 全体像：11スキルの役割とつながり

各スキルは「情報の正本（Source of Truth）」が重複しないよう責務が分離されています。仕様・設計・QA・タスク・実装履歴をそれぞれの定位置で管理することで、ドキュメントの陳腐化や矛盾を防ぎます。

```mermaid
flowchart LR
    Idea["mk-idea<br/>(ideas/&lt;slug&gt;/)"] --> Spec["mk-spec<br/>(docs/spec/)"]
    Spec --> Design["mk-design<br/>(docs/design/)"]
    Spec --> QA["mk-qa<br/>(docs/qa/)"]
    Design --> QA
    Design --> Impl["mk-implement<br/>(コード・テスト・Git)"]
    QA -. "TC-ケースをテスト実装へ活用" .-> Impl
    Fix["mk-fix<br/>(docs/issues/)"] -. "原因に応じてルーティング" .-> Spec
    Fix -.-> Design
    Fix -.-> Impl
    Fix -. "回帰テスト設計" .-> QA
    Master["mk-master<br/>(tasks/)"] -. "タスク管理・引き継ぎ" .-> Spec
    Master -.-> Design
    Master -.-> Impl
    Agents["mk-agents<br/>(AGENTS.md)"] -. "開発規約" .-> Impl
    Audit["mk-project-audit<br/>mk-dependency-audit<br/>mk-security-review"] -. "指摘事項 (PAUD / DAUD / SEC)" .-> Master
```

### 成果物・ID チートシート

| スキル | 役割（情報の正本） | デフォルト出力先 | 管理ID | コード変更 |
| :--- | :--- | :--- | :--- | :--- |
| **mk-idea** | アイディア出し・構想の壁打ち記録 | `ideas/<slug>/` | `IDEA-001`, `DEC-001` | しない |
| **mk-spec** | 要件定義・受け入れ条件・設計着手判定 | `docs/spec/*.md` | `FR-001`, `NFR-001`, `UC-001`, `AC-001`, `Q-001` | しない |
| **mk-design** | 設計書・図（Mermaid/SVG）・ADR・変更履歴 | `docs/design/` | `DES-AREA-001`, `CHG-0001`, `ADR-0001` | しない |
| **mk-implement** | 機能実装・自動テスト作成・検証 | リポジトリのコード・テスト | `CHG-NNNN`, `DES-*`, `TC-*` を参照 | **する** |
| **mk-qa** | テスト方針・シナリオ・ケース・カバレッジ設計 | `docs/qa/` | `SC-AREA-001`, `TC-AREA-001`, `QA-Q001` | しない（設計専用） |
| **mk-fix** | バグ調査・原因特定・承認ゲート付き修正計画 | `docs/issues/<id>/` | `BUG-001`（または既存ID） | しない（委譲する） |
| **mk-master** | エピック・タスク・依存関係・セッション引き継ぎ | `tasks/`（または `issues/`） | `EPIC-0001`, `TASK-0001`, `DEC-0001` | しない |
| **mk-agents** | AIコーディングエージェント向けプロジェクト規約 | `AGENTS.md` | — | しない |
| **mk-project-audit** | 構成・規約・`.gitignore`・現行ファイル機密監査 | `docs/audit/project-audit.md` | `PAUD-001` | 承認済みの `fix` のみ（機密は提案のみ） |
| **mk-dependency-audit** | 脆弱性（OSV/NVD）・ライセンス・依存更新監査 | `docs/audit/dependency-audit.md` | `DAUD-001` | 承認済みの `fix` のみ |
| **mk-security-review** | ローカルIaC・Web API・モバイルのセキュリティ監査 | `docs/security/*.md` | `SEC-001`, `ST-001` | 承認済みの `fix` のみ |

---

## 2. 段階導入のおすすめ（最初から全部使わなくてOK）

規模やフェーズに合わせて、必要なセットから使い始めるのがコツです。

- **ステップ1：最小スタートセット（3スキル）** — `mk-agents` + `mk-spec` + `mk-implement`
  - まずはリポジトリ規約を整え、仕様を固めてから実装・検証を回す基本形。
- **ステップ2：チーム・中規模開発セット（7スキル）** — 上記 + `mk-design`, `mk-qa`, `mk-fix`, `mk-master`
  - 設計変更履歴（`CHG-NNNN`）の追跡、テスト設計、根拠あるバグ調査、バックログ運用までを一貫管理。
- **ステップ3：フル活用セット（全11スキル）** — 上記 + `mk-idea`, `mk-project-audit`, `mk-dependency-audit`, `mk-security-review`
  - 0→1の企画検討から定期的な品質・依存関係・セキュリティ監査まで網羅。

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
   > 「`mk-master` で仕様書と設計書から初期タスク案を出して」
   > 「`mk-qa` で `docs/qa/` にテスト方針とテストシナリオを設計して」
6. **実装と検証（`mk-implement`）**
   > 「`mk-implement` で `CHG-0001` を設計書と `docs/qa/` に沿って実装して」
   - ビルド・テスト結果を確認し、問題なければ明示的にコミットを指示します。

---

### シーンB：既存プロジェクトへの途中導入

1. **現状の規約を言語化する（`mk-agents`）**
   > 「このリポジトリの構成・コマンド・規約を調べて `AGENTS.md` を作成して」
2. **現状の健康診断を行う（監査系3スキル）**
   - 構成・機密・Git衛生：「`mk-project-audit` でプロジェクト監査をして」
   - 依存関係・CVE・ライセンス：「`mk-dependency-audit` で依存関係の監査をして」（最新のCVE照合を行う場合は、外部通信の確認プロンプトを承認してください）
   - セキュリティ・IaC：「`mk-security-review` でローカルのセキュリティレビューをして」
3. **見つかった課題をバックログ化する（`mk-master`）**
   > 「`docs/audit/` と `docs/security/` の指摘（`PAUD-*`, `DAUD-*`, `SEC-*`）から対応タスク候補を `mk-master` で整理して」
   - 提案された候補のうち、対応するものだけを承認して `tasks/backlog.md` に登録します。

---

### シーンC：機能追加・仕様変更の回し方

運用開始後の変更は、IDで追跡できるループで回すと手戻りが激減します。

1. **仕様書を更新する（`mk-spec`）**
   > 「`docs/spec/auth.md` にパスキーログインを追加して、仕様完成度を再評価して」
2. **設計への影響分析と更新（`mk-design`）**
   > 「仕様変更の影響を `mk-design` で分析して、設計更新案を出して」
   - 影響範囲と変更案を確認し、承認してから正式設計と新しい `CHG-NNNN` 履歴を反映させます。
3. **QAテスト設計の差分更新（`mk-qa`）**
   > 「`CHG-0002` の変更に合わせて `mk-qa` でテストケースと回帰影響を整理して」
4. **設計変更を実装する（`mk-implement`）**
   > 「`mk-implement` で `CHG-0002` を実装して」
   - コミットを依頼する際は `[CHG-0002]` がコミットメッセージに含まれます。
5. **タスク状態の更新（`mk-master`）**
   > 「`TASK-0012` の完了条件を確認して `done` に更新し、依存タスクを見直して」

---

### シーンD：バグ調査・不具合修正の回し方

不具合の規模や原因の明確さに応じて、`mk-fix` と `mk-implement` を使い分けます。

- **原因が不明・仕様/設計への影響がありそう・調査記録を残したい → `mk-fix`**
  1. 調査と方針策定：「`mk-fix` で同時リクエスト時にトークン更新が失敗するバグを調査して」
  2. 出力された `docs/issues/BUG-001/`（`investigation.md`, `fix-plan.md`, `verification.md`）を確認します。
  3. 実行を明示承認：「`BUG-001` の修正方針で進めてOK。`mk-implement` へ引き継いで実装して」
  4. 回帰テスト設計：「`docs/issues/BUG-001/verification.md` を元に `mk-qa` で回帰テストケースを追加して」
- **原因が明確で局所的な実装ミス（仕様・設計の変更なし） → `mk-implement` を直接利用**
  > 「`mk-implement` でこの境界値バグを修正して、回帰テストを追加して」

---

### シーンE：日々の作業再開とセッション引き継ぎ

`mk-master` を軽量なスクラムマスターとして使うと、日をまたいだ再開がスムーズになります。

- **作業開始時：**
  > 「`mk-master` で今の進捗と、次やることを教えて」
  - `tasks/backlog.md` を再読込し、依存関係・ブロッカーを踏まえて最大3件の次タスクを提案します。
- **作業終了時：**
  > 「今日はここまで。`mk-master` で引き継ぎを保存して」
  - `tasks/current.md` に確認済みの進捗・残課題・次のアクションが保存されます。
- **アイディア出しの中断・再開：**
  > 「今日はここまでにして保存して」 → 次回「前回のアイディアの続きを `mk-idea` で進めたい」

---

### シーンF：定期監査と安全な修正サイクル

監査系3スキル（`mk-project-audit`, `mk-dependency-audit`, `mk-security-review`）は共通のモード体系を持っています。

- **`audit`（既定）**: 読み取り専用で検査し、レポートを作成・更新する。
- **`plan`**: 優先度付きの修正案・リスク・検証手順・ロールバック手順を作る（ファイル変更なし）。
- **`fix`**: 明示承認された範囲だけ最小限に修正する。
- **`verify`**: 既存の指摘ID（`PAUD-*`, `DAUD-*`, `SEC-*`）を再検証し、解消・未解消・新規・未検証を報告する。

利用例：
1. 「`mk-dependency-audit` を `audit` モードで実行して」
2. 「`DAUD-001` と `DAUD-002` の修正計画（`plan`）を作って」
3. 「`DAUD-001` のパッチ更新だけ `fix` モードで適用して再検証（`verify`）して」

---

## 4. 使い込むための5つのコツ

1. **`mk-spec` の Level 3 を設計着手の目安にする**
   - Level 1〜2 の段階でもドラフトとして有用ですが、`Q-xxx [高]` が残ったまま設計に進むと手戻りが増えます。Level 3 到達を一つの区切りにすると安定します。
2. **承認ゲートと「任せる／決めて」の安全境界を活かす**
   - 「決めて」「任せる」と伝えても、各スキルは安全で可逆的な範囲だけを選択します。メジャーバージョンアップ、機密情報の修正、Git コミット/プッシュ、クラウド実環境アクセス、`mk-fix` の修正実行などは必ず確認が入るため、安心して対話できます。
3. **情報の正本を混ぜない**
   - 実装中に仕様の矛盾に気づいたら、`mk-implement` で勝手に仕様書を書き換えず `mk-spec` に差し戻すのが基本です。同様に、進捗は `tasks/backlog.md` と Git に任せ、設計書側に進捗台帳を作らない運用を保つと破綻しません。
4. **プロンプトやコミットにIDを明記する**
   - `FR-001`、`DES-AUTH-001`、`CHG-0002`、`TC-AUTH-001`、`BUG-001`、`TASK-0005`、`PAUD-001`、`DAUD-001`、`SEC-001` のように安定IDを指定して指示すると、エージェントが迷わず正確なファイル・範囲を参照できます。
5. **付属の検証スクリプトを活用する**
   - `mk-design` には `scripts/validate_design.py` / `scripts/check_traceability.py`、`mk-master` には `scripts/validate_backlog.py` / `scripts/analyze_dependencies.py` が同梱されています。大きな更新のあとに実行すると、ID重複・リンク切れ・依存ループを機械的に検知できます。
