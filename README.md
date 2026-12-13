# Kähler–Einstein degeneration

更新：2026-12-14 / v1.56。**最初に [現行研究方針](00_research_plan.md) を読む。**

横断的SNC鉛筆の負Kähler–Einstein計量の距離極限と、同じ偏極の因子への退化でそれを同じ写像によって実現する全域Lagrangianトーラス射影を研究する。全超平面退化の曲面では、同じ射影の整数像と極限混合Hodge構造の重み0、およびモノドロミー平方を比較する。現在の優先課題は、**二本の中心証明の検証・補修と公表用の執筆**である。解析・全域構成の主結果は証明案を内部検証中であり、外部査読・形式検証・新規性の網羅確認は未了。

[研究方針](00_research_plan.md) · [作業指示](AGENTS.md) · [研究ノート](research/notes.md) · [証明の確認範囲](research/source-audit.md) · [再開・実行方法](research/cloud-codex.md)

## 公表用の二論文

| 論文 | 正本 | 現在の中心 |
| --- | --- | --- |
| **A：単純正規交叉因子の横断的平滑化における負Kähler–Einstein計量の距離極限** | [papers/kaehler-einstein-degeneration.tex](papers/kaehler-einstein-degeneration.tex)、v0.12 | 交叉の連結成分を記録する立方体極限、全点対比較、交点数重み。曲面の同じ深度射影による原始的な重み0整数格子とモノドロミー平方の商はKE解析から独立。 |
| **B：負Kähler–Einstein退化の距離極限を実現するLagrangian射影** | [papers/ke-lagrangian-realization.tex](papers/ke-lagrangian-realization.tex)、v0.19 | 同じ非常に豊富な偏極の因子と比例標準類の下で、actual KE全域射影・連結な全葉・全体積の正則トーラス束・有限等方的層・同じ距離と測度を実現。整数Hodge比較は全超平面退化の曲面に限る。 |

両稿の日本語序論に、対象・規格化・主結果案・依存関係・先行研究との差分をまとめた。既存の証明は保持している。Aの公表準備はBの完成を待たず進める。Bでは錐の充填そのものを新規性とせず、全交叉での整合、sourceを保つ相対構成、actual KE距離への適合性を検証する。

### 対象と中心主張

Aの主対象は、滑らかな射影多様体M上の非空連結被約SNC因子D=ΣD_i、K_M+Dの豊富性、切断Fの全正次元交叉成分への横断性と零次元成分での非消滅を仮定する鉛筆である。`hd:main-snc`・`hd:snc` は、各交叉の連結成分を区別して作るK(D)への径尺度GH収束の証明案。`hd:snc-weight` の頂点重みは ((K_M+D)^n·D_i)/((K_M+D)^n·D)。各D_iの正値性・法線束の自明性・交叉の連結性は仮定しない。

Bの `lg:polarized-main` は、M^{n+1}上の非常に豊富な直線束H、c₁(K_M)=κc₁(H)（実コホモロジー）、d≥n+2、κ+d>0、同じ|H|の滑らかなSNC成分を仮定する。Fの横断性はAと同じ。Picard数一は不要。基底K(D)の最深交叉点を区別し、全葉のambient径O(1)、全葉のn次元層、有限tでの成分質量1/dとW_p≍1/Rを得る。追加証明と具体例は [lg_polarized.tex](papers/sections/lg_polarized.tex)。

高次数因子、二次超曲面・完全交叉上の切断、Fanoの反標準偏極、Abel多様体などが対象になる。Q³⊂P⁴上の4成分の例は(2,4)曲面で、各三重交叉が2点、基底は5個のS²の一点和とホモトピー同値（24正方形）。一般SNCでは基底次元が小さくなる場合があり、Aの仮定だけから直接Lagrangian射影を結論しない。

従来の詳細な模型では、固定 n≥2、d≥n+3、一般位置の超平面H_i=(L_i=0)⊂P^{n+1}を取り、次数dのFは全正次元交叉に横断的、零次元交叉では非零とする。

