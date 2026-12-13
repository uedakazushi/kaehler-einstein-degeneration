# 現行原稿の証明状態と監査範囲

2026-12-14 / v1.29。研究資料v1.56、Part IV v1.17・Part V v1.10。

本書は現在有効な主張と、実際に確認した範囲をまとめる。原資料の回収元・版・hashは `source-manifest.json` と `migration.md`、組版・計算・表示の実行記録は `validation.json` が正本である。原稿に証明があること、今回その証明を読んだこと、計算・形式証明による確認を区別する。

## 公表準備稿の確認範囲（2026-12-14）

A v0.12では、一般SNC化と有理Hodge比較の限定点検に加え、同じ深度射影の整数像の飽和性、モノドロミー平方の余核、log Tの最小分母2を証明・内部クロスレビューした。解析の外部入力も原典の仮定と照合した。B v0.19では同じ偏極の因子への拡張を執筆し、正確積座標、比例曲率、相対Liouville、成分標識付き接着、全葉次元と質量を限定点検した。既存の整数Hodge適用と証明案内を保持し、整数比較の対象を一般化したとはしない。下表は現在の内部点検範囲であり、各上流定理や外部文献の全証明を含む形式検証・外部査読ではない。

| 対象 | 実際の点検 | 適用限界・別途の入力 |
| --- | --- | --- |
| Aの一般SNC定性拡張 | 別担当が `hd_snc.tex` とvolume/pure/mixed/distanceの指定依存を読解し、主担当が変更箇所を照合。負になり得る曲率の吸収、非自明法線束の極限cocycle、成分付き射影の連続性・全射性・接続、Hermitian補助選択の影響を補強。 | 個々のD_iの正値性・法線束自明性・交叉連結性を追加せずに処理。横断的鉛筆とK_M+D ampleは保持。共通解析基盤全体の外部原典との全面照合ではない。 |
| Aの一般SNC定量拡張 | 別担当が `hd_snc_rates.tex` と指定依存を読解し、主担当が変更箇所を照合。残余点Qを保持する逆枝、比較領域のcompactness、大域深度の障壁微分、成分付き複体の輸送、正次元残余の球体積を確認。 | 基礎のvolume/coarse/exit・Calabi/mixed評価を入力とする。これらの全証明を今回独立に再証明したものではない。輸送の非零両側評価はq≥2。 |
| Aの深度射影とHodge | 執筆担当・別担当・主担当が `hd_hodge.tex` を読解。xy=tzの小解消、一般次数の節点・成分数、ambient分割と半単体的実現の共通台ホモトピー、特殊化、Hodge–Tate性、Tate捻り、Jordan型、明示的retractionを確認。 | KE距離評価に依存しない。有理係数の写像同定。ABW・Morrison・KLSVの指定箇所を一次資料で照合。この有理節だけでは整数飽和性を結論しない。整数強化は次の二行、LMHS拡大類・分裂は未解決。外部査読・形式証明ではない。 |
| Aの整数重み零格子 | 執筆担当・別担当・主担当が `hd_hodge_integral.tex` を全文読解。例外曲線の単位交叉、中心の整数MV、支持MVの総次数、Thom同型、Gysinの整数左逆、Wang列、成分因子類の直和分離から原始性まで確認。 | 指定した全平面退化の小解消を使用。整数重みスペクトル系列の退化を仮定しない。一般の半安定族への無条件の拡張ではない。 |
| Aのモノドロミー平方 | 主担当が執筆し別の二担当が全文を読解。PL対合の係数、edgeの双対性、整数随伴の全射性、Λ³A_{d−1}、Smith標準形を照合。余核(Z/d)^{binom(d−2,2)}とlog Tの分母2を確認。 | SVの一般PL公式を使い、K3固有の整数定理を流用しない。T全体の整数共役類やLMHS拡大類は未決定。d=5,6,7の境界行列による有限検算は一般証明を代替しない。 |
| Bの同偏極拡張 | `lg_polarized.tex` の正確積座標、初期capと標識付き移送、規格化、Liouville正値余裕、残余錐、最大交叉点の標識、次数一トーラス、還元体積を主担当・別担当で照合。Bertini・連結性はStacks Tags 0FD6・0FD9を原文確認。 | 非常に豊富なH、c₁(K_M)=κc₁(H)、d≥n+2、κ+d>0、同じHのSNC成分に限定。共通解析・相対Morse–Smale・frontier構成の全再検証ではない。整数Hodge比較と任意SNCへの拡張は含めない。 |
| Bの証明案内 | `lg_proof_guide.tex` と参照される指定入力を執筆担当・主担当が読解。actual射影の合成、局所射影、選択順序、全域移送と局所円平均の依存の違い、各結論の証明場所を整理。 | 本体の既存の指定範囲での内部点検を見通しよくする編集。全外部入力を再検証したことではない。 |
| Bの同じ射影へのHodge適用 | 別担当と主担当が `lg:direct-coordinates`・`lg:fixed-suffices`・`lg:system`・`lg:direct` の固定標識と近接の移行を追跡。`lg:hodge-same-projection` にAのホモトピー系を適用。 | 連続なactual射影の構成はBの主証明を入力とし、その検証状態を引き継ぐ。任意のBorel GH近似には適用しない。 |
| Aの定性GH経路 | 主担当が定性経路の `hd_volume_heat.tex`・`hd_pure_limit.tex`・`hd_mixed.tex`・`hd_distances.tex` を通読。全軸体積、熱平均とactual球、粗比較、pure極限、mixed、固定窓接続、有限cubical経路、全点対への移行を追った。 | 全文の形式証明・外部確認ではない。測度・定量版とその外部依存の確認は別。 |
| Aのpureと二段階比較 | `hd:two-stage-comparison`・`hd:pure-sharp` を執筆担当と主担当が読解。全域volume ratio、残余compact K_εを先に固定するδ→0→ε→0、凹な実作用素への正則性適用、co-Gramのoperator normを確認。 | balanced領域や定量誤差へ自動的に延ばさない。 |
| Aのmixed障壁と退出 | `hd:window-barrier`・`hd:gram`・`hd:exit` 全文を執筆担当・独立担当・主担当が読解。小行列式二場合、δ独立定数、ΔU=2|∇ξ|²−U、cut locusでの支持方向を照合。退出と固定窓接続はvolume/coarseから閉じ、pure-sharpはco-Gramの固定source境界だけに使う。 | 定量版のδ・深度に関する有効率の点検は別。 |
| Bの正確な鉛筆座標 | `lg:coordinate-exactness` の二係数の共通単元、分母を払ったsource上の恒等式、三段の射影・単元の合成、法線引数だけを切る相対補間を、執筆担当・独立担当・主担当が読解。 | この局所補題だけでは全管系の帰納・共通形式定理全体を証明しない。 |
| Bの共通形式と有限帰納 | `lg_system.tex` 全文を主担当と別担当が読解。正確な鉛筆座標に加え、未被覆K_Jのcompactness、比較不能管の分離、保護した積領域上のradial primitive、全微分ブロック、各変更の明示primitiveと角ノルム・零軸の滑らかさを確認。有限和からtame移送へ接続した。 | 元の複素構造へのtamenessを証明する入力・定数を明記した内部点検。形式証明・外部の独立検証ではない。 |
| Bの固定残余商 | `lg:faces-model` の追加証明を執筆担当と主担当が読解。閉被覆、閾値帯から全不等式の保存、非Kähler接続での核流、停止時刻の一意性、最小値壁を含む順逆連続性、J⊂Iでの核流・停止方程式・全軌道の一致を確認。 | `lg:system` の全結論を入力とした指定定理の確認であり、相対Moser・Liouville充填の確認ではない。 |
| Aの測度 | `hd_measure.tex` 全文を執筆担当と主担当が読解。全軸体積からの第二深度の尾・source質量上界、滑らかなX_t上のStokesとO(R/L)の成分重み、fixed a,δ→小さいtのexhaustion、Θ_tのW_p上下界を確認。 | `hd:volume`を入力とする。source質量上界を成分上のKE密度の全局所収束と同一視しない。 |
| Aの定量距離と最適率 | `hd_quantitative.tex`・`hd_additive.tex` 全文を主担当と別担当が読解。finite-gapの物理深度、Calabiのλ・Λ・r_0損失、平均からの逆行列評価、mixedのδ・κ・σ、勾配補正と対数迂回の可積分誤差、packing下界・二帯の輸送下界を確認。 | 文献のCalabi/Schauder理論全体の再証明・形式検証ではない。局所場・球体積とBへの適用は下の項目で別に点検。 |
| Bの規格化 | `lg_normalize.tex` 全文を主担当と別担当が読解。円板面積と子午線周期、∂_s(σ/D_s)、source法線の上位への同型、角での積によるfirst jet延長、全ての面を保つMoser方程式を確認。 | `lg:system`・`lg:faces-model`の全結論は入力。これら全域構成を同時に証明した意味ではない。 |
| Bの相対Liouville | `lg_weinstein.tex` 全文を主担当が読解。端の定数とM・εの順序、局所critical split、法線+1/2 Id、接性補正での凸結合の正性、切断誤差と相対Moserを確認。 | 相対Liouville節の全読解は主担当によるもの。共通管系は別項目で確認し、全外部入力の独立監査と区別する。 |
| Bの骨格と充填 | `lg_filling.tex` 全文を主担当と別担当が読解。接触流れ箱の全方向変分、source内からambientへの横断性、安定多様体の等方性、有限折れ軌道と逆流写像度のfrontier、飽和した面の閉商、退出時刻と錐、零測度例外集合を確認。 | `lg:relative-liouville`と共通管系の結論を入力とした点検。最終射影・全円板積分は下の項目で別に点検。 |
| Aの局所場・固定球体積 | `hd_ball.tex`・`hd_tangent.tex` のうちball・cell-mass・primal-coarse・field-energyを主担当と別担当が追った。a=Σc_jの発散、複素係数の平方完成、滑らかなcutoff、全位相の箱、Bishop–Gromov比、崩壊体積の相殺を確認。 | BDS4.1のλ>0に合わせλ=1を使用。sharp primal以降の全強化を今回の読解で新たに検証した意味ではない。 |
| Bの局所・全域移送 | `lg_energy.tex`・`lg_tubes.tex`・`lg_transport.tex` を主担当と別担当が読解。前後半の計量、任意区間と逆流、初期時間のB独立性、終端ごとの固定回転、全位相と有限深度帯による退出排除を確認。 | global-energyはconnector・heat・widthを使用。primal-coarse・ballを使う局所円平均との入力の違いを明記。 |
| Bのtame移送 | `lg_simultaneous.tex` を主担当と別担当が読解。零切断の指定、capの下界、J不変な二次形式、可積分な速度、固定tでの全時間存在、P_t=F_t∘H_1^{-1}の向きを確認。 | 共通系による有界primitiveを別に確認。微分dH_1^{-1}の一様上界は仮定しない。 |
| Bの直接射影・体積 | `lg_direct.tex` 全文を主担当と別担当が読解。閾値上の全表示とKの同定、位相トーラスへの次数と全葉のn次元層、全交叉の法線円板束、曲率込みの体積差分・包除、配置の対称性を使わない1/dとW_p上下界を確認。 | 共通管系・固定残余・規格化・充填の指定結論を入力とする。全上流を一度に形式検証した証明書ではない。 |


