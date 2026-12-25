# 火星人イベントの解析資料

結論は[火星人イベントの発生条件](../../data/martian-event.md)を参照。ここには、確かめるための材料を置いています。ROM とエミュレータの core は入れていません。

## 準備

snes9x の libretro core と ROM を自分で用意し、場所を環境変数で渡します。Python 3.9 以降の標準ライブラリだけで動きます。

```
export SNES9X_CORE=/path/to/snes9x_libretro.dylib
export HANJUKU_ROM=/path/to/hanjuku-hero.sfc
```

ROM の SHA-256 は `59027382154fc0aefdb2fa84251b171cbf490bc5e013205a24e677122b446a24`。実測に使った core は snes9x 1.63（fae2fea）で、版が違うと結果のフレームも変わります。

## 再現

```
python3 repro.py states/repro-base.state up 5 28
```

k=28 だけ火星人（`0c`）になり、キャトルミューが5枚増えます。月は7月に、月時計は月末直前に書き換えています。

## スクリプト

| ファイル | 内容 |
|---|---|
| `repro.py` | 火星人イベントの再現 |
| `sample.py` | 待ち時間と方向キーを変えて、最初に出るイベントを数える |
| `sample_states.py` | セーブごとに火星人の出た回数を数える |
| `force_event.py` | 抽選表を書き換えた一時 ROM で、指定した番号のイベントを起こす |
| `d65.py` / `refs.py` | 65816 の逆アセンブラ / WRAM を参照する命令の検索 |
| `lab.py` / `ev.py` / `libretro_core.py` | 共通の部品 |

`samples.txt` は `sample.py` の5067件の記録です。列は、待ちフレーム、方向キー、押したフレーム数、乱数の種、イベント番号。

## セーブデータ

RetroArch のステートセーブで、どれも第12話の14年目です。

| ファイル | 場面 |
|---|---|
| `hanjuku-hero-223148` / `223156` / `223204` | 8月のツキイチ画面。火星人イベントの直後 |
| `repro-base` | 8月のフィールド。再現の出発点 |
| `hanjuku-hero-231155` | 8月の終わりの直前（月時計 `0x53C0`） |
| `hanjuku-hero-231213` | 8月の終わりの月末処理中 |
| `hanjuku-hero-231231` | 9月に入った直後。火星人は来なかった |

## 画面

- `images/event-14-07.png`: 7月の終わりの火星人イベント（左上は時刻）
- `images/events-00-1b.png`: イベント `00`〜`1b`・`2e`・`8d` を番号順に4コマずつ並べたもの