- X_t={∏L_i+tF=0}、Ric(ω_t)=−ω_t、R=log(−log|t|²)。十分小さい全ての非零複素tを扱う。
- 極限候補 K={w∈[0,1]^d:max w_i=1, |supp w|≤n+1} は、単位Euclidean立方体を貼る内在距離を持つ。位相は単体のn骨格、ホモトピー型は binom(d−1,n+1) 個のn球の一点和。
- Aの `hd:main` は (X_t,R^{-2}g_t) のKへの全域GH収束の証明案。`hd:additive`・`hd:optimal` は固定切断での非規格化誤差O(1)、GH距離の次数1/Rを扱う。確率KE体積は成分頂点の等重み原子測度へ収束する。
- Bの `lg:publication-main` はKへの全域射影を主定理案として提示する。全葉のambient径O(1)、各葉のn次元層、唯一の最大座標がjの領域の質量1/d、同じ射影のW_pの次数1/Rを含む。定量歪みはAの `hd:additive` に依存する。

Kの位相・胞体数の命題は解析とは独立に証明した。五次曲面では30正方形とb₂=4、六次三様体では60立方体とb₃=5。GH極限・Lagrangian実現の検証完了を意味しない。

### 曲面の同じ射影とHodge理論

`hd:hodge-map` は全平面退化する次数d≥5の曲面で A_t^*:H²(K,Q)→H²(X_t,Q) の像をW₀H²_limと同定する。底変換なしの射影的小解消、固定ambient分割写像と半単体的実現のホモトピー、標準特殊化写像からなる証明であり、KE距離評価を入力にしない。`hd:hodge-close` により、A_tへ一様に近づく連続射影にも同じ引き戻しが移る。Bの `lg:hodge-same-projection` は固定標識での既存のO(1/R)近接を用い、同じactual KE–Lagrangian射影にこれを適用する。後者はBの全域構成の証明状態を引き継ぐ。

五次では50節点を小解消し、中心成分は20,15,10,5,0点で吹き上げた平面となる。重み0,2,4の次元は(4,45,4)、logモノドロミーは大きさ3のJordanブロック4個と大きさ1のもの41個。これは標準Hodge理論の明示模型への適用であり、数値や一般的な双対複体–重み0同型の新規性は主張しない。`hd:hodge-integral-map` は A_t^*:H²(K,Z)→H²(X_t,Z) の原始性と U=H²(X_t,Z)∩W₀H²_lim との一致を示す。`hd:monodromy-integral-index` は U/(T−1)²H²(X_t,Z)≅(Z/d)^{binom(d−2,2)} を与え、五次では (Z/5)³、指数125となる。支持Mayer–Vietoris・整数Wang列・例外曲線の単位交叉と標準PL対合を使い、整数重みスペクトル系列の退化を仮定しない。全てのd≥5でlog Tの最小整数分母は2（`hd:log-monodromy-denominator`）。Tの全整数共役類とLMHSの拡大類は未決定。格子の群構造は既知のcritical/cocritical群理論と比較し、実際の射影・モノドロミーへの適用の新規性は網羅確認が必要である。

## 検証の重点と次の一手

Aでは定性GH経路に続き、成分質量・source近傍の質量・compact exhaustionと定量誤差の証明を主担当と別担当が読解した。新しい `hd:source-mass` は ν_t{‖F‖≤δ}≤Cδ²(1+|logδ|)^(n−1) を全ての小さいtに一様に与え、`hd:component-exhaustion` は成分内部から同じ写像の弱収束を直接示す。有限領域のCalabi評価での楕円性の損失と、深度に応じた誤差を積分してO(1)に収める量化も明記した。可変切断Θ_tのW_p≍R^(−1−1/p)と固定切断A_tのW_p≍R^(−1)は、写像を区別して述べる。

