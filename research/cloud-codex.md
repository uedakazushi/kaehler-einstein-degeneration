# 二本の公表用原稿：実行と再開

2026-12-13 / v1.20

研究の目標は [研究方針](../00_research_plan.md)、保存・一般規則は [AGENTS.md](../AGENTS.md)、数学的な再開先は [ノート](notes.md) と [証明の確認範囲](source-audit.md)。新しい一般化より、主結果の検証・補修と執筆を優先する。

## 現在の着手先

- A：`papers/kaehler-einstein-degeneration.tex`。定性GH経路、成分質量とsource近傍・exhaustion、定量誤差と加法比較を指定範囲で内部点検済み。Θ_tと固定切断A_tではW_pの次数が異なる。次は `hd:primal-coarse`・`hd:ball` のBへの適用領域を、`lg:tube-flow`・`lg:global-energy` と対照する。定性・測度の公表用整理と一次比較も進める。
- B：`papers/ke-lagrangian-realization.tex`。正確な鉛筆座標・固定残余商に続き、角を保つ規格化、source法線の反発、相対骨格と充填を指定入力の下で読解した。次は `lg:global-energy` → `lg:tame`・`lg:system` の全域移送と共通管系の帰納を優先する。その後 `lg:direct`・`lg:direct-mass` のKとの同定・全葉の深度・正確な体積式を組み立てる。
- Part IV：`papers/ke-local-stability.tex`。既存の局所解析の正本。Part Vは `papers/cubical-gh-limit.tex`。Aの直接証明とCP/PBE/TC package自体の検証を混同しない。

## 継続時の指示

> research-hubの該当項目、対象repoのmain、00_research_plan.md、AGENTS.mdを読み、距離論文Aとactual KE–Lagrangian–GH同時実現論文Bの公表準備を進めて下さい。Aの定性・測度・定量誤差と、Bの規格化・相対骨格・充填についての指定範囲の点検を踏まえ、Aの局所場・球体積を使うBの全域エネルギーと共通管系の帰納を先に確認し、正確な射影と成分体積の最終組立てへ進んで下さい。新しい一般化より中心証明の補修を優先し、各補題の上流入力を追って下さい。定性結果と定量強化、有限等方的層状化、原稿の証明と独立検証を区別して下さい。有効な証明・反例を保持し、数学的区切りで通常コミットしてmainに保存し、その後最新のresearch-hubを必要範囲だけ更新して下さい。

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
