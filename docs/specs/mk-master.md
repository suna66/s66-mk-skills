# mk-master 設計書

- Version: 0.2.0
- Status: Skill実装用設計案（Q1〜Q12の方針反映）
- Skill instructions: English
- Project documents and conversation: User's preferred language (keep `backlog.md` metadata field keys, enum values, and `### Description` heading in English for validation script compatibility)
- Intended agents: GitHub Copilot / Google Antigravity

## 1. 目的と位置付け
`mk-master` は、プロジェクト内の要望、変更、課題、タスク、依存関係、優先順位、判断待ち、作業引き継ぎをMarkdownで管理する軽量なAIプロジェクトマネージャーである。厳密なScrumの儀式やスプリントを強制せず、Kanban型の継続管理と必要に応じた振り返りを支援する。

### 主な利用例
- 「今の状況は？」「次に何をするのがおすすめ？」
- 「レイヤーに不透明度を追加したい。タスク登録して」
- 「CHG-0005の変更で確認すべきことは？」
- 「TASK-0007は完了した。関連タスクを見直して」
- 「今日はここまで。次回に引き継いで」

### 基本原則
1. タスクの正本はリポジトリ内のMarkdown。実装履歴の正本はGit。
2. ユーザーの明示的な追加・変更指示は実行する。AIが発見した派生タスクは提案し、承認後に登録する。
3. 優先順位はAIが根拠付きで推奨し、正式な優先度変更はユーザーが決定する。
4. タスク完了は受け入れ条件と証拠で確認する。Gitコミットだけでは完了とみなさない。
5. 情報の正本を重複させない。仕様は`docs/spec/`、設計は`docs/design/`、実装履歴はGitに残す。
6. タスクを過度に細分化しない。プロジェクト管理の負担を増やさない。

## 2. 保存先と初期化
### 2.1 推奨配置
**リポジトリルートの `tasks/` を標準保存先とする。** ユーザーが `issues/` を指定した場合、または既存の `issues/` が同じ目的で使われている場合は `issues/` を採用する。既存の `doc/master/` がある場合は勝手に移行せず、採用先を確認する。

```text
project/
├── AGENTS.md
├── tasks/                 # alternatively: issues/
│   ├── README.md
│   ├── backlog.md
│   ├── decisions.md
│   └── current.md
├── docs/
│   ├── spec/
│   └── design/
└── src/
```

- `README.md`: 保存先、管理ルール、タスク種別・状態・ID規則、主要リンク。
- `backlog.md`: Epic/Taskの正本。初期版は単一ファイル。
- `decisions.md`: プロジェクト運営上の判断・判断待ちのインデックス。仕様・設計の決定内容を重複コピーしない。
- `current.md`: 現在の重点、作業中タスク、ブロッカー、次回への引き継ぎ。状態の正本ではない。細かな更新履歴はGitに任せる。

### 2.2 初期化ルール
- 初回は既存の管理ファイルとGitの作業ツリーを確認する。
- 既存ファイルを上書きせず、採用先が不明なら質問する。
- GitHub Issuesなどの外部タスク管理は初期版の正本としない。自動同期は行わない。
- ルート直下に`tasks/`と`issues/`の両方が存在する場合は自動で統合せず、正本を確認する。

## 3. データモデル
### 3.1 階層
標準は **Epic → Task** の2階層。Subtaskという第三階層は作らない。細かい作業はTask内のチェックリストにできる。

### 3.2 ID
- Epic: `EPIC-0001`
- Task: `TASK-0001`
- Decision: `DEC-0001`
- 一度発行したIDは改題・移動・中止後も保持し、再利用しない。
- 連番は既存ファイル内の使用済み最大値より大きい番号を採用する。削除済みIDの再利用を防ぐため、Gitで追える記録を維持する。

### 3.3 Epic項目
必須: ID、タイトル、Status（検証対象）。標準記載: Goal。任意: Priority。

### 3.4 Task項目
必須: ID、タイトル、Type、Status、Priority、Description。
任意: Epic、Depends on、Blocked by、Blocked reason、Acceptance Criteria、Specification、Design、Change、Evidence、Notes、Effort、Due。
情報が不足しても`inbox`で登録できる。受け入れ条件や見積もりをAIが勝手に確定しない。未確定値は`TBD`または省略で示す。

