# Cloud Codexでの任意次元KE–Lagrangian–GH研究の実行と再開

2026-12-12 / v1.16

研究目標・優先順位は [研究方針](../00_research_plan.md)、保存・研究一般の規則は [AGENTS.md](../AGENTS.md)、技術的な未解決課題は [研究ノート](notes.md) を正本とする。本書は環境・実行と再開を補う。

## 現在の再開先

[同時実現稿](../papers/ke-lagrangian-realization.tex) と [ノート](notes.md) 冒頭で部分結果と制限を確認。第16節と第20節を区別する。後者は全域の弱い解で全葉の次元を制御するが、球外の特異葉の層状化は未解決。第22–27節に全交叉の同時構成と全域実現の証明案がある。定理26.3・27.1、系27.2、命題27.3から依存を遡る。基底 K、恒等写像 p_t、各最大添字の質量 1/d を含む。距離稿の確認と並行して公表用の構成と文献比較を進める。組版は `latexmk papers/ke-lagrangian-realization.tex`、重み・留数・包含グラフ、模型と半径移送の微分、法線の移行、単体の骨格への近似、三段の周期、切断した moment の微分、残余の総体積・立方体の面の有限検算は `python3 research/check_lagrangian.py`。

[独立稿](../papers/higher-dimensional-ke-limit.tex) と [ノート冒頭](notes.md) を開く。最優先は actual KE–Lagrangian fibration と同じ射影の GH 同時実現。距離稿の定性証明案の必要な検証と、ノート冒頭の pure NC の相対 Moser・mixed source の作用/reduction・core 接着を直ちに並行して進める。GH 単独の完成で終了しない。第5節までの定性版と、第9–10節の定量的強化を別々に点検する。第11–12節の球体積、歪み制約下の輸送、混合点での両側評価と正則領域のファイバーは追加の成果である。第13–14節は連結な被約単純正規交叉因子の横断的な鉛筆に関する拡張で、主予想の証明とは分けて確認する。TeX と SymPy を有効化してから `latexmk papers/higher-dimensional-ke-limit.tex`、`python3 research/check_hd_minors_diameter.py` を実行できる。後者は混合小行列式と直径の有限検算である。

## 開始指示

> kaehler-einstein-degeneration の main、research-hub の該当項目、00_research_plan.md、AGENTS.md、research/notes.md を読み、任意次元・固定次数で actual 負KE形式に関する全域 Lagrangian torus fibration と、同じ合成射影による径尺度GH・確率測度極限の同時実現を最優先目標に研究を進めて下さい。GH単独は中間目標であり、距離稿の必要な検証とLagrangian構成を直ちに並行して進めて下さい。全fiberの連結性、全正則fiberのactual ω_t に対するLagrangian性、特異fiberのisotropic stratification、全域ambient距離の歪みを達成基準とします。6次三様体を一般次元化の試験例とし、pure NCの相対Moser、mixed sourceの作用・reduction、共通moment・全葉接着、coreの相対充填と深度近似への適合性を具体的に証明して下さい。CP/PBE/TC全検証、最適収束率や一般SNC化を前提にしないで下さい。研究方針に従って既存成果を保持し、未解決の証明・反例探索・文献調査・必要な計算を進め、数学的区切りで約15分を目安に通常コミットでmainに保存し、実行可能な間は次の課題へ進んで下さい。research-hubも実質的な区切りで更新して下さい。

## 環境

既存の複数repo環境を流用してよい。主作業repoは本repo。以下の読取・書込権限を実際のCloud環境で確認する。

| repo | 用途 |
| --- | --- |
| [kaehler-einstein-degeneration](https://github.com/uedakazushi/kaehler-einstein-degeneration) | 主作業、mainへの保存 |
| [surface-lagrangian-torus-fibration](https://github.com/uedakazushi/surface-lagrangian-torus-fibration) | 曲面直接GH証明・依存表の参照 |
| [multiscale-kaehler-einstein](https://github.com/uedakazushi/multiscale-kaehler-einstein) | 一般固定SNC解析の参照 |
| [threefold-lagrangian-torus-fibration](https://github.com/uedakazushi/threefold-lagrangian-torus-fibration) | 同時実現に用いる局所特異模型・相対充填の参照 |
| [research-hub](https://github.com/uedakazushi/research-hub) | 入口・実質的な進捗更新、mainへの保存 |

Git、Python 3、LuaLaTeX・LuaTeX-ja（ltjsarticle、Harano Aji）、latexmk、現行原稿が使用する標準TeXパッケージ。計算スクリプトに必要な追加Python依存は実際のimport・再現手順に従って導入する。一次文献とGitHubへのネットワーク・認証は環境側で設定し、トークン等をコミットしない。Cloud側の接続・Publish・タスク起動は本書の整備とは別である。

## 再開と保存前の確認

本repoのルートで既存の仕組みを利用する。事前検査例（依存をインストールするコマンドではない）：

```bash
git status --short
git rev-parse HEAD
python3 --version
command -v latexmk lualatex
kpsewhich ltjsarticle.cls
git diff --check
```

参照repoは実際のcheckoutまたは読取可能なGitHubの定理本文で確認する。使用する定理・仮定・版をノートに明記する。Cloudでの認証済みpushは別途確認する。

独立稿の組版は冒頭を参照。Part IV/V を変更した場合の組版は `latexmk papers/kaehler-einstein-degeneration.tex` または `latexmk papers/cubical-gh-limit.tex`。現行 .latexmkrc に従い build/ にPDF/SyncTeXを出力する。組版・log・変更頁の表示は別々に確認する。既存の計算証明書の一括検査は `python3 scripts/run_checks.py`、cap前因子は `python3 research/check_capped_prefactor.py`（関連変更時）。一括検査は scripts 以下のPythonを順に実行するため、新しい補助ツールを安易に同じ場所へ置かない。静的検査・有限計算・組版は解析証明の代用ではない。

保存は git fetch origin、変更差分確認、自分の変更だけ通常コミット、並行変更を保持して通常push、origin/mainを確認する。実質的な成果・障害・方針変更があれば対象repo保存後にhubを更新する。force push・GitHub Actionsの追加/起動は禁止。毎回の保存のために全計算・全稿組版を要求せず、未実行を明記する。作業制約・push失敗の場合は安全な再開点を確保し理由を報告する。サービスの実行時間制限を超えた継続や自動再起動を保証しない。
