# rule-gen

`rules/**/*.md` の原本から GitHub Copilot / Antigravity（および `--with-claude` で Claude Code）用のルールを生成します。`--with-skills` を付けると、ルールと一緒にスキルも配置できます。Python 3.11+、uv、追加依存なし。

## 配置

```text
git-root/
├── rules/
│   ├── core/security-general.md
│   └── language/typescript.md
├── skills/
│   └── mk-spec/SKILL.md
└── tools/rule-gen/
    ├── generate-rules.py
    ├── pyproject.toml
    └── README.md
```

## 実行

リポジトリルートから：

```bash
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../another-project
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py --dry-run
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py --check
```

`-o` / `--output` の既定値は**コマンド実行時のカレントディレクトリ**。相対パスも同ディレクトリ基準です。入力はスクリプトから2階層上の `rules/` を参照します。`--check` は差分がある場合終了コード1、入力・衝突エラーは2、差分なしは0です。

### スキルもコピーする

```bash
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../another-project --with-skills --dry-run
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../another-project --with-skills
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../another-project --with-skills --check
```

このリポジトリの `skills/` 直下で `SKILL.md` を持つスキルを、付属ファイルごと `.github/skills/<スキル名>/` と `.agents/skills/<スキル名>/` にコピーします（Pythonのキャッシュは除外）。既存の同一ファイルはそのまま、内容が異なるファイルがあれば書き込み前にエラーで中止します。追加ファイルはコピーしますが、コピー先のファイルは削除しません。更新で衝突した場合は、既存の変更を確認し、必要に応じてバックアップしたうえで衝突を解消してから再実行してください。

`--dry-run` と `--check` は、ルールとスキルの両方が対象です。コピーが必要なファイルがあれば `--check` は1、衝突があれば2を返します。`--with-skills` を指定しなければ、従来どおりルールのみを処理します。Antigravity のルール出力先 `.agents/rules/` は変わりません。`--with-claude` を付けると `.claude/rules/<名前>.md` も生成します。

## 原本の書式

`rules/language/typescript.md`：

```markdown
---
description: TypeScript coding standards
activation: glob
globs:
  - "**/*.ts"
  - "**/*.tsx"
---

# TypeScript Rules

- Avoid `any` unless justified.
```

`rules/core/security-general.md`：

```markdown
---
description: Common security principles
activation: always
---

# Security Rules

- Do not commit secrets.
```

原本frontmatterは `description`（任意）、`activation`（必須、`always` / `glob`）、`globs`（glob時必須）の**限定YAML形式**です。`globs`はインデント付きの文字列リストのみ対応し、複雑なYAML構文・インライン配列・アンカー等は非対応です。`always`に`globs`は指定できません。

## 生成先

- `always`: `.github/copilot-instructions.md` に辞書順で統合、`.agents/rules/<名前>.md` に `always_on` で生成（`--with-claude` 時は `.claude/rules/<名前>.md` に frontmatter なしで生成）。
- `glob`: `.github/instructions/<名前>.instructions.md` に `applyTo` で生成、`.agents/rules/<名前>.md` に `trigger: glob`（カンマ区切り `globs` 文字列）で生成（`--with-claude` 時は `.claude/rules/<名前>.md` に `paths:` リストで生成）。
- YAML frontmatter を持つ生成ファイルでは、仕様準拠のため `---` を1行目に配置し、自動生成コメントは閉じ `---` の直後に挿入します。
- `<名前>` は `rules/` からの相対パスのディレクトリ区切りを `-` に置換したものです。例：`language/typescript.md` → `language-typescript`。
- `AGENTS.md` は生成しません。

## 安全対策

- ルールは自動生成コメントを持つファイルだけ更新・削除します。既存の手動作成ファイルと衝突したら全体を中止します。
- 原本の削除により不要になった**識別コメント付き**の生成ファイルは削除します。
- すべての原本を検証し、衝突を確認してから書き込みます。個々のファイルは一時ファイルから置換します。ただし、複数ファイル全体のトランザクションやロールバックは保証しません。
- `--dry-run` は予定を表示、`--check` はCI等の差分検査に使用します。
- シンボリックリンクの原本・生成先ファイルは拒否します。

`.gitignore` の推奨：

```gitignore
.github/copilot-instructions.md
.github/instructions/
.agents/rules/
.claude/rules/
tools/rule-gen/.venv/
```

**注意:** Git管理から除外した生成ファイルは、GitHub上のリモートエージェントには配布されません。ローカル利用を主目的とする構成です。各エージェントのルール適用仕様は利用するバージョンで確認してください。
