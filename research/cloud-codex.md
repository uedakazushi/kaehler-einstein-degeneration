# 二本の公表用原稿：実行と再開

2026-12-14 / v1.24（研究資料v1.56、A v0.12、B v0.19）

研究の目標は [研究方針](../00_research_plan.md)、保存・一般規則は [AGENTS.md](../AGENTS.md)、数学的な再開先は [ノート](notes.md) と [証明の確認範囲](source-audit.md)。Bには同じ偏極の因子への限定拡張を組み込み、その追加入力を点検した上で、主結果の検証・補修と執筆を優先する。

## 現在の着手先

- Bの一般化：`papers/sections/lg_polarized.tex`。c₁(K_M)=κc₁(H)、同じ非常に豊富なHのSNC成分、d≥n+2、κ+d>0。滑らかな正確積座標、比例曲率と相対Liouville、最深点を保持する残余錐、全葉次元、厳密な質量1/dとW_p≍1/Rを証明。Q³上の4成分による(2,4)曲面を明示例とする。一般SNC全体や整数Hodge比較へ拡張済みとは扱わない。

- A：`papers/kaehler-einstein-degeneration.tex`。横断的SNC鉛筆を主対象とし、一般化に固有の入力を点検済み。次は共通解析の外部入力と一般主定理の引用・新規性比較を一次資料で詰める。曲面の `hd:hodge-map`・`hd:hodge-integral-map`・`hd:monodromy-integral-index` はKE解析から独立した証明を持ち、内部クロスレビュー済み。
- B：`papers/ke-lagrangian-realization.tex`。全域エネルギーとtame移送、共通管系、固定残余、規格化、相対骨格・充填、Kへの同定と全底での体積積分を指定入力の下で読解。同じactual射影の整数重み0実現は `lg:hodge-same-projection` にAとのホモトピーから適用する。次は直接経路を主線とする本文配置と依存関係を整える。外部入力を含む独立検証・外部査読は未了。
- 整数Hodgeの到達点：d≥5の全平面退化で U=A_t*H²(K,ℤ)=L∩W₀H²_lim(ℚ) は飽和し、U/(T−1)²L≅(ℤ/dℤ)^{binom(d−2,2)}。五次は余核(ℤ/5ℤ)³、指数125。全d≥5でlog Tの最小分母は2。証明はAの整数二節を正本とする。次課題はTの全整数共役類、LMHSの拡大類と周期。標準的な双対複体–W₀同型・PL対合、今回の具体的射影と整数包含、未解決の復元問題を区別し、新規性の網羅調査は未了とする。
- Part IV：`papers/ke-local-stability.tex`。既存の局所解析の正本。Part Vは `papers/cubical-gh-limit.tex`。Aの直接証明とCP/PBE/TC package自体の検証を混同しない。

## 継続時の指示

> research-hubと対象repoの最新main、00_research_plan.md、AGENTS.md、source-audit.mdを読み、公表用の二稿を仕上げて下さい。Aは共通解析入力の原典比較を継続し、Bは現在記録された内部点検を踏まえて直接証明の主線と読者用の依存表を整えて下さい。整数重み零格子の飽和性とモノドロミー平方の余核はAの本文に証明があるので、次の整数課題はT全体の作用とLMHSの拡大類・周期を対象にして下さい。既に読んだ中心経路を未確認として繰り返し列挙せず、具体的な未検証の外部入力・引用・反例の可能性を対象にして下さい。新規性比較は対象、形式、尺度、全域性を一次資料で照合して下さい。現行の有効な証明を保持し、本文を移す場合は全input・TeX root・参照・設定を整合させて下さい。主張の確実性、内部点検、計算、組版、公表を区別し、通常コミットでmainへ保存した後、最新research-hubを必要範囲だけ更新して下さい。

## 環境と再生成

Git、Python 3、LuaLaTeX・LuaTeX-ja（ltjsarticle）、Harano Aji、latexmk、原稿が使う標準数学パッケージを用いる。計算スクリプトの追加依存はimportに従う。ネットワーク・GitHub認証は環境側で設定し、秘密情報をコミットしない。TeXエンジンの存在だけでformat・和文パッケージの可用性を推定しない。

```sh
command -v latexmk lualatex
kpsewhich lualatex.fmt
kpsewhich ltjsarticle.cls
latexmk papers/kaehler-einstein-degeneration.tex
latexmk papers/ke-lagrangian-realization.tex
```

`.latexmkrc` は `-cd` 相当で主稿のディレクトリを基準にし、PDF/SyncTeXを `build/` に出力する。VS Codeはrepo全体を開き、既定のLaTeX Workshop recipeを使う。環境固有のTEXMFパスを共有設定へ固定しない。全稿は `latexmk`、局所解析だけなら `latexmk papers/ke-local-stability.tex`。

関連する公式を変更したときの有限検算：

```sh
python3 research/check_hd_minors_diameter.py
python3 research/check_lagrangian.py
```

Part IVのcap前因子は `python3 research/check_capped_prefactor.py`。既存証明書一括は `python3 scripts/run_checks.py` だが、毎回全件を反復する必要はない。どの公式・範囲を検査したかを記し、解析証明の検証へ格上げしない。組版・参照/引用・変更頁の表示も別々に確認する。

## 保存

変更前と保存前に最新main・差分を確認し、他者の変更を保つ。通常コミットでmainへ反映し、GitHubのheadを確認する。Git転送が使えず認証済みGitHub APIが使える場合は、最新headを親とする通常コミットと非force ref更新で保存してよい。force push・GitHub Actionsの追加/起動は禁止。

対象repo保存後に最新hubを再読し、主要結果・主張の状態・核心・次の一手・再開先を更新する。対象repoとhubの成否は別々に確認。push不能時は緊急保存し、未反映項目と理由を報告する。有限な実行時間を超えた自動継続は保証しない。
