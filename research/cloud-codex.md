# Cloud Codexでの任意次元KE–GH研究の実行と再開

2026-12-12 / v1.4

研究目標・優先順位は [研究方針](../00_research_plan.md)、保存・研究一般の規則は [AGENTS.md](../AGENTS.md)、技術的な未解決課題は [研究ノート](notes.md) を正本とする。本書は環境・実行と再開を補う。

## 現在の再開先

[独立稿](../papers/higher-dimensional-ke-limit.tex) と [ノート冒頭](notes.md) を開く。主予想への無条件証明案の検証を優先する。第5節までの定性版と、第9–10節の定量的強化を別々に点検する。第11–12節の球体積、歪み制約下の輸送、混合点での両側評価と正則領域のファイバーは追加の成果である。第13–14節は連結な被約単純正規交叉因子の横断的な鉛筆に関する拡張で、主予想の証明とは分けて確認する。TeX と SymPy を有効化してから `latexmk papers/higher-dimensional-ke-limit.tex`、`python3 research/check_hd_minors_diameter.py` を実行できる。後者は混合小行列式と直径の有限検算である。

## 開始指示

> kaehler-einstein-degeneration の main、research-hub の該当項目、00_research_plan.md、AGENTS.md、research/notes.md を読み、Part V の conj:higher-dimensional-limit の任意次元・固定次数での無条件証明を最優先に研究を進めて下さい。6次三様体は一般化の試験例とし、曲面固有の精密化、CP/PBE/TCの全検証、Lagrangian同時実現をGHの完成条件にしないで下さい。Pure NC と mixed source の解析、sharp co-Gram、短いconnector、大域距離比較に必要な最小条件を抽出し、具体的な証明・反例・文献調査・必要な計算を進めて下さい。数学的な区切りで約15分を目安に現行資料を通常コミットでmainへ保存し、実行可能な間は次の未解決課題へ進んで下さい。研究方針に従い既存成果を保持し、仮定・量化・証明の状態・次の着手方法を明記してresearch-hubも実質的な区切りで更新して下さい。

## 環境

既存の複数repo環境を流用してよい。主作業repoは本repo。以下の読取・書込権限を実際のCloud環境で確認する。

| repo | 用途 |
| --- | --- |
| [kaehler-einstein-degeneration](https://github.com/uedakazushi/kaehler-einstein-degeneration) | 主作業、mainへの保存 |
| [surface-lagrangian-torus-fibration](https://github.com/uedakazushi/surface-lagrangian-torus-fibration) | 曲面直接GH証明・依存表の参照 |
| [multiscale-kaehler-einstein](https://github.com/uedakazushi/multiscale-kaehler-einstein) | 一般固定SNC解析の参照 |
| [threefold-lagrangian-torus-fibration](https://github.com/uedakazushi/threefold-lagrangian-torus-fibration) | 後続の同時実現（必要時参照） |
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
