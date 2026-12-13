# 現行研究方針：一般型超曲面の負 Kähler–Einstein 退化

更新：2026-12-13 / v1.51。主稿A v0.8、同時実現稿B v0.14。局所解析稿 Part IV v1.17、条件付き距離稿 Part V v1.10。

## 1. 現在の目標と公表の順序

**最優先は、任意次元の距離極限と actual KE–Lagrangian–GH 同時実現の二本の論文を、独立に検証できる公表用原稿へ仕上げることである。** 新しい一般化の追加より、中心証明の反例を意識した点検、補題の補修、一次文献比較、読者本位の執筆を優先する。両主張には原稿内の証明案があるが、その存在と正しさの包括的確認は区別する。

数学的な最終目標は引き続き、actual 負KE形式の全域 Lagrangian トーラス射影が同じ写像で全域距離極限と確率測度極限を実現することである。距離論文Aには独立の公表価値があり、論文Bの完成をAの公表準備の条件にしない。BがAのどの定理を使うかを明示する。外部査読・形式検証・新規性の網羅確認は未了である。

| 原稿 | 中心結果と役割 | 証明の状態 |
| --- | --- | --- |
| **A・主稿** [kaehler-einstein-degeneration.tex](papers/kaehler-einstein-degeneration.tex) | 全超平面退化の径尺度の立方体極限。全点対比較と測度を中心に、加法誤差・最適次数を独立の強化として扱う。 | `hd:main` 以下に証明案。定性と定量の依存鎖を分けて点検する。 |
| **B** [ke-lagrangian-realization.tex](papers/ke-lagrangian-realization.tex) | actual KE形式での全域射影、連結な全葉、全体積の正則トーラス束、有限等方的層状化、Aと同じ距離・測度極限。 | `lg:result`・`lg:direct` 以下に証明案。共通形式と相対充填が検証の核心。 |
| 局所解析稿 [ke-local-stability.tex](papers/ke-local-stability.tex) | Part IV：全深部三重点、閉corner、source-free neck、固定endの周期。 | 既存の限定された内部点検を保持。A・Bの全証明の検証とは別。 |
| [cubical-gh-limit.tex](papers/cubical-gh-limit.tex) | Part V：有限複体と条件付き pruning–transport。 | actual曲面への適用は CP/PBE 付き。Aの直接証明をこれらの仮定自体の検証としない。 |

主稿Aは本文を持つ上記のファイルと分割節を正本とする。局所解析稿と本文を二重管理しない。補助稿 `punctured-neck-scattering.tex`・`source-free-comparison.tex` の有効な証明も保持する。技術的詳細・局所成果・他repoへの依存の正本は [研究ノート](research/notes.md) と各論文である。

## 2. 共通の対象と主張の境界

固定 n≥2、d≥n+3、一般位置の超平面 H_i=(L_i=0)⊂P^{n+1} を取る。次数dの F の零点は全ての正次元交叉に横断的、零次元交叉では F≠0 とする。X_t={∏L_i+tF=0}、Ric(ω_t)=−ω_t、L=−log|t|²、R=log L。十分小さい**全ての非零複素t**を対象とし、定数は n,d、配置、F、固定補助データに依存してよい。

K=C_{d,n+1}={w∈[0,1]^d:max w_i=1, |supp w|≤n+1} に単位Euclidean立方体を貼る内在距離を入れる。Aは (X_t,R^{-2}g_t) の全域GH極限を扱う。Bでは全葉の actual ambient 径、同じ射影の全点対の歪み、同じ射影による確率KE体積を同時に扱う。補助形式での束や局所トーラスの存在だけではBの目標を満たさない。

Bの証明案は基底K、全葉の径O(1)、各葉のn次元Lagrangian層、唯一の最大座標がjの領域の各tでの質量1/dを含む。`lg:direct`・`lg:all-dimension`・`lg:direct-mass` の依存鎖とともに検証する。有限等方的層状化はfrontier条件を含むがWhitney条件は主張しない。全測度の正則部、全葉の次元上界、有限等方的層状化を区別する。

