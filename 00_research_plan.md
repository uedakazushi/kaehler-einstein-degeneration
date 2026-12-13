# 現行研究方針：横断的 SNC 鉛筆の負 Kähler–Einstein 退化

更新：2026-12-14 / v1.56。主稿A v0.12、同時実現稿B v0.19。局所解析稿 Part IV v1.17、条件付き距離稿 Part V v1.10。

## 1. 現在の目標と公表の順序

**最優先は、任意次元の距離極限と actual KE–Lagrangian–GH 同時実現の二本の論文を、独立に検証できる公表用原稿へ仕上げることである。** Bには同じ非常に豊富な偏極の因子への拡張を組み込み、既存の構成が実際に必要とする条件を明確にする。中心証明の反例を意識した点検、補題の補修、一次文献比較、読者本位の執筆を優先する。両主張には原稿内の証明案があるが、その存在と正しさの包括的確認は区別する。

数学的な最終目標は引き続き、actual 負KE形式の全域 Lagrangian トーラス射影が同じ写像で全域距離極限と確率測度極限を実現することである。距離論文Aには独立の公表価値があり、論文Bの完成をAの公表準備の条件にしない。BがAのどの定理を使うかを明示する。外部査読・形式検証・新規性の網羅確認は未了である。

[KE/GH/Lagrangian研究群の方針](https://github.com/uedakazushi/research-hub/blob/main/research-groups/ke-gh-lagrangian.md)に従い、Aの既存の一般SNC拡張を限定して点検した。成分の非正曲率、非自明な法線束、非連結交叉を扱う論証を補強できたため、Aの主対象を横断的SNC鉛筆へ整理した。全超平面退化の有効な距離・測度・最適率・局所場の証明は全て保持し、明示例と解析の展開の中心とする。これは一般SNCに関する全ての退化への拡張ではなく、共通の解析基盤の独立検証完了も意味しない。

Hodgeとの橋として、次数d≥5の曲面で、Aの具体的な深度射影の整数像が U=H²(X_t,Z)∩W₀H²_lim に一致し原始的であること、および U/(T−1)²H²(X_t,Z)≅(Z/d)^{binom(d−2,2)} を示す。既知の双対複体–重み0同型・Picard–Lefschetz対合・単体格子の群構造と、実際の射影による整数同定を区別する。KE解析から独立した証明であり、Bには射影の一様近接性を通して接続する。log Tの最小整数分母は2と決定した。LMHS全体、Tの整数共役類、積分アフィン構造の復元は未解決とし、この適用の新規性の網羅確認も必要である。

| 原稿 | 中心結果と役割 | 証明の状態 |
| --- | --- | --- |
| **A・主稿** [kaehler-einstein-degeneration.tex](papers/kaehler-einstein-degeneration.tex) | 横断的SNC鉛筆の径尺度の立方体極限と交点数重み。全超平面退化の明示的幾何、曲面の同じ射影による重み0整数格子とモノドロミー平方の商。 | `hd:main-snc` 以下の解析は証明案を内部点検中。`hd:hodge-integral-map`・`hd:monodromy-integral-index` はKE距離評価から独立した証明と限定的な内部点検。定性・定量・Hodgeの依存を分ける。 |
| **B** [ke-lagrangian-realization.tex](papers/ke-lagrangian-realization.tex) | actual KE形式での全域射影、連結な全葉、全体積の正則トーラス束、有限等方的層状化、Aと同じ距離・測度極限。曲面では同じ射影による重み0実現。 | `lg:result`・`lg:direct` 以下に証明案。`lg:hodge-same-projection` は構成と固定標識での近接評価を入力とする系。外部査読・形式検証は未了。 |
| 局所解析稿 [ke-local-stability.tex](papers/ke-local-stability.tex) | Part IV：全深部三重点、閉corner、source-free neck、固定endの周期。 | 既存の限定された内部点検を保持。A・Bの全証明の検証とは別。 |
| [cubical-gh-limit.tex](papers/cubical-gh-limit.tex) | Part V：有限複体と条件付き pruning–transport。 | actual曲面への適用は CP/PBE 付き。Aの直接証明をこれらの仮定自体の検証としない。 |

主稿Aは本文を持つ上記のファイルと分割節を正本とする。局所解析稿と本文を二重管理しない。補助稿 `punctured-neck-scattering.tex`・`source-free-comparison.tex` の有効な証明も保持する。技術的詳細・局所成果・他repoへの依存の正本は [研究ノート](research/notes.md) と各論文である。

## 2. 共通の対象と主張の境界

Aの一般対象は、滑らかな連結射影多様体M、非空連結被約SNC因子D=ΣD_i、K_M+Dの豊富性、全正次元交叉成分へのFの横断性と零次元成分での非消滅を仮定する鉛筆X_t={∏σ_i+tF=0}である。K(D)は各交叉の連結成分を区別する立方体複体で、頂点重みは ((K_M+D)^n·D_i)/((K_M+D)^n·D)。各D_iの豊富性、法線束の自明性、交叉の連結性は要しない。

Bの一般化 `lg:polarized-main` は、M^{n+1} 上の非常に豊富な H、c₁(K_M)=κc₁(H) in H²(M,R)、d≥n+2、κ+d>0、同じ |H| の滑らかな相異なるSNC成分と上記Fの横断性を仮定する。Picard数一は不要。滑らかな正確鉛筆座標、比例曲率による相対規格化、正留数のLiouville場、最深点を区別した残余錐により既存の構成を移す。全葉の強い条件・同じ写像の距離と体積を保ち、各成分質量は各tで1/d。m=H^{n+1}の場合、基底は m binom(d,n+1)−binom(d−1,n) 個のn球の一点和とホモトピー同値である。証明と例は `papers/sections/lg_polarized.tex`。共通解析・相対充填の検証状態は既存稿を引き継ぐ。

射影空間の高次数成分、二次超曲面・完全交叉、反標準偏極のFano、Abel・c₁(K)=0・標準偏極多様体を含む。Q³上の4成分は(2,4)曲面で、各三重交叉2点、基底は5個のS²の一点和。任意の一般SNCには拡張していない。Q₂∪S₃⊂P³はAの条件を満たすが基底が区間となり、直接Lagrangian射影には次元障害がある。一般SNCの将来目標はX_t→B_t→K(D)とする。

以下の全超平面退化は両稿の詳細な模型であり、現在の整数Hodge比較の対象は引き続きこの曲面の場合に限る。

固定 n≥2、d≥n+3、一般位置の超平面 H_i=(L_i=0)⊂P^{n+1} を取る。次数dの F の零点は全ての正次元交叉に横断的、零次元交叉では F≠0 とする。X_t={∏L_i+tF=0}、Ric(ω_t)=−ω_t、L=−log|t|²、R=log L。十分小さい**全ての非零複素t**を対象とし、定数は n,d、配置、F、固定補助データに依存してよい。

K=C_{d,n+1}={w∈[0,1]^d:max w_i=1, |supp w|≤n+1} に単位Euclidean立方体を貼る内在距離を入れる。Aは (X_t,R^{-2}g_t) の全域GH極限を扱う。Bでは全葉の actual ambient 径、同じ射影の全点対の歪み、同じ射影による確率KE体積を同時に扱う。補助形式での束や局所トーラスの存在だけではBの目標を満たさない。

Bの証明案は基底K、全葉の径O(1)、各葉のn次元Lagrangian層、唯一の最大座標がjの領域の各tでの質量1/dを含む。`lg:direct`・`lg:all-dimension`・`lg:direct-mass` の依存鎖とともに検証する。有限等方的層状化はfrontier条件を含むがWhitney条件は主張しない。全測度の正則部、全葉の次元上界、有限等方的層状化を区別する。

作用atlas、special Lagrangian性、Hessian極限計量、tに滑らかな族、任意の先指定保持近傍、次数一様性、非横断的退化、任意のSNC退化族への拡張は後続課題。一般SNC鉛筆のAの定理を、そのままBの一般SNC定理として扱わない。原稿にある有効な強化・反例・証明は保持する。

## 3. 次の作業：証明の検証と執筆

### 論文A

1. volume→pure/mixed→distancesの定性経路に続き、`hd_measure.tex`・`hd_quantitative.tex`・`hd_additive.tex` を主担当と別担当が読解した。成分重みのStokes計算、全ての小さいtに一様なsource質量上界、成分内部のcompact exhaustion、W_pの上下界、有限領域の冪誤差と加法誤差O(1)への積分を確認した。これは本文と指定入力の内部点検であり、外部査読・形式証明ではない。
2. 可変切断Θ_tのW_p≍R^(−1−1/p)と固定切断A_t=Λ_t/RのW_p≍R^(−1)を区別する。source質量上界と成分重みだけから弱収束を導く経路を、定量距離の証明に依存させない。
3. `hd:primal-coarse`・`hd:ball` を主担当と別担当が読解し、Bへの入力を整理した。一般係数の対数場は係数和aの項を加えて統一できる。零和の場は `lg:tube-flow`、一般係数は `lg:log-gradient` に用いる。全域の `lg:global-energy` は別にconnector・heat・widthから閉じ、球体積・場の評価を直接使わない。
4. `hd_snc.tex`・`hd_snc_rates.tex` の一般化に固有の入力を点検した。固定大域Hermitian深度、局所座標の単元、残余点を保持する逆枝、交叉成分付き接続、球体積と輸送の有限複体幾何を補強した。定量評価は共通のvolume/coarse/exit・Calabi/mixed評価を入力とすることを明記し、全解析の独立検証と区別する。
5. `hd_hodge.tex`・`hd_hodge_integral.tex`・`hd_hodge_monodromy.tex` が曲面の同じ射影の有理比較、整数飽和性、モノドロミー平方の余核を与える。例外曲線による支持Gysin写像の分裂、整数Wang列、成分因子の直和分離、Poincaré随伴と三角形Gramを主担当・別担当が読解した。標準Hodge理論・PL公式・単体格子の群構造は既知として扱い、全整数重みスペクトル系列の退化を仮定しない。

### 論文B

1. 正確な鉛筆座標、重み付き微分、固定残余商に続き、`lg_normalize.tex` 全文を主担当と別担当が読解した。法線円板の面積と周期、規格化した形式の微分、角でのsource法線の一階微分の延長、面上のMoser場の合成を明示した。共通管系の全結論は入力として区別する。
2. `lg_weinstein.tex` を主担当が読解し、source法線の線形化が+1/2 Idである計算と接性補正の正性を補った。`lg_filling.tex` は相対Liouville定理の結論を入力として主担当と別担当が読解した。相対Morse–Smale、骨格のfrontier条件、閉境界商、退出時刻と錐の連続性に、指定入力の下で撤回を要する箇所は見いだしていない。
3. `lg_energy.tex`・`lg_tubes.tex`・`lg_simultaneous.tex`・`lg_system.tex` の指定された移送・帰納を主担当と別担当が読解した。任意時間区間のエネルギー、正逆流、Bに依存しない初期時間、tame二次形式、比較不能な管の分離、保護した積領域、変更の原始形式を明記した。これらの入力の下で新たな撤回要因は見いだしていない。
4. `lg:direct`・`lg:all-dimension`・`lg:direct-mass` の最終組立てを点検した。`lg:full-normal-disks` は全交叉上の法線円板束と、λ→ε→小さいTの順序を明示する。曲率を含む全底での積分と包除により、配置の対称性なしに各tで質量1/dとW_p≍1/Rを得る。

### 次の具体的な一手

第一に、Aの外部入力表 `hd_analytic_inputs.tex` を基準に、定量Calabi/mixed評価までの一次比較と新規性確認を詰める。xy=tzは非Q-factorialで、小解消後の相対標準束は例外曲線上で次数零になるため、Ruan/Zhangの定理をそのまま適用できない。Aの直接証明が担う範囲を維持し、全証明検証済みとは表示しない。第二に、Bの `lg_proof_guide.tex` が示す全域移送・共通管系・固定残余・相対充填・直接射影の主線に沿い、各結論の最小入力を読者が追える形へ整える。第三に、整数重み零格子とモノドロミー平方の余核を出発点として、Tの全整数共役類・LMHS拡大類と周期に必要な追加データを特定する。単体格子のSmith標準形は既知のcritical/cocritical群理論と比較し、それだけを新規性としない。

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