Bでは規格化・相対骨格・充填に続き、全域エネルギー移送、tame Moser、全交叉の共通管系、および最終のKへの射影と体積積分を指定入力の下で読解した。一般の対数場の評価をAへ統合し、局所円平均と全域移送の解析入力を区別した。共通管系には有限被覆の帰納と滑らかな原始形式の評価を補い、`lg:full-normal-disks` により交叉全体での円板積分を明示した。配置の置換対称性を仮定せず、同じ射影の各成分領域の質量1/dを計算する。

一般SNC化では、成分の曲率誤差、法線座標のcocycle、成分付き連続射影・接続、補助選択の影響、残余点を保持する逆枝、球体積・輸送の貼合せを補強した。**この点検を共通解析基盤全体の独立検証とせず、外部査読・新規性の網羅確認は未了とする。** Aの `hd_analytic_inputs.tex` で、xy=tzが非Q-factorialで小解消後も相対標準束の豊富性が失われるためRuan/Zhangを直接適用できない点と、TWWYの正確な入力を記した。Bの `lg_proof_guide.tex` は主線と各結論の入力を示す。次はこの構成に沿う公表前の解析・新規性比較と、Tの全整数構造・LMHS拡大類に必要な追加データの特定である。

有限等方的層状化は滑らかな等方層とfrontier条件を意味し、Whitney条件は主張しない。指定範囲の内部点検、有限計算、組版、外部査読・形式検証を区別する。作用atlas、special Lagrangian性、Hessian極限、任意の先指定保持集合、parameterに滑らかな族は後続課題。

## 保持する独立稿と再現資産

| 資料 | 役割 |
| --- | --- |
| [ke-local-stability.tex](papers/ke-local-stability.tex) | Part IV v1.17。全深部三重点の局所安定性、固定深度模型のO(1/m)最適性、閉corner、source-free neckと固定end。従来の本文をそのまま保持。 |
| [cubical-gh-limit.tex](papers/cubical-gh-limit.tex) | Part V v1.10。有限cubical複体・整数ホモロジー・pruning–transport。actual適用はCP/PBE付き。 |
| [punctured-neck-scattering.tex](papers/punctured-neck-scattering.tex) | 条件付きの解析入力を明記した技術稿。 |
| [source-free-comparison.tex](papers/source-free-comparison.tex) | source-free領域の補助原稿。 |
| [research/](research/)・[scripts/](scripts/) | 現行ノート、文献・検証状態、有限計算のコード・必要な証明書。 |

他repoとの分担：固定SNC補空間は `multiscale-kaehler-einstein`、曲面のactual構成と五次・六次の作用atlasは `surface-lagrangian-torus-fibration`、球面・単体基底の独立構成は `hypersurface-torus-fibrations` を正本とする。固定空間の結果から退化族の一様性を推論せず、Aの直接証明とCP/PBE/TCの検証を区別する。詳細な定理・確認版は研究ノートに置く。

## 組版・確認・保存

リポジトリ直下で次を実行する。

```sh
latexmk papers/kaehler-einstein-degeneration.tex
latexmk papers/ke-lagrangian-realization.tex
```

局所解析稿は `latexmk papers/ke-local-stability.tex`。全稿は `latexmk`。LuaLaTeX・LuaTeX-ja・Harano Ajiと標準数学パッケージを使い、PDF/SyncTeXは `build/` に出力する。VS Codeはrepo全体を開き、LaTeX Workshopの既定latexmkレシピを使う。

有限検算は `python3 research/check_hd_minors_diameter.py` と `python3 research/check_lagrangian.py`。整数格子は `python3 research/check_hodge_integral.py`（Python 3・SymPy、d=5,6,7の境界行列とSmith標準形）で再現する。関連する公式を変更した場合に実行し、解析証明や全葉接着の検証と混同しない。最新の実行範囲・環境・警告は [validation.json](research/validation.json)、証明と一次文献の確認範囲は [source-audit.md](research/source-audit.md) を参照する。

GitHubのmainが正本。通常コミットで保存し、対象repoの保存後にresearch-hubを更新する。PDF・組版中間物は追跡せず、force push・GitHub Actionsは使用しない。公表用原稿の整備、数学的検証、組版、GitHub反映、公表・投稿は別の状態として扱う。