### 3.5 Type
`feature`, `change`, `bug`, `investigation`, `design`, `verification`, `improvement`, `maintenance`。

### 3.6 Status
`inbox`, `ready`, `in_progress`, `blocked`, `done`, `canceled`。
- `inbox`: 未整理、`ready`: 着手条件が揃っている、`in_progress`: 作業中、`blocked`: 停滞要因あり、`done`: 受け入れ条件確認済み、`canceled`: 中止。
- 状態遷移は柔軟に扱い、`done`からの再オープンも許容する。
- `blocked`のときは可能な限り理由を記録する。依存タスクの完了だけで自動解除しない。

### 3.7 Priority
`critical`, `high`, `medium`, `low`。未整理タスクは初期値`medium`としてよいが、暫定値であることを示す。AI推奨と正式設定値を区別する。

## 4. Markdownフォーマット
### 4.1 backlog.md
```markdown
# Backlog

## EPIC-0001 Layer improvements
- Status: in_progress
- Priority: high
- Goal: Improve layer editing.

## TASK-0001 Layer opacity
- Epic: EPIC-0001
- Type: feature
- Status: inbox
- Priority: medium
- Depends on: []
- Specification: TBD
- Design: TBD
- Change: TBD

### Description
Allow users to adjust layer opacity.

### Acceptance Criteria
- TBD

### Notes
- Details to be clarified before implementation.
```

各Taskは`## TASK-NNNN`で開始し、同じ名前の項目を重複させない。Taskの見出し内に任意の説明・チェックリストを置ける。Markdownの書式は機械検証可能な安定した構造を保つ。

### 4.2 decisions.md
```markdown
# Project decisions

## DEC-0001 Storage compatibility
- Status: open
- Related Tasks: TASK-0001
- Source: docs/design/data/storage.md

### Question
Should old files remain readable?

### Options
- A: Preserve compatibility
- B: Provide migration

### Recommendation
B (proposal, not yet approved)
```

`Status`は`open`, `decided`, `deferred`, `canceled`。仕様・設計の詳細判断は正本を参照し、ここでは判断待ちと参照先を管理する。

## 5. タスク操作
### 5.1 登録
1. 既存タスクとの重複・類似を調べる。
2. EpicまたはTaskの適切な単位を選ぶ。
3. 明示的な登録依頼なら最小限の情報で登録する。重要な不明点は`inbox`で残す。
4. AIが推定した派生タスクは分類・根拠を提示し、承認されたものだけ登録する。
5. 登録後にIDと要約を報告する。

### 5.2 更新・中止
- タイトル、説明、状態、優先度、依存関係、関連仕様/設計を更新できる。
- ユーザーが優先度を変更するよう指示した場合に正式更新する。
- 削除要求は原則`canceled`にする。物理削除が必要な場合は明示確認する。
- 変更によって依存先・Epicが壊れないか検査する。

### 5.3 完了
1. 受け入れ条件を確認する。
2. 関連する設計・実装・検証の証拠を可能な範囲で確認する。
3. 証拠不足なら不足項目を明示し、必要ならユーザーに確認する。
4. 完了可能なら`done`へ更新する。
5. 関連タスク・ブロッカーを再評価し、新たな派生タスクを**提案**する。未承認の派生タスクを勝手に登録しない。

## 6. 派生タスク・変更影響分析
入力は新要望、仕様変更、設計変更（CHG-ID）、実装結果、監査指摘など。

1. 対象Task/Epicと参照仕様・設計・コードを確認する。
2. API、DB、UI、保存形式、互換性、テスト、ドキュメントなど関連領域を必要に応じ調べる。
3. 候補を`Required` / `Conditional` / `Recommended` / `Optional`に分類する。
4. 根拠、影響、既存タスクとの重複、依存関係を提示する。
5. ユーザー承認後にTaskとして登録する。大きすぎるタスクは分割を提案し、小さすぎるものはチェックリストにする。
6. `mk-design`が既に管理する設計変更履歴を再作成しない。