上の実読範囲で新たな結論撤回の要因は見いだしていない。中心経路の局所場、全域移送、共通管系、最終積分について入力と量化を明示した。各主要ブロックを指定入力の下で内部読解した状態であり、外部依存まで含む独立した正しさの証明書ではない。形式証明器・外部査読は未実施。

Hodge比較では、Arapura–Bakhtary–Włodarczyk, [arXiv:1102.4370v4](https://arxiv.org/abs/1102.4370v4), Examples 2.1–2.2・Theorem 2.8・Lemma 2.11・Corollary 2.13・Remark 2.14の標準射影と重み濾過を確認した。Morrison, *The Clemens–Schmid exact sequence and applications*, Ann. Math. Studies 106 (1984), 101–119, [著者PDF](https://web.math.ucsb.edu/~drm/papers/clemens-schmid.pdf)のp.102（retraction）、pp.108–109（特殊化・重み零）、pp.115–116（MHSの完全系列）を画像を含め確認した。Kollár–Laza–Saccà–Voisin, *Remarks on degenerations of hyper-Kähler manifolds*, AIF 68 (2018), 2837–2882, [著者PDF](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/AIF_2018__68_7_2837_0.pdf) §7.1 (7.1)は一般の半安定退化に関する重み零の特殊化同型として使用し、hyper-Kählerに固有の結論を曲面へ流用していない。これらの原典の全証明を再証明したという意味ではない。

一般SNC主結果の入力照合では、Ruan I [math/0303112v2](https://arxiv.org/pdf/math/0303112v2) のTheorem 1.1（p.3）・§2（p.4）・Theorem 4.2（p.9）、Zhang [1505.04728v2](https://arxiv.org/pdf/1505.04728v2) の§2.2（p.7）・Theorem 2.4（p.8）・直後のremark（p.9）を再読した。Ruanの大域quasi-isometryは滑らかな全空間と中心双対化層の豊富性を伴う構成に基づき、Zhangはsimple toroidal・全空間Q-factorial・相対canonical ampleを仮定する。Aの横断的鉛筆の仮定だけでは両者を適用できない。`hd:source-input-obstruction` に、xy=tzの非Q-factorial性と小解消後の標準束の次数による障害を直接証明した。既知定理の適用範囲の確認であり、その標準的局所計算自体の新規性は主張しない。

保持する一次資料の確認には、Song–Sturm–Wang 2003.04709v1 Theorem 6.1（無拡大多基点）、Pille-Schneider 1911.03357v3 Theorem A（半安定還元のhybrid測度）、BのMikhalkin math/0205011v3 Theorem 1（各最大cellの選ばれたLagrangian fiber）、Evans–Mauri 1905.09229v3 Definition 2.5・Lemmas 2.16,2.22（Liouville充填・曲率条件）、Fernández de Bobadilla–Pełka 2312.13248v4 Example 5.1・Theorem 6.14（部分射影とproperな全fiberのGH）がある。このRuan I/Zhang/TWWY照合でこれらを再読したものではない。Ruan IIも今回は再取得できず、下表の既存確認を保持する。原典URLと書誌は各論文の文献表に置く。Odaka・Sunの指定定理、RuanのH-minimal論文・AAKの全原文の再点検、新規性の網羅的確認は未了。

整数特殊化にはBerkovich, *A non-Archimedean interpretation of the weight zero subspaces of limit mixed Hodge structures*, Progress in Mathematics 269 (2009), 49–67, [著者最終稿](https://math.nyu.edu/~tschinke/.manin/final/berkovich/berkovich.pdf), Theorem 4.1の証明Step 3（印刷62頁）の強変形retractを使う。Morrisonの有理同型から整数同型を推論していない。Stewart–Vologodsky, *Motivic integral of K3 surfaces over a non-archimedean field*, Adv. Math. 228 (2011), 2688–2730, [arXiv:1101.0874v4](https://arxiv.org/abs/1101.0874v4), §2.2 (2.13)の一般PL対合、Remark 4.3の整数比較が一般には全単射でないという注意を原典で照合した。原始性は本稿で別に証明する。(2.11)の印刷添字を転記せず、曲面の上端E₂^{−2,4}を用いた。Saitoの[2003-06-09著者版](https://www.ms.u-tokyo.ac.jp/~t-saito/pp/wmr2r.pdf) Corollary 2.2.4(2)・Proposition 2.3.5のモノドロミーとtrace双対性も指定範囲で照合した。SV v4の訂正に関わるK3固有のKulikov模型の結論は使わない。

単体の格子計算は Duval–Klivans–Martin, [Critical groups of simplicial complexes](https://jeremymartinmath.github.io/papers/critical.pdf), Remark 4.7、および [Cuts and flows of cell complexes](https://www.dam.brown.edu/people/cklivans/cutflow.pdf), 2012-06-26著者版Theorems 7.6–7.7と比較した。完全単体骨格の群構造やcycle格子の判別群自体を新規性とせず、指定退化の実際の整数射影とモノドロミーへの適用として扱う。この適用の網羅的な先行性確認は未了である。

Farajzadeh Tehrani–McLean–Zinger, *Normal crossings singularities for symplectic topology*, Adv. Math. 339 (2018), 672–748, DOI: [10.1016/j.aim.2018.09.035](https://doi.org/10.1016/j.aim.2018.09.035), [arXiv:1410.0609v3](https://arxiv.org/abs/1410.0609v3)を追加確認した。[著者PDF](https://www.math.stonybrook.edu/~azinger/research/SympDivConf.pdf)のDefinition 2.12・Theorem 2.13（pp.16–17）を読解し、SC-compatible形式を変形する相対regularizationと、指定鉛筆・元の複素構造への一様tameness・KE距離変位を保持する本稿の条件をBの序論で区別した。これを本稿の全共通形式定理の直接の引用証明とはしない。

Tosatti–Wang–Weinkove–Yang, *C²α estimates for nonlinear elliptic equations in complex and almost complex geometry*, [arXiv:1402.0554v2](https://arxiv.org/pdf/1402.0554v2), Definition 3.2・Theorem 3.4（pp.15–16）を再読し、`hd_pure_limit.tex` の接平面包絡作用素に照合した。全実対称行列上の凹性、半正定値増分に対する一様楕円性、位置非依存性、適用前に得る右辺u=log det GのHölder評価が原典の条件を満たす。実Hessian全体の事前上界や極限計量の完備性は入力でない。原典全証明の再検証ではない。

Yau, *A General Schwarz Lemma for Kähler Manifolds*, Amer. J. Math. 100 (1978), 197–203, [著者公開PDF](https://archive.ymsc.tsinghua.edu.cn/pacm_download/59/11034-Shing-Tung_Yau_30.pdf), §1, (16)（p.199）の既存の確認記録は保持するが、今回のPDF再取得は失敗し、原典再読済みとはしない。Aで用いるのは局所Bochner計算であり、固定背景の正則双断面曲率の上界を使う。負曲率標的への距離減少定理を適用するものではない。本稿のΔと実計量の規約で係数を直接計算し、原典の異なる規約の数値を移していない。

`hd:analytic-inputs` は、volumeの小行列式・最大値原理、heat/coarse、上記の局所内点評価、本文の二段階比較、mixed障壁、成分を記録する接続の依存を区別する。`hd:exit` はvolume/coarseから閉じ、pure-sharpとco-Gramに依存しない。Ruanの大域quasi-isometryとCheng–Yauの完備単体模型の存在は、Aの定性的SNC距離証明の外部入力ではない。この照合を共通解析基盤全体の独立検証と同一視しない。

Abbondandolo–Majer [arXiv:2003.07134](https://arxiv.org/pdf/2003.07134) §2 Proposition 2.1(ii)–(iv)（印刷頁13–14）と§3 (MS-1)（閉多様体）、Weber [公開刊行版](https://arxiv.org/pdf/math/0411465) §3.3 Theorem 3.9の証明Step 2（pp.141–142）、Evans–Mauri [刊行版](https://ahl.centre-mersenne.org/item/10.5802/ahl.80.pdf) Lemma 2.16（pp.543–544）を再照合した。Abbondandolo–Majerの局所graph transformとWeberの正逆の傾斜補題は背景であり、閉多様体の全結論を角付き領域へ直接適用しない。Evans–MauriのLiouville錐充填を先行構成として明示し、本稿はsource・全交叉面との相対整合とactual距離を個別に扱う。原典全証明の独立監査やPalis–de Melo書籍原典の照合はしていない。Weberの刊行書誌を文献表に補った。

次は中心証明を主線とする本文配置、読者用の依存表、先行研究との最終比較を進める。具体的な外部入力・未確認の引用・反例の可能性を対象にし、既読の中心ブロック全体を再び未確認とは記さない。組版、参照検査、表示、有限計算の実行範囲は `validation.json` に記す。

## 同時実現稿B：保持する限定点検

[証明案](../papers/ke-lagrangian-realization.tex) の局所 Thom 類と留数、正則値の選択、重み付き移送、pure の周期と原始形式、mixed の軸・moment・局所還元を内部点検。全域同時実現の証明案は内部検証中。曲面稿 df3fcaa の `ke:circle-exact-transport`、`ke:relative-fiber-preserving` と比較。Ruan math/0309177v2 §3・定理4.2、Fernández de Bobadilla–Pełka 2312.13248v4 例5.1・定理6.14、Abouzaid–Auroux–Katzarkov 1205.0053v4 §4、Evans–Mauri 1905.09229v3 定義2.5・補題2.16, 2.22 で適用領域と形式を確認。新規性の網羅調査・外部査読は未了。

第8節では端の単元の巻き数、深度比と被覆微分、座標と平均順序の切断補正、移動中の moment、全葉切断、固定近傍の逆被覆を内部点検。第9節の零軸での割算と第10節の Mayer–Vietoris による階数条件は証明案。包含グラフ28例は有限検算。第5節の接続補題だけで合併径 O(1) に届くこと、混合点の生成場上界に必要な熱平均と固定半径球の依存関係を照合した。

第11–13節で距離稿の一般発散を含む場の評価、発散1の特殊化、無限遠の枠変換、軸での水平形式、moment を固定した共形性、境界の横断を点検。模型の一変数係数は対数変数での二分法と差分120例で照合した。有限検算に用いる q は係数式を試す数値であり、実際の共通領域の定数を決定するものではない。これらの局所評価だけでは内部と境界の束の存在は従わない。

第14–15節で半径方向の面積座標と同点での延長、Hamilton 変形のジェット条件、非自由軌道と端の周期を点検。半径微分80例を検算。曲面稿 df3fcaa の relative_compactification.tex の snc:main、comp:finite、snc:time と ke_component_core_geometry.tex の ke:compact-relative-morse-smale で適用条件と端の扱いを照合。引用先全証明の独立監査は未了。AAK 1205.0053v4 の補題4.1と台の外の比較を扱う命題4.5を区別した。距離稿 hd:primal-coarse で発散項の符号、切断、BDS 定理4.1の球体積因子を点検し、lg:log-gradient と lg:residues の段階選択に照合した。

第16節の球充填では各段の残余体積、既存の全葉の保護、連結成分商の次元、球面上の障害を点検した。Bolsinov–Jovanović math-ph/0109031v2 pp.5–6 の Brailov への帰属と定理1.2の可換関数の貼合せを確認。帰属元の1995年の書籍本文は未確認。hypersurface-torus-fibrations 7120b6f の第6–7節、境界縮約と閉単体の違いを照合。第17節のエネルギーの符号・係数、固定時刻区間の回転の選び方とパラメータの順序を点検。距離稿 hd:connector の退出後の深度、固定経路の座標変換、全点対への拡張と第8・15節の制限 ambient 径への適用も再確認した。新しい証明案の外部査読は未了。

第17節の初期エネルギー上界を A₁+1+C に訂正。A₁ を先に固定するので順逆移送の結論は保たれる。第18節の零切断の選択順、法線二階誤差と cap の係数、全体積の規格化と対角選択を点検した。第19節で位相の係数、軸での Moser 方程式、半径移送の合成を検討。f(y)=y と平坦な残余の模型で負の巻き数・最小値の同点を含む135例を検算し、両端の全 moment の差は最大 3.1×10⁻¹² 未満。固定環帯の一般の正則単元の主張はこの数値検算に含めない。この有限検算だけで全端への延長が証明されたとは扱わない。

第18–19節の法線誤差の吸収、射影自己同型による体積、還元場の符号と角速度、零軸、合成則が使える共通座標の範囲を再点検。第20節は閉球を潰した商の対のコホモロジー、球面の分離、一般位置近似と極限での次元、格子による弧の排除を内部点検した。全葉での Hausdorff 次元上界は単体の任意の貼合せでは成立せず、確率単体の全 n 骨格を使う。第20節の切断写像とアフィン階数を有理数で88例照合。Vietoris–Begle、被覆次元と Hausdorff 測度の関係、Hurewicz の次元不等式は標準定理として使用し、各初出資料の監査はしていない。構成した葉の障害と主予想への反例を区別する。

第21節で曲率を含む時間付き二形式の核、軸での連続性、法線因子を保つ座標変更、tame の下界と原始形式の小ささ、無限遠での子午線周期を内部点検。三段の包含で d=5,6,7 の角と moment の周期を延べ34,680本の生成元で有理数計算。上位 f=1、下位 f=1/u₃ で ψ₁,ψ₂ を c,−c だけ変えると ρ と曲率は同じでも等 moment の半径比が変わるため、全軌道の主張には個々の V_j と作用の一致を明示した。有限計算は枠の巻き数の照合であり、重なる全遷移域での同定の存在はこの有限計算では検証できない。距離稿の熱平均、mixed 障壁の δ^(−2/n) の利得、cut locus での接触、退出後の pure 残余経路、同時実現稿の `lg:global-energy` との接続を再点検した。

第22–23節の帰納の点検では、比較不能な管の分離、三段の零切断、接続を Chern 接続から分離した後の tame 下界・原始形式、source 近傍の符号と外部でのグラフ横断性、固定閾値での停止条件を確認した。切断した moment 関数の対数半径微分を260例で中心差分と比較し最大相対差は 3.2×10⁻¹⁰ 未満。固定残余領域上の仮定23.2を残余次元二以上で検証したものではない。距離稿の第二深度の尾、最大成分の重みと射影グラフ、同時実現稿の最大立方体での全射性を再点検。等長写像の分類は局所ホモロジーと零座標面への距離を使い、近似の定量的剛性は用いていない。

第22節の遷移帯で T≤exp(−5M) を指定し m_T=m₀ を確保した。第24–26節では規格化した形式の微分、円の周期、法線の局所変更の次数、外向き性、流れ箱の一次変分を導出した。曲面稿 df3fcaa の `ke:compact-relative-morse-smale` は実四次元の入力であり、全次元と source を保つ摂動は同時実現稿に直接の議論を記した。残余で予測される体積 D_J(q)^a/a! を各最小値の領域で積分して総和が全体積になる恒等式を72例で有理数検算。これで葉や層状化を検証したことにはならない。

第22–26節について座標の包含関係、円板上の周期、角での余等方性と source 法線、端での比較定数を選ぶ順序、局所ポテンシャルの O(b^(1/4)) の誤差、相対摂動の横断性、閉包条件を内部点検した。Abbondandolo–Majer 2003.07134v2 §2 命題2.1(ii)–(iv)（局所流）、§3 (MS-1)（閉多様体）、Weber math/0411465v2 §3.3 定理3.9の証明 Step 2（正逆の傾斜補題）を照合。角付き領域には逆流と写像度による局所証明を記し、閉多様体の結果を直接適用していない。Palis–de Melo の書籍原典は未照合。

第27節の面の同一視、骨格上の次数、残余体積の差分、唯一の最大座標での分解と輸送費上下界を点検。二次元・三次元の有理数格子で閾値上の全ての添字選択を含む7,601通りを検算。距離稿 3cad420 の固定切断、全点対の接続、体積の規格化と照合した。全証明の形式検証・外部査読・新規性の網羅確認は未了。

距離稿 v0.5 第2–5節では混合小行列式、熱平均、拡大被覆と正則性、密度の二段極限、余接の任意線形結合、退出・接続の量化を再点検。cap の切替域では補助形式の係数が L の逆数の次数となり得るため、actual の逆二乗評価への直接の微分転用を避ける。balanced 深度に `hd:pure-top` の o(L) 仮定を適用せず、同時実現稿では粗い比較から始める。

## 距離稿A：保持する限定点検

[独立稿](../papers/kaehler-einstein-degeneration.tex) の全域距離・確率体積・直径は原稿内の無条件証明案。混合点の小行列式、熱平均、純交叉の拡大と二段階最大値原理、混合管の境界と障壁、線分の接続、第二深度の尾と成分重み、直径の偶奇と等号点対を内部点検した。純交叉行列式の係数、座標枠の誤差、実 Hessian の楕円定数の記述を補った。形式証明・外部査読は未了。

追加の強化は、可変切断からの任意の発散距離での比較と全ての中間尺度、有限領域での冪評価からの一様加法誤差、規格化 GH 距離の最適な次数である。曲面の `ke:intermediate-moving-classification` の尺度条件と照合した。独立稿の第5節までで定性的収束を証明し、第8節は第9–10節の定量版を用いない。冪評価では境界ごとの物理深度、半径と楕円性の損失、Calabi の接続差と平均による微分評価、混合管での損失、方向別積分と曲げた線分の費用を内部点検した。充填による下界と二帯による輸送下界は本文に直接収録した。GH 距離や輸送の漸近先頭定数は求めていない。

第11–12節では、深度ごとの箱の積分、最大成分を先に和する指数尾、二球間の内在距離、混合軸での正則場の発散と部分積分、従属添字と座標単元の微分を点検した。最大個数の深度を固定した密度は位相積分と変数変換で導き、1方向の因子 4π exp(−u) と六次三様体の係数 24 を SymPy でも照合した。

第13–14節は主定理から独立に仮定を広げた証明案。交叉成分の制限と退出時の保存、正規化した対数座標の重なり、残余のある立方体の持上げ、管状射影による重み、補助座標の逆枝と共通周期、物理深度による障壁を内部点検した。横断的な鉛筆に限定する。Fermat 型の例では交叉成分を忘れた空間が異なることを Hausdorff 測度で検出する。この一般性での既存結果との網羅的比較は未了。

- [Berger–Dall’Ara–Son](https://arxiv.org/pdf/1804.07540v2#page=13) PDF p.13、Theorem 4.1、(4.1)–(4.2) と符号規約を確認。半径 2ρ の球上で K=−1, q=1, λ=1, δ=1/4 として、半径 ρ の球の体積で正規化した平均を使う。原典はλ>0を仮定し、Δ_gU≥0≥−Uから適用できる。Proposition 4.2のKähler時のΔ_g=2Δ_ωも照合。Li–Schoen 1984 原著の本文は未確認。
- [Tosatti–Wang–Weinkove–Yang](https://arxiv.org/pdf/1402.0554v2) PDF pp.15–18、Definition 3.2 と Theorem 3.4。全実対称行列への凹拡張で半正定値増分を作用素ノルムの 1/(4Λ) 倍と n/(2λ) 倍で挟み、右辺 u の Hölder 評価を Poisson 評価から先に得る。
- [Zhang](https://arxiv.org/pdf/1505.04728v2) Theorem 2.4, pp.7–9 の基点・単体内部・全空間の仮定と、[Song–Sturm–Wang](https://arxiv.org/pdf/2003.04709v1) Theorem 6.1, pp.23–24 の尺度を確認。[Sun](https://arxiv.org/pdf/2609.03845v1) Theorems 1.1–1.2 は Bergman 像を扱う。
- [Odaka](https://arxiv.org/pdf/1705.05545v1) pp.30–31、Proposition 3.10, Lemma 3.12, Corollary 3.13 は直径1の曲線。[Pille-Schneider](https://arxiv.org/pdf/1911.03357v3) Theorem A は hybrid 空間上の体積の極限。二重対数深度での質量評価は別に示した。
- 2025年以降の関連 arXiv 表題・選択した抄録と定理も調べた。調査範囲で同じ高次元全域結論を与える先行定理は見つけていない。優先権の確定や網羅調査ではない。

## 実方向におけるSavinの一様楕円性

**Savin H2の係数点検。** Part IV `coarse:lem:small-volume-tensor` で、実HessianからHermitian Hessianへの写像 ℋ は半正定値を保ち、複素次元2では tr_C ℋ(P)=tr_R P/4 を満たす。背景Hの一様正値近傍ではdetの実PSD方向の増分がc||P||とC||P||の間にあり、Savin Theorem 1.3のH2を実対称4×4行列のoperator normについて直接確認できる。H1はglobal degenerate ellipticity、H4は零解近傍のC²構造。Volume ratioのC⁰小ささからSavin→一様楕円性→線形Schauderへ進む順序は循環しない。原著定理と本稿の該当証明を照合したが、全稿の独立完全監査ではない。

一次資料: O. Savin, *Small Perturbation Solutions for Elliptic Equations*, Commun. PDE **32** (2007), 557–578, [author PDF](https://www.math.columbia.edu/~savin/Small_pert.pdf), pp.558–560（H1/H2/H4とTheorem 1.3、実PDF画像の確認）。同定理のc₁はoperatorと係数の一様な局所boundsに依存するため、全深度比で一様に用いる際には本稿のnormalized covering charts上のHの全固定階boundsを先に使う。Volume squeezeとSavinの仮定を分離し、actual tensor比較をSavin適用より前に仮定しない。

## Capped lower の監査と Savin 一次資料

**Capped barrier の前因子は鋭い。** Part IV `coarse:prop:capped-prefactor-sharp` で、同じ α_i と canonical density に対する Ω^(β)=L_t^β∏α_i^(−2)Ω_0 を考えると、h^(β)=dd^c log Ω^(β)=h^low はβに依らず、β≤2では全域 determinant lower が成り立つが、β>2では source中央点で (h^low)^2/Ω^(β)≈L_t^(2−β)→0 のため失敗することを直接証明した。中央rescalingでactive二方向はL_t^(−1)、背景・inactiveはO(|t|)であり、canonical residueは非零である。これはこのcap ansatzの最適性であり、一般の別障壁やactual KE metricそのものに対する最適性を主張しない。Part IVのglobal capped lowerを変更せず、これを利用する曲面稿の仮定も変えない。

命題の代数部分は `research/check_capped_prefactor.py` をSymPyで実行してPASS。ここで実行したのはcap係数・source rescaling・二次minorの恒等式のみであり、各局所型の幾何学的被覆や全曲面のKE方程式を計算で検証したのではない。Six-type determinantの利用は `coarse:lem:weighted-cap-lower` → `coarse:lem:capped-pair` / `coarse:lem:capped-triple` → `coarse:thm:global-determinant` → `coarse:lem:one-sided-volume` → `coarse:cor:degree-d-volume-lower`。対象を限定してこれらの公式と論理順序を確認し、今回の読解範囲内に結論阻害gapは認めなかった。全局所座標の幾何学的被覆と全原稿の形式証明は未実施。

O. Savin, [*Small Perturbation Solutions for Elliptic Equations*](https://www.math.columbia.edu/~savin/Small_pert.pdf), Commun. PDE 32 (2007), 557–578, Theorem 1.3 pp.559–560をPDF画像を含め実読し、必要条件がH1,H2,H4（H3は不要）であることを確認した。現在の `coarse:lem:small-volume-tensor` のoperator `det_+(H+\mathcal H(N))/detH-e^z` はPSD順序でglobal degenerate elliptic、基準行列の近傍でstrictly elliptic、零解の周囲でsmoothという構造を用いる。Savin全原著証明・該当局所入力の全適用鎖を再証明したわけではない。

曲面側では、このbarrierの証明と独立な中央sourceのactual体積二側比較 `ke:source-central-density` をさらに用い、同じ固定cap密度について actual `ω_t²≥cΩ_t,d^(β)` が全曲面でt一様に成立する必要十分条件もβ≤2と証明した（`ke:source-capped-actual-prefactor-sharp`、[曲面研究commit 66b2a4e](https://github.com/uedakazushi/surface-lagrangian-torus-fibration/commit/66b2a4e28dd67c30d96f57360a14ad55e87b1e83)）。Part IVの命題単独からactual上界を導いたとはしない。

## 証明の正本と条件

| 正本 | 無条件の中心結果・証明の所在 | 追加条件又は未解決の部分 |
| --- | --- | --- |
| Part IV・本repo | `coarse:cor:degree-d-volume-lower`、`coarse:thm:boundary-to-triple`、`coarse:thm:full-triple-tensor`、閉cornerの内在・protected距離、source-free固定baseの正則normal作用・canonical moment・固定end。局所模型、source packing、固定次数の代数・residue計算も保持。 | Sourceを含むquintic exteriorの一様coarse tensor比較は **(TC)_5付き**。任意のmoving領域のproduct exhaustion・全域sharp co-Gramには(PBE)_d等を要する。Bounded densityだけからtensor比較を推論しない。 |
| Part V・本repo | Abstract pruning–transport、有限cubical target、diam(C_5)=√13。 | 本稿のactual degree-d GHへの適用経路は(CP)_d+(PBE)_d付き。 |
| 曲面repo | 固定d≥5のactual負KE–Lagrangian fibrationと同じ合成写像の全域ambient GH実現、確率体積の等重み原子極限。五次と六次標準等重みPetersenでは同じ射影の作用atlasも実現。 | 任意に先指定した大きいsource近傍、任意weights、t方向の滑らかな射影族、atlasの極限又はHessian性は結論しない。直接scalar/portal証明はCP/PBE/TC自体の検証ではない。 |
| 固定補空間repo・Part I–III | 固定SNCの距離錐と体積漸近、標識付きsecondary periods等。正確な仮定・証明・新規性比較は同repoの現行原稿を参照。 | Part IIの一般secondary WP completionはcontrolled parallel push-off付き、Part IIIのactual localization/global pGHはH_locとH_anc付き。固定空間の結果を退化族へ一様に移さない。 |

曲面の確認保存版は `46e128e47bd536e577afad24641d6461fe6169e8`（改訂46）、固定側は `2926300c2425c7e68550ac08ee81a2afa639a0c6`（Part I v1.10・総説v1.14）である。IV/V本文が既存入力に使う曲面改訂37の科学引用pinは維持する。後続の結果の証明を本repoへ複製しない。

## Complete simplexの現在の確認範囲

**Complete simplex模型の最小入力。** Part IV `coarse:lem:simplex-model` は、Zhang Theorem 2.1に明記されたCheng–Yauの標準実単体上の凸解存在・境界発散・実Hessian完備性を入力とする。一意性は内側homothety比較、tube完備性は有限長曲線の実射影、格子商の完備性は等長作用から直接証明する。w/Lはuniversal cover上の等長写像だが、4πの角度格子を4π/Lへ変える。固定周期商のinjectivity radius下界は結論しない。全深度比の正規化窓でpotentialとtensorの規格化を明示した。Zhang Theorem 2.1（p.5）は今回も再読したが、CY1982 Theorem 4.4の原文・証明は未取得であり、原典確認済みとはしない。模型存在のTheorem 2.1と退化族のTheorem 2.4を区別し、Aの `hd:pure-sharp` はこの完備模型の存在を入力にしない。以下はPart IVに対する確認範囲であり、直接証明は現行本文が正本である。

- Zhang, arXiv:1505.04728v2, p.4のB_σの定義、p.5 Theorem 2.1と(2.1)、p.6 (2.2)・Proposition 2.2を実読した。σ=R_{≥0}³、u_σ=(1,1,1)でΔ_1そのものであり、多面体境界による適用条件の欠落は認めない。Lの有理性は不要。
- 1982年の原著は著者公式書誌でpp.339–370、公式再録目次で *Selected Works of Shing-Tung Yau*, Part I, Vol.4, Kähler Geometry I (2019), pp.301–332と確認した。Theorem 4.4の原典頁・本文・証明は未確認。この文献確認の状態を、Zhangの明示定理に追加の数学的仮定が必要であることと混同しない。
- 原稿の内側homothetyによる一意性、有限長曲線によるtube完備性、free proper等長格子作用、w/Lと角度period、Ricciとvolumeの係数、normalized potential Φ=φ+log(ab)と固定stripでの正則性の鎖を作成担当と別担当が点検した。実際の模型の高階評価はangular cover上のものである。
- Zhang p.6の4^nという印刷はPDF画像で確認し、w=x+iyから正しい係数4^{−n}を独立に計算した。Ricciには定数なので影響せず、本稿のk²=8e^{2φ}dV_logは正しい。係数を引用から転記せず直接確認する。

原著書誌: https://daweb.qzc.tsinghua.edu.cn/ShingTungYau/en/zdylm/5542/list/index.htm （項目172）。再録目次: https://www.tup.tsinghua.edu.cn/booksCenter/bookcatalog?id=10473901 。実読した定理文: https://arxiv.org/pdf/1505.04728v2 。本文証明と数学的計算の確認を、組版・表示・形式証明・包括的新規性確認と分ける。

## 局所安定性の先行結果との比較

比較対象は、指定したcomplete simplex KE模型への相対小誤差、正規化領域、誤差の率、入力仮定の四点とする。以下の原著の指定定理・対応する証明箇所を実読した。全原著の包括的な証明監査又は本結果の優先権調査を完了した意味ではない。

| 一次資料・確認箇所 | 確認した内容 | 本稿の局所定理との関係 |
| --- | --- | --- |
| Zhang, *Collapsing of negative Kähler–Einstein metrics*, [arXiv:1505.04728v2](https://arxiv.org/pdf/1505.04728v2), Theorem 2.4(ii), p.8; (3.7)–(3.9), Lemma 3.2, p.13; Lemma 3.3, Proposition 3.4, pp.16–17; Lemma 3.5, pp.18–19 | Simple toroidal・Q-factorial全空間・相対canonical ampleの下で、最深stratumのcanonical semi-flat模型へのC∞loc収束。証明の領域はx_i=ell_i/Lの固定K⊂⊂B_Iで、最深stratumの一意性で部分列を除く。 | 指定模型への比較誤差の有効率はこの証明鎖では与えない。固定Kはmin ell_i≥δ_K Lを要求し、min ell_i→∞かつmin ell_i/L→0の点列を含まない。 |
| Ruan I, *Degeneration of Kähler–Einstein manifolds I: the normal crossing case*, [arXiv:math/0303112v2](https://arxiv.org/pdf/math/0303112v2), Theorem 1.1, p.3; §2, p.4; Theorems 4.1–4.2, pp.8–9 | 滑らかな全空間・正規交叉中心ファイバー・中心双対化層の豊富性を伴う構成で、固定exhaustion compactのC^k収束と全域のC₁g_app,t≤g_KE,t≤C₂g_app,t。 | Moving点・深度比・全phaseを除外していない。比較相手は構成したapproximate metricであり、比較定数が1へ近づく率ではない。sourceを許すAの一般仮定だけでは適用できない。 |
| Ruan II, *Degeneration of Kähler–Einstein manifolds II: the toroidal case*, [arXiv:math/0303113v4](https://arxiv.org/pdf/math/0303113), Theorems 5.1–5.2, p.15 | Toroidal canonical degenerationで同種の収束と全域の一様quasi-isometry。 | Ruanの結果全体を固定normalized compact上の定性的収束だけと記述しない。 |
| Ruan, *H-minimal Lagrangian fibrations in Kähler manifolds and minimal Lagrangian vanishing tori in Kähler–Einstein manifolds*, [arXiv:math/0309177v2](https://arxiv.org/pdf/math/0309177), Lemma 3.1, p.6; Proposition 3.1, Corollary 3.1, p.7; Theorem 3.1, p.9 | 一様C∞ quasi-isometryの下で、固定c<1のΔ_(cτ)上のpotentialの角度振動成分に任意多項式率。H-minimal fibrationの変形にはO(1/τ)。 | 比較相手はactual potentialのτ依存のtorus平均。定数C(N,c,I)はcに依存し、指定されたcomplete simplex解との小誤差ではない。c→1への一様性をこの定数だけから推論しない。 |
| Ruan, *Degeneration of Kähler–Einstein hypersurfaces in complex torus to generalized pair of pants decomposition*, [arXiv:math/0311098v2](https://arxiv.org/pdf/math/0311098), Theorems 6.2–6.3, pp.15–16; Lemma 8.1, pp.18–19 | 非compact hypersurfaceのcomplete KE収束と一様C∞ quasi-isometry、固定raw cutoff Δ_(τ−μ)の領域。 | Ruanの議論がmoving領域を扱わないとは述べない。本稿はcanonical simplexへの全深度比一様な消失誤差を比較する。 |

Zhangの(3.9)の角度基本領域は幅2π/|log|t||であり、固定の有界imaginary boxに入る。従って固定K上のcoverの比較はquotientの全phaseを含む。この読み取りから、全phase又は定量評価の存在そのものを本稿の新規性としない。

`coarse:thm:boundary-to-triple` の差分は、fixed-face density下界と各parameterのsmooth compact radial閉包から、既定complete simplexへの相対C^q誤差C_q/min ell_iを全深度比で得る定式化である。Actual buffer、事前のactual/background tensor比較、t一様な境界上界を別入力にしない。Moser flow又は領域外の距離比較に使うactual bufferは別の問題である。ここで挙げた既存の手法を精密化して同様の結論が得られる可能性や、未調査文献を排除したわけではない。

## 局所率の最適性の点検

`simplex:prop:boundary-floor-sharpness` の命題・証明と、pure-model `simplex:prop:dominant-product`、`coarse:thm:boundary-to-triple`、small-volume-tensorの依存を作成担当と別担当が実読した。固定m₀,bの単一KE族、共通density floor、period lattice、logarithmic frame、smooth閉包、balanced点の正確なscalingとcutoff m/2、boundary-escaping例の先頭係数−4b/−2b、点でのoperator normを確認した。Actual安定性を証明へ逆用する循環はない。研究ノートの一般L展開とLだけの率がない帰結は同じ純模型の積比較による。

最適性は固定depth coordinates・固定k_Lに対する局所仮定クラスに限る。Facet shiftを模型へ吸収した後の改善、compact射影的族の誤差下界、幾何学的に不変な最適率は主張しない。数学的手計算と指定本文の内部点検であり、形式証明・数値証明ではない。組版・表示は `validation.json` に別記する。

## 保持するSchwarz半径の点検と精密化

保持する対象は `coarse:lem:localized-chern-lu` と `neck:lem:rank-one-circle` → `neck:cor:buffer-circle` → `neck:cor:shrinking-buffer-circle` に限定した。

- 正則写像FのtargetがKählerでholomorphic sectional curvature≤−κ、sourceがRic(g)=−g、actual球の閉包が定義域にcompactに入るとき、tr_g(F*h)≤C_n κ⁻¹(1+σ⁻²)。恒等写像に限定せず、曲線への射影も含む。
- 距離cutoffの勾配はCσ⁻¹、Laplacian下界は−C(σ⁻²+σ⁻¹)。χ²uの正の最大点で評価し、u=0でlogを取らない。Cut locusは距離の上側supportと非増加cutoffで扱う。Targetの完備性、sourceのinjectivity radius下界、dFの単射性は要らない。
- 複素次元2のrank-one下界p*h_D≤Aωとvolume上界ω²≤Bh²から、mixed coefficientsを許したままnormal tensor≤AB h_Aを得る。平方根と周期1の積分から、m=min(s,M−s)に対しcircle長≤C(1+σ⁻¹)/m。
- 0<σ≤1でmσ→∞なら非正規化circle長が零へ行く。径尺度Rで割る場合はRmσ→∞で足りる。いずれも **actual buffer半径の確保は別入力**。Full tensor比較・Moser flow生存をこの系から結論しない。

作成担当と別の読み手が上記cutoff、rank-one行列式、平方根、period、量化を点検し、修正を要する問題を認めなかった。新規の形式証明・数値証明ではない。古典的Schwarz評価の定量的帰結として記載し、新しいSchwarz lemmaとしての優先権は主張しない。

一次資料としてYau, *A general Schwarz lemma for Kähler manifolds*, Amer. J. Math. 100 (1978), 197–203, §1 (10)–(16)、pp.199–201のChern–Lu公式とTheorem 2を該当する監査で実読した。[原典PDF](https://archive.ymsc.tsinghua.edu.cn/pacm_download/59/11034-Shing-Tung_Yau_30.pdf)。Roydenのholomorphic-sectional版は既存引用を維持し、今回その原典全証明を再監査したとはしない。局所cutoffによる半径依存は本文で証明する。

## 保持する解析監査と適用上の障害

次の対象限定監査は現行証明に有効である。今回のsimplex模型の確認と、これら全体の反復検証を混同しない。

- Capped positivity、零点を含むChern恒等式、weighted minor、pair/tripleと六型cover、adjunction residue、compact最小値原理、固定次数の大域volume下界。
- 固定faceの一様density下界から、translated complete simplexの上下barrier、small Ricci potential、SavinのH1/H2/H4とSchauderによるfull-triple tensor。境界上界のt一様性やactual距離bufferを追加仮定しない。
- Fixed-end transferのlog-densityの固定collar収束、Rochon–Zhangのradial remainder、period 1の係数4π、Hermitian深度差O(1)、normal frame windingと残余closed periods。
- 固定stageの後にt閾値を取る遅い対角選択。固定stageで未証明のbuffer、matching、費用の有効成長率を対角操作で補わない。

Source方程式xy=tzは非Q-factorialである。`hd:source-input-obstruction` では、(x,t)の小解消の二チャートを用い、中心成分の狭義変換が例外曲線E≅P¹と次数1で交わることから示した。さらにresidue生成元の引戻しが零も極も持たないので小解消はcrepantで、K_{Y/Δ}·E=0となる。従って小解消によって全空間を滑らかにしても、Ruan/Zhangに必要な標準束の豊富性は回復しない。これは既知定理の適用障害であり、Aの距離結論への反例ではない。証明は [hd_analytic_inputs.tex](../papers/sections/hd_analytic_inputs.tex) を正本とする。

Complete envelopeの上比較ではlog-volume ratioの上有界性を別に検証する。Fixed residual discのvolume boundだけでは指定productへの収束を導けず、fixed tame gaugeだけではgrowing chart chainsのproduct exhaustionを構成できない。詳細と反例は `research/notes.md` と現行本文に置く。

## 六次の現行到達点の同期

曲面稿の `ke:petersen-full-moment`、`ke:sextic-simultaneous-realization` の仮定・結論と接続を確認した。標準Petersen系、等重み2/5、配分(1,1,1,1;2)、初期source葉の選択の下で、全momentと両anchorの全open germsを実現する。内部source blockは幅だけでなく累積位置が条件であり、正cut margin後に中央helperをfreezeし、その後でfull annuliを固定する。同じprimitive/domainを使い、anchor葉は全moment構成後に選ぶ。曲面側の独立内部点検の記録を同期するが、本repoで全六次証明を今回再監査したとはしない。

## 規格化と固定次数の代数

`X_t={∏L_i+tF_d=0}⊂P³`、固定d≥5、Ric(ω_t)=−ω_tに対し、現行本文の規約は次である。

| 量 | 値 |
| --- | --- |
| Maximal squares | d binom(d−1,2) |
| Double-line sources | d binom(d,2) |
| Residual curve | (d−2)-punctured sphere |
| Relative section | O(d)⊗O(−(d−2))=O(2) |
| Canonical class | K_X=O(d−4) |
| K_X² | d(d−4)² |
| KE volume | 2π²d(d−4)² |
| Leading co-Gram coefficient | 1 |

定数は固定dと固定族に依存してよい。Primitive normalizationでは距離は1/√(d−4)倍、co-Gramは(d−4)Iとなる。次数に一様な評価は主張しない。

高次元degree-d hypersurface X⊂P^NではK_X=O(d−N−1)、体積は(2π)^(N−1)d(d−N−1)^(N−1)/(N−1)!。候補C_(d,N)={max w_i=1, |supp w|≤N}はsk_(N−1)Δ^(d−1)と同相である。一方N≥4ではsource locusが正次元で高階strataと交わり、Part IV/V自体では予想とした。現在の独立稿 `kaehler-einstein-degeneration.tex` は、混合領域で切断を変えた障壁を使い、直接の証明案を与える。草稿の内部点検中である。

## 未了の公表前確認

全原稿・全一次資料の包括監査、外部査読、形式証明、定量的新規性の網羅的確認は未了。現在は高次元の距離稿Aと同時実現稿Bを公表用に整える。AはBの完成を待たず独立に準備する。`hd:connector` と `lg:system` を含む大域的な接続・整合性の内部点検は上記の範囲で済んでおり、次は共通解析入力の原典との照合、読者用依存表、新規性の具体的比較を優先する。曲面Hodge比較はKE解析に独立であり、整数飽和性・モノドロミー平方の余核・log Tの最小分母2まで証明と内部点検がある。次はTの全整数共役類とLMHS拡大類・周期の追加データを特定する。局所成果と曲面の独立した公表準備は維持し、CP/PBE/TCの全検証、任意に先指定した追加保持集合、さらに一般の退化への拡張はA/Bの開始条件にしない。組版・表示・計算の実施範囲は `validation.json` を参照する。
