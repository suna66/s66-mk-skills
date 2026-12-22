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

# グループ・個別指定で必要なスキルだけコピー（--with-skills 省略可）
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../another-project --skill-groups core
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../another-project --skill-groups core,qa
uv run --project tools/rule-gen tools/rule-gen/generate-rules.py -o ../another-project --skill-groups core,audit --skills mk-master
```

| グループ | 含まれるスキル |
| --- | --- |
| `core` | `mk-agents`, `mk-spec`, `mk-design`, `mk-implement`, `mk-review` |
| `qa` | `mk-qa`, `mk-tester`, `mk-fix` |
| `audit` | `mk-verify`, `mk-integrate`, `mk-project-audit`, `mk-dependency-audit`, `mk-security-review` |
| `opt` | `mk-idea`, `mk-reverse`, `mk-master` |
| `all` | `skills/` 直下で `SKILL.md` を持つ全スキル（`--with-skills` のみの既定値） |

このリポジトリの `skills/` 直下で `SKILL.md` を持つ選択対象スキルを、付属ファイルごと `.github/skills/<スキル名>/` と `.agents/skills/<スキル名>/` にコピーします（Pythonのキャッシュは除外）。既存の同一ファイルはそのまま、内容が異なるファイルは強制上書きします。追加ファイルはコピーしますが、コピー先の余剰ファイルは削除しません。

`--dry-run` と `--check` は、ルールとスキルの両方が対象です。作成または上書きが必要なファイルがあれば `--check` は1、入力エラー等があれば2を返します。`--with-skills` を指定しなければ、従来どおりルールのみを処理します。Antigravity のルール出力先 `.agents/rules/` は変わりません。`--with-claude` を付けると `.claude/rules/<名前>.md` も生成します。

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

- 出力先に対象のルールファイル・スキルファイルがすでに存在し内容が異なる場合は、自動生成コメントの有無を問わず強制上書きします。
- 原本の削除により不要になった**識別コメント付き**の生成ルールファイルのみ削除します（自動生成コメントを持たない独自ファイルは削除しません）。
- すべての原本を検証してから書き込みます。個々のファイルは一時ファイルから置換します。ただし、複数ファイル全体のトランザクションやロールバックは保証しません。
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