## 7. 依存関係・ブロッカー
- `Depends on`には存在するTask IDのみ記載する。
- 自己依存・循環依存を禁止する。循環検出時は変更を確定せず、修正案を提示する。
- canceledまたはblockedな依存先は警告し、解除条件を確認する。
- 依存先が完了したら関連Taskの着手可能性を再評価する。別の障害があれば`blocked`を維持する。
- 依存グラフは必要時のみ提示し、常時複雑なスケジューリングを行わない。

## 8. 次の作業の推薦
### 8.1 評価軸
価値、緊急性、依存関係の解除効果、放置リスク、作業量、着手可能性、現在の重点、利用可能時間を考慮する。数値スコアの機械的合計を必須としない。

### 8.2 推薦手順
1. `backlog.md`から`ready`または実行可能な`inbox`の候補を抽出する。
2. 未解決のブロッカー、重要な未決定事項、前提条件を確認する。
3. ユーザーの作業時間や優先目的があれば考慮する。
4. 最大3件程度を理由・前提・リスク付きで提示する。
5. 優先度の正式変更はユーザー承認後に行う。

## 9. 状況照会とレポート
「今の状況は？」には、必ず現在の`backlog.md`を読み直して集計する。`current.md`は補足資料として扱う。

- 全Task数、状態別件数（必要時のみ）
- 現在の重点Epicと進行中Task
- ブロッカー、未決定事項、期限・依存上のリスク
- 次に着手可能な候補と推薦理由
- 直近の変更が必要ならGitや関連資料を参照

実測できない件数や進捗率は推測しない。ステータスと実装完了を混同しない。

## 10. 未決定事項
- `decisions.md`はプロジェクト運営上の判断と他文書の未決定事項の参照インデックス。
- 仕様の決定は`mk-spec`、設計の決定は`mk-design`の正本に反映する。
- 判断の選択肢、推奨、理由、影響、関連Taskを記録する。
- 判断が確定した場合、正本への反映が必要なら該当Skillでの更新を提案する。反映未確認を完了としない。

## 11. セッション終了と再開
### 終了トリガー
「今日はここまで」「作業終了」「次回に引き継いで」など、明確な終了・引き継ぎ意図がある発言。

### 終了処理
1. 作業中のTask、確認済み完了、未解決課題を整理する。
2. 新たな派生Taskは候補として提示し、承認後にbacklogへ追加する。
3. `current.md`に現在の重点、作業中Task ID、ブロッカー・未解決質問、次の推奨アクション、最終確認日時を保存する。
4. Git履歴・仕様・設計の内容を複製しない。次回はbacklogとGitを再確認する。

## 12. 他Skillとの連携
- `mk-idea`: アイデアをEpic/Task候補として取り込む。
- `mk-spec`: 要件、未決定事項を参照する。
- `mk-design`: DES-ID、CHG-ID、設計変更履歴（`docs/design/history/`）を参照する。
- `mk-implement`: 実装結果、変更ファイル、テスト結果、Git証跡を参照し、Taskを再評価する。
- `mk-qa`: `docs/qa/test-plan.md` の未カバー要件・未解決質問・回帰テスト設計のフォローアップをTask候補にする（QA成果物は直接編集しない）。
- `mk-tester`: `docs/qa/executions/<run-id>/report.md` の `FAIL` / `BLOCKED` 等から承認後にフォローアップTaskを登録する（実行記録は直接編集しない）。
- `mk-fix`: `docs/issues/<issue-id>/` を参照する調査・修正フォローアップをTask候補にする（技術調査記録を重複管理せず、AI由来タスクは承認後に登録する）。
- `mk-project-audit`, `mk-dependency-audit`, `mk-security-review`: 指摘事項から修正候補を作る。

他Skillを自動実行することは初期版の必須機能としない。他スキルに `tasks/` を直接編集させず、`mk-master` が状況報告・変更影響分析時に `references/artifact-dictionary.md` に沿って各スキルの最新成果物と読み取り専用Git状態をプル型で横断スキャンし、未反映の進捗や指摘を承認前提の更新案として提示する。Skillが使えない場合は存在しない結果を捏造しない。

