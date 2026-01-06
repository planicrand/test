# 日本国債データ分析プラットフォーム

日本国債の利回り・残高を手元で素早く集計できる簡易データプラットフォームです。サンプルデータを同梱しており、CSV からのロード、利回り曲線取得、残存期間別集計、種類別残高の集計を行えます。

## セットアップ

Python 3.11 以降があれば追加依存なしで動作します（テスト実行には `pytest` が必要）。

```bash
python -m venv .venv
source .venv/bin/activate
pip install pytest
```

## 使い方

### サマリーレポートを確認する

```bash
python -m jgb_platform.main
```

デフォルトでは `sample_data/jgb_sample.csv` を読み込み、最新観測日の利回り曲線と発行残高サマリーを表示します。独自データを使う場合はファイルパスを引数に渡します。

```bash
python -m jgb_platform.main /path/to/your/jgb_data.csv
```

ウェブ上の CSV をそのまま渡すこともできます。ファイルは自動的にダウンロードされ、ローカルに保存されたうえで同じレポートを生成します。

```bash
python -m jgb_platform.main https://example.com/jgb_data.csv
```

### ライブラリとして利用する

```python
from pathlib import Path
import jgb_platform as platform

records = platform.load_records(Path("sample_data/jgb_sample.csv"))
curve = platform.yield_curve_snapshot(records)
print(platform.build_summary_report(records))
```

## テスト

```bash
python -m pytest
```

サンプルデータを用いてロード・集計ロジックとレポート生成を検証します。
