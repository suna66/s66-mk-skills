# sync-artifact-dictionary

正本辞書（`docs/artifact-dictionary.md`）を各スキルの `skills/*/references/artifact-dictionary.md` へ同期します。Python 3.11+、uv、追加依存なし。

## 実行

リポジトリルートから `uv` で実行します：

```bash
# docs/artifact-dictionary.md を全スキルの references/artifact-dictionary.md へ同期
uv run --project tools/sync-artifact-dictionary tools/sync-artifact-dictionary/sync_artifact_dictionary.py

# 差分プレビュー（書き込みなし）
uv run --project tools/sync-artifact-dictionary tools/sync-artifact-dictionary/sync_artifact_dictionary.py --dry-run

# 同期ズレ検証（差分があれば終了コード 1、エラーは 2、一致なら 0）
uv run --project tools/sync-artifact-dictionary tools/sync-artifact-dictionary/sync_artifact_dictionary.py --check
```
