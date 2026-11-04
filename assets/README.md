# 公式サイトの画面例

## 2026-11-03の追補

4アプリの保護者向け案内を追加し、ルーティンの代表画像を差し替える。
すべて合成データのSimulator画像で、画像内のUI・文字・バージョン番号・状態を加工しない。

| サイト内 | 出典 |
| --- | --- |
| count/04-parent-support.png | カウント `docs/evidence/parent-support-no-mail-2026-10-28/support-small-light.png` |
| board/04-parent-support.png | 生活ボード `docs/evidence/count-baseline-2026-11-02/support-small-light.png` |
| routine/01-board.png | 11月3日の1.1撮り直し、`RoutineInterfaceTests/testLightMainFlowAndPersistence` の `child-light-done-and-pending` |
| routine/04-parent-support.png | 同テストの `settings-light-about`。表示バージョン1.1を画像でも確認 |
| timer/04-parent-support.png | 11月3日の1.1.1撮り直し、`TimerPolishUITests/testSupportLight` の設定レビュー案内 |

新規撮影は専用端末`Timer-Polish-Site-20261103`（iOS 26.5／iPhone 17 Pro Max）で順番に実施する。
既存の家族端末・写真・記録には触れない。テスト用の独立保存領域と合成データだけを使用する。
ルーティンの撮影に伴う既存操作テスト1件は成功。タイマーの既存監査の結果はサイト検証と分けて記録する。
他の基本操作画像は従来の機能説明として維持する。10月11日記録は当時の出典履歴として以下に残す。

原本とのSHA-256照合・素材のピクセル寸法・撮影元の詳細は`captures-2026-11-03.json`。

## 2026-10-11の記録

追加日: 2026-10-11。すべて家族データを含まないSimulatorの設定例。
既存の登録用PNGをそのままコピーし、SHA-256の一致を確認する。画面内加工なし。

| サイト内 | 元アプリの素材 |
| --- | --- |
| board/ | seikatsu-board-ios/AppStore/Storefront-2026-10-06/screenshots/iphone/ の3枚 |
| count/ | seikatsu-board-count/AppStore/Storefront-2026-10-06/images/ の3枚 |
| timer/ | seikatsu-board-timer/AppStore/Storefront-2026-10-04/screenshots/ の3枚 |
| routine/ | seikatsu-board-routine/AppStore/Storefront-2026-10-06/screenshots/ の3枚 |

board: 01-today.png、02-countdown.png、03-settings.png。
count: 01-today.png、02-history.png、03-add-item.png。
timer: 01-running.png、02-selection.png、03-complete.png。
routine: 元の01-together.png→01-board.png、02-any-order.png→同名、03-edit.png→03-editor.png。

公開中は生活ボード1.0.1、カウント1.0.2、タイマー1.0.1、ルーティン1.0（10月11日Apple公開APIで確認）。
生活ボードとルーティンの素材は審査中の紹介改善用だが、機能ソース・画面は現行公開機能と同じ。
今回のサイトは新Versionの公開告知ではなく、使い方の案内として使用する。