## 13. Git運用と競合
- タスク管理MarkdownはGitで履歴管理する。別の更新履歴を細かく重複記録しない。
- コードの実装履歴はGitが正本。タスクの状態は`backlog.md`が正本。
- 未コミット変更を勝手に破棄しない。複数エージェントが同じファイルを変更した場合は差分を確認して競合を報告する。
- コミット、push、破壊的なGit操作はユーザーの明示指示なしに行わない。
- 同時編集の完全な競合解決やGitHub Issuesとの双方向同期は初期版の対象外。

## 14. 検証スクリプト
Skillには必要に応じ以下を同梱する。
- `scripts/backlog_lib.py`: `backlog.md` の読み取り専用パーサ（共通ライブラリ）。
- `scripts/validate_backlog.py`: Task/Epic ID重複、必須項目（Status、およびTaskのType/Priority/`### Description`）、参照先の存在、形式不正を検出。
- `scripts/analyze_dependencies.py`: 自己依存、存在しない依存先、循環依存を検出し、ブロッカー候補を報告。

スクリプトは読み取り・検証を基本とし、明示指示なくデータを自動修正しない。意味的な正しさはAIレビューで補う。

## 15. Skillパッケージ案
```text
mk-master/
├── SKILL.md
├── agents/ui_metadata.yaml
├── references/
│   ├── task-management.md
│   ├── priority-evaluation.md
│   ├── dependency-management.md
│   ├── change-impact.md
│   ├── project-status.md
│   ├── decision-management.md
│   ├── session-handoff.md
│   └── skill-integration.md
├── assets/templates/
│   ├── README.md
│   ├── backlog.md
│   ├── task.md
│   ├── current.md
│   └── decisions.md
└── scripts/
    ├── backlog_lib.py
    ├── validate_backlog.py
    └── analyze_dependencies.py
```

## 16. 受け入れ基準
- [ ] `tasks/`を標準とし、指定時はルート`issues/`にも対応する。
- [ ] 既存管理ファイルがある場合は勝手に上書き・移行しない。
- [ ] Epic + TaskをMarkdownで追加・更新・中止できる。
- [ ] 最低限の情報で`inbox`登録でき、詳細は後から補完できる。
- [ ] 派生タスクは候補提示・承認後に登録する。
- [ ] タスク完了時に受け入れ条件と証拠を確認し、関連タスクを再評価する。
- [ ] 依存関係の循環・参照切れを検出できる。
- [ ] 優先順位を理由付きで推薦し、ユーザーの決定を尊重する。
- [ ] 最新のbacklogから状況を集計し、根拠のない数値を出さない。
- [ ] 未決定事項を参照元とともに管理できる。
- [ ] 明示的な作業終了時にcurrent.mdを更新できる。
- [ ] Git、仕様、設計、実装の正本を重複管理しない。
- [ ] GitHub Copilot / Antigravityで同じMarkdownデータを扱える。

## 17. 確定済みの選択肢
| Question | Decision |
|---|---|
| Q1 | Markdownを正本とする |
| Q2 | Epic + Taskの2階層 |
| Q3 | 派生タスクは承認後に登録 |
| Q4 | AIが推薦、ユーザーが正式決定 |
| Q5 | 受け入れ条件とGit等の証拠を確認 |
| Q6 | 明確な作業終了発言で引き継ぎ整理 |
| Q7 | 他Skillの成果物を参照してタスクへ反映 |
| Q8 | 軽量Scrum + Kanban |
| Q9 | 単一`backlog.md`にTaskを集約 |
| Q10 | 最低限の情報で登録、必要時に詳細化 |
| Q11 | 完了時に関連Task・ブロッカーを再評価し、派生候補を提案 |
| Q12 | プロジェクト単位で独立管理。保存先はルート`tasks/`を標準、`issues/`も許容 |

## 18. 初期版の非対象と将来拡張
- GitHub Issues/Plannerとの双方向同期、複数リポジトリ横断管理、厳格なスプリント運用、工数の自動実績収集、タスクの自動担当割当は初期版では扱わない。
- タスクが増えて単一`backlog.md`が扱いにくくなった場合、IDとリンクを維持した分割方式を別途検討する。
- タスク完了の完全自動判定は行わない。
