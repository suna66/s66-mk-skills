# copy-skills

`rule-gen` 等でリポジトリ直下に作成した `.github` と `.agents` 配下を指定フォルダへまるごとコピーします（既存ファイルがある場合は上書き）。Python 3.11+、uv、追加依存なし。

## 実行

リポジトリルートから `uv` で実行します：

```bash
# 指定フォルダへ .github と .agents をコピー（既存の異なるファイルは上書き）
uv run --project tools/copy-skills tools/copy-skills/copy_skills.py ../my-project

# -o / --output での指定も可能
uv run --project tools/copy-skills tools/copy-skills/copy_skills.py -o ../my-project

# 変更内容を事前確認（書き込みなし）
uv run --project tools/copy-skills tools/copy-skills/copy_skills.py ../my-project --dry-run
```

## 挙動・仕様

- コピー対象はリポジトリ直下の `.github` と `.agents` 配下の全通常ファイルです。存在しないフォルダはスキップします（どちらも存在しない場合は終了コード 2）。
- 同一内容のファイルはスキップし、内容が異なる既存ファイルは上書きします。
- シンボリックリンク、リポジトリ内へのコピー、`__pycache__` / `.pyc` / `.DS_Store` は除外・拒否します。