作用atlas、special Lagrangian性、Hessian極限計量、tに滑らかな族、任意の先指定保持近傍、次数一様性、非横断的退化、一般SNCへのさらなる拡張は後続課題。原稿にある有効な強化・反例・証明は保持するが、中心結果の点検を遅らせる拡張は追加しない。

## 3. 次の作業：証明の検証と執筆

### 論文A

1. 第2–5節（体積・熱平均・pure・mixed・全点対距離）の定性経路を主担当が通読し、pure・mixedの指定部分を別担当と独立照合した。`hd:two-stage-comparison` の二段階最大値原理、`hd:window-barrier` の全軸の小行列式、co-Gramの係数、cut locusの支持方向を明記した。`hd:exit`・固定窓接続に鋭いpure比較を使う循環は見いだしていない。全文の形式検証・外部確認という意味ではない。
2. 次は `hd_measure.tex` の `hd:weights` を中心に、成分体積の規格化・exhaustion・同じGH近似写像への押し出しを確認する。既知のhybrid測度結果との仮定と位相の違いを序論へ接続する。
3. `hd_quantitative.tex`・`hd_additive.tex` の `hd:quant-pure`・`hd:quant-mixed`・`hd:additive` を、固定切断→小さいtの量化と積分誤差から確認する。Bの全葉径・歪みが使う定量入力は優先する。体積比較をtensor比較へ、固定コンパクトを任意速度のmoving領域へ読み替えない。
4. 定性主定理の最終整理・一次文献比較を進める。最適率・中間尺度・SNC拡張は独立した強化として保持し、これら全ての点検を定性論文の準備条件にしない。

### 論文B

1. `lg:coordinate-exactness` の積恒等式・三段合成・相対補間と `lg:system` の重み付き評価に続き、`lg:faces-model` の閉被覆・閾値帯の不変性・sourceでの順逆連続性・核流の面可換性・全軌道一致を詳述し、執筆担当と主担当が読解した。個々のV_iと円作用が共通という入力を明示する。この確認から全共通形式定理の帰納や相対充填の正しさを自動的に結論しない。
2. `lg:coherent-primitive` → `lg:normalized`：円周期、面への降下、sourceと角を保つMoserのfirst jet、全ての面での可換性。
3. `lg:relative-liouville` → `lg:relative-skeleton` → `lg:fill`：source法線の反発、相対Morse–Smale摂動、安定多様体の等方性とfrontier条件、錐商のHausdorff性と全葉接着。
4. `lg:direct`・`lg:direct-mass`：Kとの面ごとの同定、全葉の深度比較、Aの定量定理への依存、Duistermaat–Heckman体積と輸送費。穴があれば該当結論と帰結を明示的に保留する。

点検では仮定・入力・実際に読んだ証明・不足を [source-audit.md](research/source-audit.md) に統合する。六次三様体は一般機構の試験例。有限計算・組版の成功は解析や接着の証明検証を代替しない。

### 公表用の編集

対象・規格化・主結果・既存結果との差分をIntroductionに置き、証明の依存順に構成する。Aの定性結果と定量的強化、Bの強い構成と弱い存在・障害を区別する。研究経緯を主定理の証明にせず、独立した補助結果は適切な節・付録・研究ノートへ整理する。有効な証明は削らない。

一次比較の中心はRuanの大域coarse比較、Zhangの無拡大pointed極限・semi-flat比較、Song–Sturm–Wangの無拡大多基点極限、Pille-Schneiderのhybrid測度、Mikhalkinの位相的分解、Fernández de Bobadilla–Pełkaの部分fibrationと構成計量、Farajzadeh Tehrani–McLean–Zingerの相対regularization、Evans–MauriのLiouville充填。形式・尺度・領域・特異葉の定義を比較し、torusの存在や原子測度そのものを新規性としない。未確認の書誌や定理内容を推測しない。

