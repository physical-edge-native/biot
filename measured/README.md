# measured/ — records of hardware runs

Two records moved here from dyne with their history. The two sections below are from dyne's `measured/README.md` at
`60671f25`; only links and two names of tools were changed. Issue numbers in them are dyne's. The run of 2026-11-21 has no
replay log, so it cannot be checked bit for bit against the simulator.

## 2026-10-11-vl53l5cx/ — 距離センサVL53L5CXの評価(ESPr32×1、USB給電)

当日の記録: [2026-10-11-vl53l5cx-eval-log.md](https://github.com/physical-edge-native/dyne/blob/60671f25a97be640708e290e4b87e9ff9f8e3216/docs/2026-10-11-vl53l5cx-eval-log.md)。評価計画: [2026-10-10-vl53l5cx-eval-plan.md](https://github.com/physical-edge-native/dyne/blob/60671f25a97be640708e290e4b87e9ff9f8e3216/docs/2026-10-10-vl53l5cx-eval-plan.md)。
記録ツール scripts\vl53_log.py が1条件=1つのCSV(1行=1フレーム)と同名の .meta.txt
(ファームの起動情報・送った設定・メモ)を書く。ファイル名の先頭は評価項目の番号(E0〜E9)。
CSVの列の意味は scripts\vl53_log.py の冒頭。

## 2026-11-21-siteA-shape/ — 6台で部屋の形を作った実行(3×2、場所A、公表した結果の回)

GitHub dyne Issue #161。部屋は 4.033 m × 2.634 m(扉は閉)。ESP32-DevKitC-VE ×6 に、首振りのサーボに載せた距離センサ
VL53L5CX を1台ずつ。台の軸は長い壁から 0.35 m、床から 0.27 m。区画は 3×2(南: node 232・40・140、北: 192・200・236)。
形の計算部品は縮小版(sdf2d)、1 ステップ 100 ms、3000 ステップ。開始は 2026-11-21 01:44:50(日本時間)、303 秒で終了。
文書のサイトの「A real room, end to end」と Status and limits の値(壁の誤差 平均 49 mm、見える面の 83 %)はこの回。

| フォルダ・ファイル | 内容 | 元 |
|---|---|---|
| run3/ | dyne の scripts\wave2d_cluster.py run の1回分(cfg_node<id>.json・expected.json・result.json・result.csv・events.jsonl)。expected は仮の値なので、result の match は NO になる(この回は期待値と比べていない) | wave2d_out\ |
| frames/<UTC の時刻>_<番号>/shape.csv | PC のツインの画面(scripts\twin_live.py)が 5 秒ごとに書き出した場の全体(41×27 点、h = 0.1 m。列は gx・gy・x・y・phi・d・w・truth。truth は空) | demo_out\twin_live\frames\ |
| frames/<UTC の時刻>_<番号>/live.log | 同じ時刻の各台の区画・ステップ・最後の報告からの経過秒 | 同上 |
| scene/room1120_meas.txt | 実測した部屋と台の置き場所(biot-sim2d の場面の形式)。覆い率・壁の誤差の採点に使う | 当日の作業フォルダ |

- **この回は再生用の記録(`"replay":{"log":true}`)をオンにしていない**ので、`range_fed` が無く、再生とビット一致の確かめはできない。
  再生用の記録をオンにした2回目(01:27)は、開始直後に node 192 が異常終了して止めた(公開していない)。
  台を増やし、再生用の記録をオンにした実行は GitHub dyne Issue #250。
- 書き出しは 16:44:58Z(各台がステップ 44 前後)から 16:50:28Z(終了後)まで 67 枚。frames のフォルダ名の時刻は UTC。
  events.jsonl の t は UNIX 時刻(秒)。
- 「形ができあがった」の基準は、測る前に #161 に書いた(覆い率が最終の値の 1 % 以内に入り、その後ずっと出ない最初の書き出し)。
- 写さなかったもの: 書き出しの room.json(1枚 1.7 MB。手元の絶対パスを含む)・room.usda・room.xml(形は shape.csv と同じ場から作ったもの)。
- 置き換え: 不要だった(MAC アドレス・SSID・手元のパスは入っていない。検索で確かめた)。
- IP アドレス(アクセスポイントの内側の 192.168.50.x、run3/ の cfg_node<id>.json・result.json・result.csv)は置き換えていない
  (2026-12-02 ユーザー決定。11-17 の記録と同じ扱い)。
