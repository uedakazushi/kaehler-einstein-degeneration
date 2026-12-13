# Kähler–Einstein degeneration

更新：2026-12-13 / v1.51。**最初に [現行研究方針](00_research_plan.md) を読む。**

一般型超曲面の全超平面退化について、負Kähler–Einstein計量の距離極限と、それを同じ写像で実現する全域Lagrangianトーラス射影を研究する。現在の優先課題は、**二本の中心証明の検証・補修と公表用の執筆**である。両主結果は原稿内の証明案を内部検証中であり、外部査読・形式検証・新規性の網羅確認は未了。

[研究方針](00_research_plan.md) · [作業指示](AGENTS.md) · [研究ノート](research/notes.md) · [証明の確認範囲](research/source-audit.md) · [再開・実行方法](research/cloud-codex.md)

## 公表用の二論文

| 論文 | 正本 | 現在の中心 |
| --- | --- | --- |
| **A：一般型超曲面の全超平面退化における負Kähler–Einstein計量の距離極限** | [papers/kaehler-einstein-degeneration.tex](papers/kaehler-einstein-degeneration.tex)、v0.8 | 径尺度の立方体極限、全点対の距離比較、確率体積の極限。定量的強化は定性結果と別に検証する。 |
| **B：負Kähler–Einstein退化の距離極限を実現するLagrangian射影** | [papers/ke-lagrangian-realization.tex](papers/ke-lagrangian-realization.tex)、v0.14 | actual KE形式での全域射影、連結な全葉、全体積の正則トーラス束、特異葉の有限等方的層状化、同じ写像の距離・測度極限。 |

両稿の日本語序論に、対象・規格化・主結果案・依存関係・先行研究との差分をまとめた。既存の証明は保持している。Aの公表準備はBの完成を待たず進める。Bでは錐の充填そのものを新規性とせず、全交叉での整合、sourceを保つ相対構成、actual KE距離への適合性を検証する。

### 対象と中心主張

固定 n≥2、d≥n+3、一般位置の超平面H_i=(L_i=0)⊂P^{n+1}を取り、次数dのFは全正次元交叉に横断的、零次元交叉では非零とする。

- X_t={∏L_i+tF=0}、Ric(ω_t)=−ω_t、R=log(−log|t|²)。十分小さい全ての非零複素tを扱う。
- 極限候補 K={w∈[0,1]^d:max w_i=1, |supp w|≤n+1} は、単位Euclidean立方体を貼る内在距離を持つ。位相は単体のn骨格、ホモトピー型は binom(d−1,n+1) 個のn球の一点和。
- Aの `hd:main` は (X_t,R^{-2}g_t) のKへの全域GH収束の証明案。`hd:additive`・`hd:optimal` は固定切断での非規格化誤差O(1)、GH距離の次数1/Rを扱う。確率KE体積は成分頂点の等重み原子測度へ収束する。
- Bの `lg:publication-main` はKへの全域射影を主定理案として提示する。全葉のambient径O(1)、各葉のn次元層、唯一の最大座標がjの領域の質量1/d、同じ射影のW_pの次数1/Rを含む。定量歪みはAの `hd:additive` に依存する。

Kの位相・胞体数の命題は解析とは独立に証明した。五次曲面では30正方形とb₂=4、六次三様体では60立方体とb₃=5。GH極限・Lagrangian実現の検証完了を意味しない。

## 検証の重点と次の一手

Aでは第2–5節の定性GH収束の経路を通読し、pure・mixedの中心部分を別担当とも照合した。`hd:two-stage-comparison` は残余と法線の切断を順に外す比較原理、`hd:window-barrier` は体積・粗比較だけを用いるmixed障壁である。これにより `hd:exit` と固定窓接続が鋭い係数1を前提としない依存関係を明確にした。指定範囲に新たな反例・撤回箇所は見いだしていない。次は測度極限 `hd:weights` と、Bも使う定量版 `hd:quant-pure`・`hd:quant-mixed`・`hd:additive` を点検する。

Bでは正確な鉛筆座標と重み付き微分評価に続き、`lg:faces-model` の閉被覆・全閾値不等式の保存、sourceへの順逆移送の連続性、面での核流と全軌道の一致を詳述した。個々の法線長と円作用の整合性を入力とし、momentの値の一致だけから軌道一致を推論しない。追加証明を執筆担当と主担当が読解した。次は規格化Moserと、sourceを保つ相対Liouville・Morse–Smale・frontier・充填へ進む。**全共通形式定理・相対充填・両主結果の包括的検証は未了。**

有限等方的層状化は滑らかな等方層とfrontier条件を意味し、Whitney条件は主張しない。全葉の次元上界だけの弱い構成は強い主結果の代用にしない。作用atlas、special Lagrangian性、Hessian極限、任意の先指定保持集合、parameterに滑らかな族は後続課題。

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

有限検算は `python3 research/check_hd_minors_diameter.py` と `python3 research/check_lagrangian.py`。関連する公式を変更した場合に実行し、解析証明や全葉接着の検証と混同しない。最新の実行範囲・環境・警告は [validation.json](research/validation.json)、証明と一次文献の確認範囲は [source-audit.md](research/source-audit.md) を参照する。

GitHubのmainが正本。通常コミットで保存し、対象repoの保存後にresearch-hubを更新する。PDF・組版中間物は追跡せず、force push・GitHub Actionsは使用しない。公表用原稿の整備、数学的検証、組版、GitHub反映、公表・投稿は別の状態として扱う。