## 4. 他研究と既存成果

- `multiscale-kaehler-einstein` は固定配置補空間Part I–IIIと総説の正本。固定空間の無限遠と退化族のparameter一様性を区別する。
- `surface-lagrangian-torus-fibration` は曲面のactual構成、直接scalar/portal距離論、五次・六次の作用atlasの正本。Part IV/Vの改訂37の引用pinと、ノートで確認した後続版を区別する。全原稿の再検証済みとは扱わない。
- `hypersurface-torus-fibrations` は独立した球面・単体基底の構成の正本。KE距離への適合性やBの特異葉条件を自動的に満たすとはしない。三次元repoの固定focus blockを必須模型にしない。
- Part IVの局所安定性・capped前因子・固定座標でのO(1/m)最適性・閉corner・共通primitive・固定endの有効な結果を保持する。actual球buffer、source-free仮定、normal windingと残余period、固定stage→小さいt→遅い対角選択は原稿とノートの量化に従う。CP/PBE/TC・H_loc/H_anc自体は別の未解決package。

## 5. 再開と保存

research-hub該当項目 → 本書 → [AGENTS.md](AGENTS.md) → 必要な原稿・ノートの順に読む。mainの現行資料だけで再開する。実行環境は [cloud-codex.md](research/cloud-codex.md)、組版・計算は [validation.json](research/validation.json)。LuaLaTeX・latexmk・LaTeX Workshopを使い、PDF/SyncTeXは `build/` に置く。

区切りでは原稿・ノート・方針・READMEを整合させてmainへ保存し、その後最新のresearch-hubの主要到達点・確実性・核心・次の一手・正本・資料確認日を更新する。生成・数学点検・計算・組版・保存・hub更新を別々に確認する。

## 共通研究原則と保存許可（研究固有方針から独立）

1. 数学的重要性、新規性、理解、応用可能性、正確性、実現可能性を総合して目標を更新する。重要な変更では理由と旧目標の解決済み・未解決を示し、時系列の履歴を積み増さない。
2. 証明済み・追加仮定付き・証明未完成・予想・計算観察、既知・独自結果、原稿の証明・今回の点検・形式証明を区別する。誤りは依存する本文・要約・方針・hubまで訂正する。
3. 重要な先行結果は一次資料の仮定・範囲・参照箇所・識別子を示す。新規性や文献の未確認を明記し、外部PDFや検索結果を大量収録しない。
4. 主原稿は `papers/kaehler-einstein-degeneration.tex` に本文を置く。独立論文は内容を表す別名とする。日本語LuaLaTeXとhubのテンプレート・設定を使い、改名時はinput・TeX root・文献・設定・説明を合わせる。
5. ノートは有効な着想・補題・計算・反例・障害・文献比較を残し、作業日誌や原稿の重複にしない。価値ある証明を軽量化だけのために削らない。
6. 方針・ノート・論文と必要最小限の再現ソース・入力・証明書を保持する。旧版ZIP、バックアップ、中間物、キャッシュを含めない。原資料の有用な内容は移行・検証前に失わない。
7. 日付・版・参照を現在へ更新する。GitHub管理前は区切りごとにPDF付きbundleを承諾なしにLibrary保存する。移行後はmainが正本で定常二重保存は不要。push不能時の緊急保存または別途指示でLibraryを使い、既存ファイルを無断削除しない。
8. 必要な通常コミットとmainへのpushは承諾なしに行う。長時間は15–30分を目安に区切り保存。他者の変更を保ち、force push・GitHub Actions追加/起動をしない。PDFは原則追跡しない。
9. 対象repo保存後に最新hubを読んで必要範囲だけ更新する。保存とhub更新の成否を分け、失敗は未反映項目と理由を報告する。指定の公開範囲を守り、公表・投稿を保存と同一視しない。
