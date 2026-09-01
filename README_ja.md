# Weather Forecast Tool

都市名を入力すると、Open-Meteo APIから天気予報データを取得し、気温や降水量をCSVファイルに保存・分析するPythonツールです。

## Features

- 都市名から緯度・経度を取得
- Open-Meteo APIから天気予報を取得
- 日ごとの最高気温・最低気温・降水量を取得
- 天気データを `weather.csv` に保存
- 平均最高気温を計算
- 期間中の最高気温とその日付を取得
- 降水量1mm以上の日数を集計
- 分析結果を `weather_summary.csv` に保存
- HTTP通信エラーへの対応
- 都市が見つからない場合のエラー処理
- 都市に応じたタイムゾーンの自動設定

## Technologies

- Python
- requests
- Open-Meteo Geocoding API
- Open-Meteo Weather Forecast API
- CSV

## Usage

プログラムを実行します。

    python weather-forecast.py

都市名を入力します。

    都市名を入力してください: Tokyo

実行結果の例：

    平均最高気温：28.3℃
    最大最高気温：31.5℃
    最大最高気温の日付：2026-09-04
    降水量1mm以上の日数：3日

## Output Files

### weather.csv

取得した日ごとの天気データを保存します。

    日付,最高気温,最低気温,降水量
    2026-09-01,30.1,24.2,0.0
    2026-09-02,29.5,23.8,2.1

### weather_summary.csv

天気データの分析結果を保存します。

    平均最高気温,最大最高気温日,最大最高気温,雨天日数
    28.3,2026-09-04,31.5,3

## Error Handling

以下のエラーに対応しています。

- APIへの接続失敗
- HTTPエラー
- 都市名が検索結果に存在しない場合

都市が見つからない場合：

    都市が見つかりません

## Project Structure

    weather-forecast.py
    weather.csv
    weather_summary.csv
    README.md

## Purpose

PythonによるAPI利用、JSONデータの処理、CSVファイル操作、簡単なデータ分析、例外処理、関数を使ったプログラム設計を学ぶことを目的として作成しました。