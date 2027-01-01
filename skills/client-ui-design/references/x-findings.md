# X調査メモ：クライアントワーク向け UIデザイナー skill の材料

- 調査日: 2026-11-01（JST）
- 方法: `x` MCP（search_posts_all / get_posts_by_ids）で日英の投稿を検索し、長文は全文を取得。リポストは除外。
- 本文中で引用したユニーク投稿: 113件（99アカウント。下の「出典一覧」を参照）。投稿ID・handle は取得データと照合済み。投稿からの引用はすべて取得した本文によるもので、要約は筆者による。
- 注意: 検索インデックスは直近（2026年8〜10月）の投稿が中心で、それより古い投稿は期間指定を付けたときだけ拾えた。宣伝目的の投稿（ツール紹介・DM誘導）は「どこがAIっぽく見えるか」の材料としてだけ使い、ツールの評価はしていない。

---

## 0. 全体を通した結論（skill の背骨にする）

1. **「AIっぽさ」は装飾ではなく、判断が抜けた結果として出る。** AIは決まっていないところを「平均」や「無難な既定値」で埋めるので、無難な選択が積み重なって見た目が均質になる。色やフォントを差し替えても（パラメータを調整しても）、それだけでは消えない。
   - [@revolvtech](https://x.com/revolvtech/status/2111623282420277383)（①平均に寄る ②決めていない部分が既定値で埋まる ③文字を「絵」として描く）
   - [@ecsite_produce](https://x.com/ecsite_produce/status/2075164820073238577)「AI臭さの正体は安全策の集合」／[続き](https://x.com/ecsite_produce/status/2075735829679661459)「人間味＝意思決定の跡が見える状態」
   - [@vikktorrrre](https://x.com/vikktorrrre/status/2092618580902728176)（プロンプトにデザイン上の強い意見がないと、ランディングページの統計的平均になる）
2. **だから直すのは見た目より先に「誰に・何を・どの順で」。** 情報設計 → 白黒ワイヤー → デザイン、の順番を守る。
   - [@hide_arugana](https://x.com/hide_arugana/status/2089510313054114278)、[@yuhei_design](https://x.com/yuhei_design/status/2088430490080682131)
3. **CVを動かすのは見た目より構成・論理・読み手の感情（不安）。**
   - [@enoyann](https://x.com/enoyann/status/1921707391152009489)「LP改善はデザインではなく、論理構成×感情設計が9割」、[@bradsmith](https://x.com/bradsmith/status/2055281011491999871)
4. **クライアントワークでは「なぜこのデザインか」を言葉にできることが価値になる。**「AIで作れるのに、なぜあなたに頼むのか」への答えにもなる。
   - [@halukik_0520](https://x.com/halukik_0520/status/1993912295802728957)、[@kanna_design2](https://x.com/kanna_design2/status/2092024906640736397)、[@misatoo_zukai](https://x.com/misatoo_zukai/status/2115380736044015856)（クライアントから「AIでも作れる時代に何で作ってるの？」と聞かれた話）

---

## 1. AIっぽさをなくす

### 1-1. 原則

| # | 原則 | 根拠となる投稿 |
|---|---|---|
| A1 | 「何を作るか」に加えて「どう作るか」（配色・書体・構成・余白のルール）を先に決めて渡す。決めていない部分はAIの既定値で埋まる | [@revolvtech](https://x.com/revolvtech/status/2111623282420277383), [@_yu_tanaka_](https://x.com/_yu_tanaka_/status/2116364729849724974) |
| A2 | 配色をいじる前に「全部が主役になっていないか」を確認する。最初に読ませるものを1つに絞る | [@kawai_design](https://x.com/kawai_design/status/2113027556009988318) |
| A3 | 装飾そのものは悪くない。消すべきなのは「なんとなく足した装飾」。意味を説明できない枠・影・アイコンは減らす | [@kawai_design](https://x.com/kawai_design/status/2113027556009988318) |
| A4 | 色に役割を持たせる（見出し／補足／行動）。中立色が画面の8〜9割、アクセント色は「一番うるさい色を一番少なく」使い、CTAに視線を集める | [@kawai_design](https://x.com/kawai_design/status/2113027556009988318), [@itsolelehmann](https://x.com/itsolelehmann/status/2039370884897534337)（Google Stitch のデザイナーの手順の紹介） |
| A5 | フォントを増やす前に、サイズと太さで強弱（ジャンプ率）をつける | [@kawai_design](https://x.com/kawai_design/status/2113027556009988318), [@revolvtech](https://x.com/revolvtech/status/2112868300673937786) |
| A6 | 関連する情報は近づけ、話が変わるところは余白を広げる（余白に強弱をつける）。AI生成はフォントも余白も大きくなりがちなので、小さく詰めてみる | [@kawai_design](https://x.com/kawai_design/status/2113027556009988318), [@okamoto_yuma_](https://x.com/okamoto_yuma_/status/2031417412009210197) |
| A7 | どこかでグリッドを意図して1か所だけ崩す、そのブランドにしか使えない写真を使う、情報に意図的な優先順位をつける。こうした「非対称な判断」を入れる | [@ecsite_produce](https://x.com/ecsite_produce/status/2075735829679661459), [@FSkifor](https://x.com/FSkifor/status/2074734531458851310) |
| A8 | ヒーローには「実際のプロダクト（実物）」を見せ、1つのディテールをページ全体に通す。誰の記憶にも残らないページを作らない | [@denizdoingstuff](https://x.com/denizdoingstuff/status/2114407641963237633) |
| A9 | 最初に感情（共感）から入る。誰のサイトで、着地した瞬間にどう感じてほしいか → その感情を素材・質感の言葉に置き換える（例：「スポーティ」ではなく「建築的な石灰岩」「紙にインク」）→ デザインシステムに落とす | [@itsolelehmann](https://x.com/itsolelehmann/status/2039370884897534337) |
| A10 | AIは想像させるより模倣させる方が得意。手描きワイヤー、好きなセクションのスクショ、ムードボードを先に渡し、「clean にして」とは言わずに clean の見本を見せる | [@om_patel5](https://x.com/om_patel5/status/2025705776434520284) |
| A11 | 参考はレイアウトを真似ず、余白・文字サイズ・色の「ルール」だけ合わせる。参考サイトのロジックや構成は学ぶが、文言・ビジュアル・色はコピーしない | [@iavinashtr](https://x.com/iavinashtr/status/2115096059966083243), [@askOkara](https://x.com/askOkara/status/2074112982859264274) |
| A12 | 参考を3つ集めたら、タイポ・色・余白・階層に加えて「その参考があえて避けていること」も抜き出す。最後に参考と並べて比べ、写真・コピー・ボタン配置で「自分のもの」にする | [@milesdeutscher](https://x.com/milesdeutscher/status/2101099200780116104) |
| A13 | 修正は範囲を絞って小さく何度も回す（例：「余白だけ」「色は変えずにコントラストだけ」）。範囲を絞らないとAIは全体を作り直してしまう | [@kieranklaassen](https://x.com/kieranklaassen/status/1992815691339100420) |
| A14 | AIに「AIっぽさをなくして」「もっとおしゃれに」と頼んでも、別の無難なテンプレートに寄っていくだけ。「どこをどう直すか」を具体的に指示し、文言は変えさせない | [@revolvtech](https://x.com/revolvtech/status/2112868300673937786), [@kawai_design](https://x.com/kawai_design/status/2113027556009988318), [@ecsite_produce](https://x.com/ecsite_produce/status/2075735829679661459) |
| A15 | 生成時に縛るだけでは不十分。モデルは平均へ戻っていくので、出来上がった後の監査（重大度順のチェックリスト）を別工程として設ける | [@notEgoyard](https://x.com/notEgoyard/status/2099520609986154745) |
| A16 | AIはたたき台までは速い。そこから人の目で違和感を見つけて仕上げる（写真の不自然なツヤ、均一すぎる質感なども直す） | [@revolvtech](https://x.com/revolvtech/status/2111728996266496383) |
| A17 | 「AIっぽい」と一言で済ませず、どこがどう悪いかを言葉にする。目的は「人に見せるときに余計な認知負荷をかけないこと」 | [@koi_zoom1](https://x.com/koi_zoom1/status/2112415770844221788), [@kgsi](https://x.com/kgsi/status/2099414308832866474), [@_syukuya](https://x.com/_syukuya/status/2112794870004044223) |
| A18 | 人間のデザイナーも無意識にAI的な「安全な選択」へ寄っていくことがある。自分らしさ（判断）を意識的に入れる | [@ecsite_produce](https://x.com/ecsite_produce/status/2092474702426210648) |
| A19 | 一方で、ICP（理想の顧客像）が見慣れたレイアウトを選ぶことも大事。奇抜さそのものは目的ではない（ファッション系の見た目をメールマーケ会社に使うのは誤り） | [@hewarsaber](https://x.com/hewarsaber/status/1830594909230747981) |

### 1-2. 「AIっぽさ」チェックリスト（見え方 → 直し方）

| 見え方（AI-look tell） | 直し方 | 出典 |
|---|---|---|
| 紫→青（インディゴ）のグラデーション、光るエフェクト、背景のグロー | 単色＋役割を決めた配色（中立色8〜9割／アクセントはCTAに）。グラデーションは意味がある場合だけ使う | [@so_ainsight](https://x.com/so_ainsight/status/2112743182744404033), [@FSkifor](https://x.com/FSkifor/status/2074734531458851310), [@vinicsr](https://x.com/vinicsr/status/2111109782622912623), [@MrBallaz](https://x.com/MrBallaz/status/2024071716763242781) |
| Inter（既定のサンセリフ）をあらゆるサイズに使う | 性格のある書体を1ペアだけ選ぶ。和文はターゲットや印象に合わせて選ぶ | [@denizdoingstuff](https://x.com/denizdoingstuff/status/2114407641963237633), [@iavinashtr](https://x.com/iavinashtr/status/2115096059966083243), [@DesignerTomomi](https://x.com/DesignerTomomi/status/1958276972217602472) |
| 流行のイタリックセリフ（「バイブコーディングで作った」の新しい目印になりつつある） | 流行りものを避け、ブランドの理由で書体を選ぶ | [@jamesm](https://x.com/jamesm/status/2106311114967380176) |
| 中央寄せヒーロー＋同じ形の機能カード3枚、ベントグリッド | 情報の優先順位でレイアウトを決める。非対称や意図的な崩しを入れる | [@notEgoyard](https://x.com/notEgoyard/status/2099520609986154745), [@FSkifor](https://x.com/FSkifor/status/2074734531458851310), [@DevaiahShrithan](https://x.com/DevaiahShrithan/status/2111540255350554743), [@wwardenn](https://x.com/wwardenn/status/2113039393493749925) |
| カードの入れ子、角丸カード、すりガラス、左に色線の付いたカード | 枠で区切らず、余白と近接でまとめる。説明できない枠や影は削る | [@so_ainsight](https://x.com/so_ainsight/status/2112743182744404033), [@vikktorrrre](https://x.com/vikktorrrre/status/2092618580902728176), [@FSkifor](https://x.com/FSkifor/status/2074734531458851310), [@kawai_design](https://x.com/kawai_design/status/2113027556009988318) |
| 色付き背景の上にグレーの文字 | コントラストを確保する（アクセシビリティ） | [@so_ainsight](https://x.com/so_ainsight/status/2112743182744404033), [@pifagor_dao](https://x.com/pifagor_dao/status/2114420110031003974) |
| 見出し→アイコン→テキストの繰り返し、完全に対称なグリッド、きっちり均等な余白 | 余白に強弱をつけ、セクションごとにリズムを変える | [@ecsite_produce](https://x.com/ecsite_produce/status/2075164820073238577), [@revolvtech](https://x.com/revolvtech/status/2112098930825773098) |
| 見出しの上に毎回付くeyebrow（小見出し）、バッジ、ピル、ステータス表示 | 本当に必要な場所だけに残す | [@FSkifor](https://x.com/FSkifor/status/2074734531458851310), [@vinicsr](https://x.com/vinicsr/status/2111109782622912623) |
| アイコン代わりの絵文字、どこにでも Lucide アイコン | アイコンは意味があるときだけ使い、セットを統一する（Phosphor や Streamline の SVG など、既定以外のセット） | [@vikktorrrre](https://x.com/vikktorrrre/status/2092618580902728176), [@denizdoingstuff](https://x.com/denizdoingstuff/status/2114407641963237633), [@MrBallaz](https://x.com/MrBallaz/status/2024071716763242781) |
| shadcn の既定のグレーで、ブランドカラーがない | ブランドカラーをトークンとして定義し、コンポーネントをカスタマイズする | [@denizdoingstuff](https://x.com/denizdoingstuff/status/2114407641963237633), [@MrBallaz](https://x.com/MrBallaz/status/2024071716763242781) |
| ボタンのスタイルが6種類ある、ページごとに見た目がぶれる | 1画面に主ボタン1つ。ボタン・入力欄・カードのスタイルを洗い出して1種類ずつに統合し、8pxの余白スケールに揃える | [@iavinashtr](https://x.com/iavinashtr/status/2115096059966083243), [@om_patel5](https://x.com/om_patel5/status/2025705776434520284) |
| 「Transform your workflow」「Unlock your potential」「シームレス」「革新的」のような中身のないコピー | 具体的な数字・対象者・変化を書く（コピーを具体的に、CTAの文言を改善する） | [@vikktorrrre](https://x.com/vikktorrrre/status/2092618580902728176), [@iavinashtr](https://x.com/iavinashtr/status/2115096059966083243), [@FSkifor](https://x.com/FSkifor/status/2074734531458851310), [@revolvtech](https://x.com/revolvtech/status/2112098930825773098) |
| 不自然な改行・文字間隔、英数字の違和感（和文で特に目立つ） | 改行位置を手で直す。字間・英数字の書体とサイズを調整する | [@revolvtech](https://x.com/revolvtech/status/2112098930825773098), [@revolvtech](https://x.com/revolvtech/status/2111680621424918863) |
| 写真の光や質感の不一致、ツヤや焼き目が均一すぎる、主役と背景で質感がずれる | 光を統一し、質感を揃え、構図を見直す | [@revolvtech](https://x.com/revolvtech/status/2112098930825773098), [@revolvtech](https://x.com/revolvtech/status/2111728996266496383) |
| ブランドと関係のないストック画像やAI画像（「いかにも素材」、海外感、架空っぽさ） | 第一候補はオリジナル撮影。素材を使う場合は「本当にこの会社にありそうか」「日本の企業や店舗の空気に合うか」で選ぶ | [@ll_n_a_o_ll](https://x.com/ll_n_a_o_ll/status/2009746503074783557), [@FSkifor](https://x.com/FSkifor/status/2074734531458851310), [@syo_izumi](https://x.com/syo_izumi/status/2034630388560412943) |
| 偽のダッシュボード画像、プロダクトの実物がないヒーロー | 実際のプロダクト画面や実物の写真を使う | [@jc_coder1](https://x.com/jc_coder1/status/2051938108728361109), [@denizdoingstuff](https://x.com/denizdoingstuff/status/2114407641963237633) |
| 明朝体＋青紫系＋カード型の組み合わせ（日本語サイトでの目印の例） | ブランドの理由で書体と色を選び直す | [@xxx_UTI_xxx](https://x.com/xxx_UTI_xxx/status/2107120740432846942) |
| 文字が小さすぎるボタン、長すぎる1行 | タップしやすいサイズにし、1行の長さを制御する。375px幅で確認する | [@PartyStraw](https://x.com/PartyStraw/status/2115859480952913984), [@iavinashtr](https://x.com/iavinashtr/status/2115096059966083243) |
| 空の状態・読み込み中・エラーの画面がない | リストやフォームごとに3つの状態をデザインする | [@iavinashtr](https://x.com/iavinashtr/status/2115096059966083243) |

### 1-3. AIと一緒に作るときの流れ（実務者のワークフローから組み立て）

1. 製品・読み手・トーンを先に書き出す（例：Impeccable の `init`。PRODUCT.md / DESIGN.md に保存しておく）。[@so_ainsight](https://x.com/so_ainsight/status/2112743182744404033), [@ReignSwords](https://x.com/ReignSwords/status/2115901370197057731), [@PrakashS720](https://x.com/PrakashS720/status/2040725071145377817)
2. 作る前に、プロダクトの考え・ユーザーの痛み・ビジュアルのムード・ページ構成・技術的な制約を渡す。[@jc_coder1](https://x.com/jc_coder1/status/2051938108728361109)
3. 情報設計 → 白黒ワイヤー（手描きでもよい）→ ビジュアル。[@hide_arugana](https://x.com/hide_arugana/status/2089510313054114278), [@om_patel5](https://x.com/om_patel5/status/2025705776434520284)
4. デザインシステム（色の役割、書体1ペア、余白スケール、コンポーネント）を先に固める。[@om_patel5](https://x.com/om_patel5/status/2025705776434520284), [@Design_emotto](https://x.com/Design_emotto/status/2111007308906205380)（デザインシステムをほぼ渡さずAIに任せた部分は納得できず、結局手で作り直した検証）
5. 生成したら範囲を絞って反復し、最後に監査（チェックリスト1-2を使う）。[@kieranklaassen](https://x.com/kieranklaassen/status/1992815691339100420), [@notEgoyard](https://x.com/notEgoyard/status/2099520609986154745)
6. 参考と並べて比べ、写真・コピー・ディテールで固有のものにする。[@milesdeutscher](https://x.com/milesdeutscher/status/2101099200780116104)

---

## 2. 情報設計（IA）

### 原則
| # | 原則 | 根拠となる投稿 |
|---|---|---|
| I1 | デザインに入る前にワイヤーフレームで「誰に、何を、どんな順番で伝えるか」を決める | [@mamafuri_school](https://x.com/mamafuri_school/status/2108382161489502539), [@hide_arugana](https://x.com/hide_arugana/status/2089510313054114278) |
| I2 | 情報量が多いこと自体は問題ではない。問題は「すべての要素が同じ強さで主張していること」。減らす前に優先順位を整える | [@yuhei_design](https://x.com/yuhei_design/status/2088430490080682131) |
| I3 | 上手な人の流れ：①訴求内容に優先順位をつけて細かく分ける ②情報のコントラスト（強弱）を意図して設計する ③ターゲットと目的から主役を決める ④レイアウト・文字組・余白の一つひとつに意図を持たせる | [@yuhei_design](https://x.com/yuhei_design/status/1834698587055464536) |
| I4 | 迷ったら目的に戻る：誰に届けるか／どんな順番で読んでもらうか／どの感情を動かしたいか／意図や目的からぶれていないか | [@CW_kumi](https://x.com/CW_kumi/status/1999393934599217581) |
| I5 | 白黒ワイヤーの段階で見るのは、視線誘導・情報の優先順位・余白・重心。色や写真を先に考えると「なんとなくそれっぽい」に引っ張られる | [@hide_arugana](https://x.com/hide_arugana/status/2089510313054114278) |
| I6 | 流し読みでも伝わるようにする（強弱やあしらいで、スクロールしていても要点が目に止まる）。Z型・F型の視線を意識する | [@DesignerTomomi](https://x.com/DesignerTomomi/status/1958276972217602472), [@hug_design_hp](https://x.com/hug_design_hp/status/1888872308007469420), [@manaberu_ad](https://x.com/manaberu_ad/status/1892178103545508329) |
| I7 | 視線誘導は「読ませる技術」にすぎない。成果には「行動させる設計」（共感 → 次が気になるストーリー → 安心材料つきのCTA）が要る | [@yu_webdesigner](https://x.com/yu_webdesigner/status/1887686325996036415) |
| I8 | LPの各ブロックの「勝ち」は、次のブロックを読み進めてもらうこと。各ブロックで読み手がどう感じるか（興味→不安→疑い→安心→ワクワク→期待→面倒→驚き→行動）を設計する | [@KAZ51501118](https://x.com/KAZ51501118/status/1765664828574834783) |
| I9 | サイトマップとワイヤーを手順どおりに確定させると、途中の「やっぱりこれを追加して」「元に戻して」が減る。サイトマップ：リサーチ→構造設計→案→社内レビュー→提案→確定。ワイヤー：画面構造→取材→撮影→原稿のコンセプト→原稿→WF案→社内レビュー→提案→確定 | [@Okamoto_Lexa](https://x.com/Okamoto_Lexa/status/1897231984105255049) |
| I10 | 構成案やワイヤーの受け止め方はクライアントによって違う。最初の段階で各手順を丁寧にすり合わせる | [@irick_web](https://x.com/irick_web/status/1990377405060620573) |
| I11 | 採用サイトは「会社紹介」ではなく「求職者と自分との接点」（どんな仕事か、どんな人がいるか、自分が働くイメージを持てるか）を必要な順番で届ける | [@arai_artpeace](https://x.com/arai_artpeace/status/2048900000290340951), [@kei_ssoken](https://x.com/kei_ssoken/status/1942365513306251398) |
| I12 | 見に来る人の目的が違うなら導線を分ける（採用で来た人は働く環境を、顧客は実績を知りたい。混ぜるとどちらも途中で帰ってしまう） | [@likg_0126_mk](https://x.com/likg_0126_mk/status/2114883328679567407) |
| I13 | 情報量の多いコーポレートサイトは、図解やポイント整理で強みを直感的に伝え、迷わない導線にする。事例ページにはフィルターや検索を付ける | [@a_mamamochi](https://x.com/a_mamamochi/status/1949574239549612400), [@_mmmm512_](https://x.com/_mmmm512_/status/1972442553422336132) |
| I14 | 派手なビジュアルより、情報設計とコンテンツの階層を優先する。先にスタイルや情報密度の原則を調べ、それを制約（skill）にしてから作る | [@muratcan](https://x.com/muratcan/status/1989099477894922679) |

### IAの進め方（skill用に整理）
1. 目的とCVの定義（下の3章のヒアリングで決める）
2. 読み手の解像度を上げる：ペルソナ × 心理的なハードル（不安・抵抗感）× カスタマージャーニー（[@msdesign1213](https://x.com/msdesign1213/status/2037280934928531752), [@booksoccermark](https://x.com/booksoccermark/status/1977936146551157115)）
3. 競合調査と自社の強みの整理（[@ukamai_design](https://x.com/ukamai_design/status/2068849416245772525), [@file_webcreator](https://x.com/file_webcreator/status/2107592989153321292)）
4. 伝える内容を洗い出して優先順位をつけ、主役を1つ決める（I2・I3）
5. 構成（セクション順）を感情の流れで並べる（I8、4章の構成テンプレ）
6. サイトマップ → 白黒ワイヤーで、視線・余白・重心・CTA位置を確認（I5・I9）
7. クライアントとすり合わせて確定（I10）→ その後にビジュアルデザイン
8. 流し読みテスト：見出しだけを追って話が通じるか（I6）

---

## 3. 読み手とクライアントを理解する

### 原則
| # | 原則 | 根拠となる投稿 |
|---|---|---|
| U1 | 「どんなデザインが好きですか？」より「今どんなことに困っていますか？」を聞く | [@chi_design_0303](https://x.com/chi_design_0303/status/2110513733793378409) |
| U2 | 参考サイトを見せられたら、色やフォントを決める前に「どこが気に入ったか」を聞く（「ボタンが分かりやすい」→ CVのしやすさを重視している、と読み取る） | [@kazm_n18](https://x.com/kazm_n18/status/2106217719670682038) |
| U3 | 感覚のずれをなくす：参考デザイン20個を一緒に点数化して「なぜそう感じたか」を言葉にする／好きなブランドや車を聞いて美意識をつかむ／「なぜそれがいいのか」まで深掘りする／理念を聞いたうえで、理由を添えて逆提案する | [@gun_designer](https://x.com/gun_designer/status/2044398383377649912) |
| U4 | 目的は「問い合わせを増やしたい」で止めずに絞り込む（どんな人から、メールか電話か）。「老若男女みんなに」は誰にも刺さらない。本当の競合はヒアリングで掘り出す（和食店の本当の競合は隣のお弁当・食料品直売所だった） | [@nagataprogram](https://x.com/nagataprogram/status/2066305946406486386) |
| U5 | 「30代女性向け」だけではデザインの根拠にならない。ペルソナに心理的なハードルを掛け合わせる（例：敏感肌で「肌荒れして失敗したくない」→ FVに「パッチテスト済み」「30日間返金保証」を置く、という論理が生まれる） | [@msdesign1213](https://x.com/msdesign1213/status/2037280934928531752) |
| U6 | 事業がうまくいっているクライアントほど、自分のお客様を高い解像度で語れる。クライアントのお客様像を聞き出すことが制作の要 | [@peachpic37](https://x.com/peachpic37/status/1920755227713556858) |
| U7 | CVRの相談では、施策の前に「どんな人が来るのか／その人に買う気はあるのか／そういう人がどこにどれだけいるのか」を考える | [@EC_hyokori](https://x.com/EC_hyokori/status/2109406186751832076) |
| U8 | 読み手の本音（悩み・嫉妬・焦り）は匿名のQ&Aサイトなどの生の声から拾う | [@ai_kisuke](https://x.com/ai_kisuke/status/1998879237705707808) |
| U9 | ペルソナは具体的な1人として描き（名前・年齢・家族・仕事）、「この人ならここで不安になるか？」と何度も立ち止まる（例：口コミやQ&Aを厚くする、施術者の人柄を見せる） | [@ukamai_design](https://x.com/ukamai_design/status/2068849416245772525), [@sosod_44](https://x.com/sosod_44/status/1983292705678430655) |
| U10 | デザイナーは「なぜこのデザインか」を言葉にし、経営者の悩み（売上・採用・ブランディング）に関心を持ち、「それ本当に必要ですか？」と言える発注者目線を持つ | [@halukik_0520](https://x.com/halukik_0520/status/1993912295802728957), [@hashiRdesign_ri](https://x.com/hashiRdesign_ri/status/1806285516976844968) |
| U11 | AIに置き換えられにくいのは、クライアントがまだ言葉にできていない課題を引き出せる、ブランドの世界観や文脈を保てる、複数案を出して一緒に考えられるデザイナー | [@kanna_design2](https://x.com/kanna_design2/status/2092024906640736397) |
| U12 | ステップアップの壁は「なんとなく作る」から「設計で作る（ターゲット・目的・競合を踏まえて理由を説明できる）」への移行。超えるには情報設計の知識が要る | [@kazm_n18](https://x.com/kazm_n18/status/2082231382089290188), [@kazm_n18](https://x.com/kazm_n18/status/2089477627409277333) |
| U13 | クライアントの事業や業界の知識が質を決める。営業資料を読み込み、内容を理解してから書く | [@minaWeb0728](https://x.com/minaWeb0728/status/1969674406512488848), [@a_mamamochi](https://x.com/a_mamamochi/status/1949574239549612400) |
| U14 | 「デザインの目的はお客様の課題解決」。デザイナーはアーティストではなくコンサルタントに近い。「なぜ」を何度も問う | [@sakuao_Dz](https://x.com/sakuao_Dz/status/2017804153142317280) |

### ヒアリング質問リスト（投稿をまとめ、重複を除いたもの）
**事業・目的**（[@nocodestyle](https://x.com/nocodestyle/status/1913725219254280453), [@erika_webdesign](https://x.com/erika_webdesign/status/1748919308800102664), [@nagataprogram](https://x.com/nagataprogram/status/2066305946406486386)）
- 事業やサービスの概要、理念や想い。今いちばん困っていること（課題）
- このサイトやLPで何を達成したいか（集客／採用／ブランディング／販売）
- CV（成果）の定義：何をもって成功とするか。どんな人から、どの手段（フォーム・電話・LINE・予約）で
- 新規かリニューアルか。今のサイトのどこが課題か
- 公開希望日、予算感

**読み手（クライアントのお客様）**（[@peachpic37](https://x.com/peachpic37/status/1920755227713556858), [@msdesign1213](https://x.com/msdesign1213/status/2037280934928531752), [@EC_hyokori](https://x.com/EC_hyokori/status/2109406186751832076)）
- いちばん来てほしいお客様は具体的にどんな人か（実在する上位顧客の話を聞く）
- その人が申し込む前に感じる不安・抵抗感・「でも…」は何か
- どこからサイトに来るか（広告・検索・SNS・紹介）。来たときにどれくらい買う気があるか
- お客様がよく口にする言葉、よく受ける質問

**競合・強み**（[@nagataprogram](https://x.com/nagataprogram/status/2066305946406486386), [@nocodestyle](https://x.com/nocodestyle/status/1913725219254280453)）
- 本当にライバルだと思っている相手（業種が違う相手も含む）
- 他社と違うところ、推したい魅力。それを証明できるもの（数字・実績・お客様の声・メディア掲載・資格）

**デザインの方向性**（[@kazm_n18](https://x.com/kazm_n18/status/2106217719670682038), [@gun_designer](https://x.com/gun_designer/status/2044398383377649912), [@erika_webdesign](https://x.com/erika_webdesign/status/1748919308800102664)）
- 参考サイトの「どこが」好きか、その理由
- 参考を5〜20個見せて点数をつけてもらい、理由を言葉にする
- 好きなブランドや車など、デザイン以外での好み
- ブランドカラーやトーン、避けたい印象

**素材・運用・環境**（[@nocodestyle](https://x.com/nocodestyle/status/1913725219254280453), [@nagataprogram](https://x.com/nagataprogram/status/2107037833244397575)）
- ロゴ、写真（撮影できるか）、イラスト、原稿（もらうか作るか）
- 必要な機能（フォーム、動画、アニメーション、CMSと更新頻度）
- サーバーとドメインの契約者、今の保守契約、公開後に更新するのは誰か
- SNSアカウント、SEO・MEO・解析の希望

---

## 4. CVにつながる画面設計

### 原則
| # | 原則 | 根拠となる投稿 |
|---|---|---|
| C1 | FVで「誰の、どんな悩みを、どう解決するか」が一目で伝わるか。おしゃれだが具体性のないキャッチは✕ | [@enoyann](https://x.com/enoyann/status/1921707391152009489) |
| C2 | ヒーローを見て5〜7秒で何のサービスか分からなければ失敗。ヒーローに入れるもの：見出し、用途を書いたサブ見出し、流し読みできるベネフィット、CTA、社会的証明 | [@askOkara](https://x.com/askOkara/status/2074112982859264274), [@Frontend_Prince](https://x.com/Frontend_Prince/status/2085706733616312340), [@hewarsaber](https://x.com/hewarsaber/status/1830594909230747981) |
| C3 | 社会的証明（評価・レビュー数・ロゴ・利用者数）はページ上部、見出しより前に置いてもよい | [@tobiframe](https://x.com/tobiframe/status/2037733918946779353), [@Frontend_Prince](https://x.com/Frontend_Prince/status/2085706733616312340), [@SammyLandix4o](https://x.com/SammyLandix4o/status/2107844134346375598) |
| C4 | 広告と着地先の約束・言葉を揃える（メッセージマッチ）。1ページに1オファー、1CTA | [@bradsmith](https://x.com/bradsmith/status/2055281011491999871), [@JunTakeda11](https://x.com/JunTakeda11/status/2022415484361281857) |
| C5 | CTAは1種類に絞り、ページ内で2〜3回繰り返す。各セクションの下に分かりやすいCTAを置く | [@askOkara](https://x.com/askOkara/status/2074112982859264274), [@enoyann](https://x.com/enoyann/status/1921707391152009489) |
| C6 | CTAの文言は製品名ではなく結果を売る（"Shop Now" より "Brew Your Best Sleep"）。「今すぐ登録する」→「今すぐ体験してみる」でクリック率+31%という報告 | [@tobiframe](https://x.com/tobiframe/status/2037733918946779353), [@ryouma_ad](https://x.com/ryouma_ad/status/1987477768775336349) |
| C7 | CTAの近くに安心材料を置く：マイクロコピー（「簡単1分で入力完了」「キャンセルOK」「3,000人が体験」）、ボタンの下に保証。フォームの下に「※途中で離脱しても料金は発生しません」を入れてCVR+23%という報告 | [@manaberu_ad](https://x.com/manaberu_ad/status/1849998544163463610), [@yu_webdesigner](https://x.com/yu_webdesigner/status/1887686325996036415), [@ryouma_ad](https://x.com/ryouma_ad/status/1987477768775336349), [@tobiframe](https://x.com/tobiframe/status/2037733918946779353) |
| C8 | 不安は離脱につながる。読み手の「でも…」に一つずつ先回りして答える（「こんな方にはおすすめしません」、全額返金保証、FAQ） | [@enoyann](https://x.com/enoyann/status/1921707391152009489), [@enoyann](https://x.com/enoyann/status/1922598261485174853), [@akane_furuno](https://x.com/akane_furuno/status/1908742967646707820) |
| C9 | 機能ではなくベネフィット（使った後の生活の変化）を書く | [@enoyann](https://x.com/enoyann/status/1921707391152009489), [@SammyLandix4o](https://x.com/SammyLandix4o/status/2107844134346375598) |
| C10 | 構成の型の例：共感 → 理想の未来 → なぜ今必要か → 解決策（商品）→ 信頼・実績 → 不安の払拭（FAQ）→ CTA（今買う理由）。この順に変えてCV率が0.4%→1.8%になったという報告 | [@akane_furuno](https://x.com/akane_furuno/status/1908742967646707820) |
| C11 | 高額商品は「不安との戦い」。機能を並べる・安さを推す・即決を煽るのは✕。意思決定者の不安を解消し、導入実績と効果を詳しく見せ、検討の過程に寄り添う | [@yuki_web0322](https://x.com/yuki_web0322/status/1868113753767887061) |
| C12 | 「足す」より「引く」。FVを着用写真1枚＋キャッチコピーにし、購入ボタンの周りのバナーを外したらCVRが上がった例 | [@MakeShop_furuya](https://x.com/MakeShop_furuya/status/2030773053119189224) |
| C13 | 権威・信頼：メディア掲載、リピート率、お客様の声、顔出し。第三者の評価で「信じてよい」と思える空気をつくる | [@enoyann](https://x.com/enoyann/status/1921707391152009489), [@rinko3_17](https://x.com/rinko3_17/status/1801561647279898735) |
| C14 | フォーム（EFO）：項目を「今取得しないと困る情報」と「後から確認できる情報」に分ける。エラー表示を分かりやすく、スマホで入力しやすく | [@promo_one_2025](https://x.com/promo_one_2025/status/2110151643283194321), [@official74049](https://x.com/official74049/status/1938066506069512219), [@Design_to2](https://x.com/Design_to2/status/1809699995609911360) |
| C15 | CVR改善の10項目：ペルソナのずれ／広告・LP・コンテンツの訴求の一致／CVハードル（購買意欲に応じて）／CV導線／CTAの見た目／文言とマイクロコピー／EFO／FV／モバイル／表示速度 | [@JunTakeda11](https://x.com/JunTakeda11/status/2022415484361281857) |
| C16 | どこで落ちているかを指標の階層で特定する（CTRが低い→広告文・クリエイティブ、CVRが低い→LPのFVやフォーム）。数値だけでは理由が分からないので、ヒートマップなどで仮説を立て、一つずつ改善する | [@natsu_aiaiai](https://x.com/natsu_aiaiai/status/2106512126357713166), [@signalz_jp](https://x.com/signalz_jp/status/2110602186795126905), [@anytimeAndante](https://x.com/anytimeAndante/status/2113042651075518822) |
| C17 | CVの質を見る（CVは増えたが商談や受注につながらない、という状態に注意） | [@IA_kubota](https://x.com/IA_kubota/status/2108674806912868675) |
| C18 | ペルソナごとに訴求を変えたLPと広告を作り分ける（AIで量産のコストが下がった） | [@ryo_mktg](https://x.com/ryo_mktg/status/2106671834108404119) |
| C19 | モバイル／D2C：社会的証明と星評価をファーストビュー内に、摩擦のない信頼シグナルをすぐ下に置く（本文は途中で切れていて、位置の詳細は未確認） | [@williamdtc2y](https://x.com/williamdtc2y/status/2107828902894751899) |
| C20 | 短い構成で勝つ例もある（動画＋お客様の声5件＋申込ボタンだけ。「LPは短く、証拠は多く」） | [@xNATSUGONx](https://x.com/xNATSUGONx/status/1988219915439141304) |
| C21 | トラフィックを増やす前にページを直す（CVRが1%→2%になればリード数は倍） | [@bradsmith](https://x.com/bradsmith/status/2055281011491999871) |

### CVチェックリスト
- [ ] FVだけで「誰向けか／何が得られるか／次に何をするか」が分かる（5〜7秒テスト）
- [ ] 見出しは具体的（対象者・数字・変化）。中身のない常套句がない
- [ ] 広告や流入元の言葉とFVの言葉が一致している
- [ ] 社会的証明（評価・件数・ロゴ・掲載実績）が上部にある
- [ ] CTAは1種類で、2〜3回繰り返している。文言は結果を表す動詞
- [ ] CTAの近くにマイクロコピーと保証がある（所要時間・費用が発生しない・キャンセル可・返金）
- [ ] ペルソナの不安を洗い出し、それぞれにページ内で答えている（FAQ・保証・「おすすめしない人」）
- [ ] 感情の流れ（共感→理想→根拠→安心→行動）が途切れない
- [ ] CTAの周りに迷わせる要素（余計なバナーやリンク）がない
- [ ] フォームの項目は必須なものだけ。エラー表示は分かりやすく、スマホで入力しやすい
- [ ] 375px幅で、文字サイズ・行間・ボタンサイズに問題がない。表示が速い
- [ ] 計測できる状態で、どの指標の段階で落ちているかを特定できる

---

## 5. その他の強いテーマ

- **デザインを「言葉にすること」自体が商品になる**：「作業」を売るのではなく「売上を上げるデザイン」を提案する（[@kazm_n18](https://x.com/kazm_n18/status/2068306631340040216), [@gun_designer](https://x.com/gun_designer/status/2002307566722818421)）。AIで作った原稿やデザイン案を持ち込まれたとき、デザイナーとして何ができるか（[@miGraphic](https://x.com/miGraphic/status/2111442468252315756)）。
- **センス（taste）は判断として現れる**：AIエージェントはセンスをなくすのではなく、センスがあるかどうかを露わにする（レイアウトが退屈なとき、余白がおかしいとき、デザインに物語がないときに気づけるか）（[@jc_coder1](https://x.com/jc_coder1/status/2051938108728361109)）。
- **AIデザイン用 skill の流行**：Anthropic の frontend-design、Impeccable（init / critique / audit / polish ＋ 決定論的な検出ルール約60）、UI UX Pro Max、Hallmark など、「AIっぽい見た目」を事前に禁止する、または事後に監査する skill が多数出回っている（[@adiix_official](https://x.com/adiix_official/status/2077760072109666579), [@pifagor_dao](https://x.com/pifagor_dao/status/2114420110031003974), [@chenzeling4](https://x.com/chenzeling4/status/2077453398472011867), [@sitin_dev](https://x.com/sitin_dev/status/2008353873342472229)）。一方で「みんなが同じ skill を使えば、それが新しいAIっぽさになるのでは」という指摘もある（[@tkglabs](https://x.com/tkglabs/status/2116509753333674316)）→ 禁止リストだけでなく、案件固有の判断（ブランド・読み手・実物の素材）を必ず入れること。
- **プロンプトに入れるべき観点**：視線導線、情報の優先順位、ジャンプ率、余白設計、コピーライティング、タイポグラフィ、写真のディレクション、配色とライティング、世界観の言語化（[@ane5mama](https://x.com/ane5mama/status/2074604542298292287)）。

---

## 6. ギャップと注意点
- 日本の著名なUI/UXデザイナーやエージェンシーによる、情報設計の深い長文スレッドはあまり拾えなかった（実務者の投稿は「制作実績」や「学習記録」が中心）。IAの理論面（カードソート、ユーザーテストなど）は書籍や記事で補う必要がある。
- 数値つきの改善報告（CVR+23%、0.4%→1.8% など）は投稿者の自己申告で、検証されていない。skill では「事例」として扱い、保証された数字としては使わない。
- 英語圏の「AI slop」関連はツール宣伝の投稿が多い。見え方の列挙は多くの投稿で一致するので信頼できるが、ツールの効果は検証していない。
- 一部の投稿（@revolvtech の18選など）は、詳細が画像内にあり本文では取得できなかった。本文に書かれた項目だけを使っている。
- BtoBのリード獲得型（資料請求やホワイトペーパー）や、BtoBサイトの比較検討向けの設計に特化した投稿は少なかった。アクセシビリティ（コントラスト・フォーカスなど）を正面から扱った投稿もごく少数（Impeccable の audit で触れられる程度）。
- 意見が割れる点：[@MrBallaz](https://x.com/MrBallaz/status/2024071716763242781) はグラスモーフィズムや動きの多いマイクロインタラクションを勧めるが、@FSkifor はグラスモーフィズムを避けるべきものに挙げ、[@melfoy_work](https://x.com/melfoy_work/status/2068276960158011740) は（skill の構成例として）モーションを250ms以内に抑える。skill では「ブランドの理由があれば使ってよい」という判断基準で扱うのが妥当。

---

## 出典一覧（handle → 投稿）
revolvtech: 2111623282420277383, 2111680621424918863, 2112098930825773098, 2112868300673937786, 2111728996266496383 / kawai_design: 2113027556009988318 / ecsite_produce: 2075164820073238577, 2075735829679661459, 2092474702426210648 / ane5mama: 2074604542298292287 / so_ainsight: 2112743182744404033 / okamoto_yuma_: 2031417412009210197 / hide_arugana: 2089510313054114278 / yuhei_design: 2088430490080682131, 1834698587055464536 / CW_kumi: 1999393934599217581 / _yu_tanaka_: 2116364729849724974 / koi_zoom1: 2112415770844221788 / kgsi: 2099414308832866474 / _syukuya: 2112794870004044223 / xxx_UTI_xxx: 2107120740432846942 / Design_emotto: 2111007308906205380 / tkglabs: 2116509753333674316 / misatoo_zukai: 2115380736044015856 / miGraphic: 2111442468252315756 / ll_n_a_o_ll: 2009746503074783557 / syo_izumi: 2034630388560412943
vikktorrrre: 2092618580902728176 / om_patel5: 2025705776434520284 / kieranklaassen: 1992815691339100420 / notEgoyard: 2099520609986154745 / MrBallaz: 2024071716763242781 / iavinashtr: 2115096059966083243 / denizdoingstuff: 2114407641963237633 / vinicsr: 2111109782622912623 / DevaiahShrithan: 2111540255350554743 / jamesm: 2106311114967380176 / FSkifor: 2074734531458851310 / jc_coder1: 2051938108728361109 / milesdeutscher: 2101099200780116104 / itsolelehmann: 2039370884897534337 / muratcan: 1989099477894922679 / wwardenn: 2113039393493749925 / melfoy_work: 2068276960158011740 / pifagor_dao: 2114420110031003974 / ReignSwords: 2115901370197057731 / PartyStraw: 2115859480952913984 / PrakashS720: 2040725071145377817 / adiix_official: 2077760072109666579 / chenzeling4: 2077453398472011867 / sitin_dev: 2008353873342472229 / hewarsaber: 1830594909230747981 / askOkara: 2074112982859264274 / bradsmith: 2055281011491999871
mamafuri_school: 2108382161489502539 / DesignerTomomi: 1958276972217602472 / hug_design_hp: 1888872308007469420 / manaberu_ad: 1892178103545508329, 1849998544163463610 / yu_webdesigner: 1887686325996036415 / KAZ51501118: 1765664828574834783 / Okamoto_Lexa: 1897231984105255049 / irick_web: 1990377405060620573 / arai_artpeace: 2048900000290340951 / kei_ssoken: 1942365513306251398 / likg_0126_mk: 2114883328679567407 / a_mamamochi: 1949574239549612400 / _mmmm512_: 1972442553422336132 / booksoccermark: 1977936146551157115 / file_webcreator: 2107592989153321292
chi_design_0303: 2110513733793378409 / kazm_n18: 2106217719670682038, 2082231382089290188, 2089477627409277333, 2068306631340040216 / gun_designer: 2044398383377649912, 2002307566722818421 / nagataprogram: 2066305946406486386, 2107037833244397575 / msdesign1213: 2037280934928531752 / peachpic37: 1920755227713556858 / EC_hyokori: 2109406186751832076 / ai_kisuke: 1998879237705707808 / ukamai_design: 2068849416245772525 / sosod_44: 1983292705678430655 / halukik_0520: 1993912295802728957 / hashiRdesign_ri: 1806285516976844968 / kanna_design2: 2092024906640736397 / minaWeb0728: 1969674406512488848 / sakuao_Dz: 2017804153142317280 / nocodestyle: 1913725219254280453 / erika_webdesign: 1748919308800102664
enoyann: 1921707391152009489, 1922598261485174853 / Frontend_Prince: 2085706733616312340 / tobiframe: 2037733918946779353 / SammyLandix4o: 2107844134346375598 / JunTakeda11: 2022415484361281857 / ryouma_ad: 1987477768775336349 / akane_furuno: 1908742967646707820 / yuki_web0322: 1868113753767887061 / MakeShop_furuya: 2030773053119189224 / rinko3_17: 1801561647279898735 / promo_one_2025: 2110151643283194321 / official74049: 1938066506069512219 / Design_to2: 1809699995609911360 / natsu_aiaiai: 2106512126357713166 / signalz_jp: 2110602186795126905 / anytimeAndante: 2113042651075518822 / IA_kubota: 2108674806912868675 / ryo_mktg: 2106671834108404119 / williamdtc2y: 2107828902894751899 / xNATSUGONx: 1988219915439141304

---

## 追記 2026-11-02（X公開検索、2026-10-25以降の投稿 25件）

**BtoBのリード獲得**
- 広告から来た人にいきなり相談を求めない。依頼前に専門性・実績を確かめたい人がいる（[@ntcreation_web](https://x.com/ntcreation_web/status/2116363781366276422)）。すべてのコンテンツを「book a demo」で締めるのは早すぎる（[@pranavpiyush](https://x.com/pranavpiyush/status/2116274051324821812)）。「比べている人」に答える記事が問い合わせにつながった（[@HolyTech_Inc](https://x.com/HolyTech_Inc/status/2116371597745614876)、記事への誘導投稿で自己申告）。
- フォーム送信後の体験：「追って連絡します」ではなく、いつ・誰から返事が来るか、予約したい人の方法を書き、確認メールも同じ約束を守る（[@OpenAIGPT5](https://x.com/OpenAIGPT5/status/2116811218694586824)）。デモ依頼の直後にその人のタイムゾーンで予約枠を出す（[@clozqcom](https://x.com/clozqcom/status/2115067677853290669)、予約ツール事業者）。
- 項目数は意見が割れる：名前とメールだけに絞り詳細は後で聞いたら離脱が減った（[@daisuke_hiraoka](https://x.com/daisuke_hiraoka/status/2115005636505391306)）一方、予約フォーム前に予算の質問を1つ足したら見込みの薄い商談が64%減った（[@nadolconverts](https://x.com/nadolconverts/status/2116636481821556926)、自己申告）。「今日予約した理由は？」の自由記述1つで動機が分かる（[@odedra_tarun](https://x.com/odedra_tarun/status/2116357124590903740)）。→ 質を絞る質問は1問まで、で統合。

**EFO（確認・完了画面、スマホ入力）**
- 確認画面は送信直前にもう一度迷いが出る場所。入力内容以外の1行は迷う人への答えとして読まれる。「修正する」で入力値を残す（[@okada_drm](https://x.com/okada_drm/status/2116002173087834597), [同](https://x.com/okada_drm/status/2116124471300166096), [同](https://x.com/okada_drm/status/2115941781825331654)）。送信完了画面を初めてちゃんと見た、という制作者の声（[@tanaka8shouten](https://x.com/tanaka8shouten/status/2114688996085313882)）。
- 電話番号欄で数字キーボードが出ない、メールで@が打ちにくい（[@aiteamos_jp](https://x.com/aiteamos_jp/status/2115753008491544839)）。空のまま送信してエラーの場所が分かるか試す（[@yuitech_ai](https://x.com/yuitech_ai/status/2115707708842127627)）。半角カタカナ強制の項目に利用者が苦情（[@annnnnnnnnnnnna](https://x.com/annnnnnnnnnnnna/status/2114612494140596598)）。

**アクセシビリティ**
- モーダルの閉じるボタンがTabでフォーカスされ、Enterで閉じられるか（[@yama_plugins](https://x.com/yama_plugins/status/2114901105419379058)）。tabindexは0と-1だけ（[@FE_Tips_labo](https://x.com/FE_Tips_labo/status/2115079769842925817)）。
- AIが「Button」という名前のボタンを出し、スクリーンリーダー利用者には何のボタンか分からない（[@releu1](https://x.com/releu1/status/2116596504785744071)）。低コントラスト・ラベルのない入力欄・壊れたキーボード操作（[@designwthmuanya](https://x.com/designwthmuanya/status/2115629000605282669)）。

**AIっぽさ**
- 名前を伏せて判定すると、記号（紫グラデ等）を消しても「AIっぽい」ままだった（[@yutafuru](https://x.com/yutafuru/status/2114322499982725545)）→ 背骨1「判断の欠如」を補強。
- unslopは直す前に方向を見せて止まり、良い画面への直しは2〜3個にとどめる（[@s_kashiwakura](https://x.com/s_kashiwakura/status/2116483642583368148)）。主観的な批評（「もっとすっきり」）だけでUIを反復すると、角丸の調整やコントラストを薄くする堂々巡りになる（[@Kizuno18](https://x.com/Kizuno18/status/2114283893679411320)）。
- 「Frontend Designっぽさ」が新しいAIっぽさになる懸念は今回も再掲（[@tkglabs](https://x.com/tkglabs/status/2116509753333674316)）。スキル紹介・宣伝投稿（MotionSites、Hallmark、Impeccable）は多数あったが効果は未検証のため不採用。

**LP/CVR（既存ルールの再確認のみ）**
- 広告と見出しをできれば一語一句合わせる（[@JustKindling](https://x.com/JustKindling/status/2116834860081762485)）。最大の反論をFVで答える、価格の前に価格の文脈を見せる（[@HaruWealth](https://x.com/HaruWealth/status/2116148702834565543)）。700件の監査で取りこぼしの8割が1画面目（[@binatecagency](https://x.com/binatecagency/status/2114648089705554367)、代理店の自己申告）。

---

## 追記 2026-11-05（X公開検索、2026-11-02以降の投稿 約30件を採用・参照）

**AIっぽさ**
- 「AIっぽさを避ける工夫」そのものが次の年のAIっぽさになる、というQiita記事（Impeccableを読み解き4通り比較）が拡散。紫グラデ→クリーム→太い黒枠という流れ（[@koder_dev](https://x.com/koder_dev/status/2117557900118012105), [@nekoruri](https://x.com/nekoruri/status/2117904029351383496)）。Hallmark等の除去スキルが広まれば「Hallmarkっぽい」が新しい型になる懸念（[@takeda_wataru](https://x.com/takeda_wataru/status/2117536445854519680), [@mogugu8888](https://x.com/mogugu8888/status/2117651586831036820)）。Photoshopっぽさを避ける流行と同じ構図（[@gladdesign](https://x.com/gladdesign/status/2117078475941294454)）。かつての「ブートストラップっぽい」と同じ感覚（[@koudenpa](https://x.com/koudenpa/status/2117528897457983880)）。
- Next.jsの既定フォント（Geist）がバイブコーディングLPの定番書体になりつつある（[@Rubyto](https://x.com/Rubyto/status/2117902338992251391)）。
- 見出しごとの小さなeyebrow、見出しの一語だけ色違い、紫グラデのヒーロー（[@xtools262600](https://x.com/xtools262600/status/2117524934633140318)、ツール紹介）。紫グラデ・角丸カード・機能アイコン3つ（[@BlackShibaShop](https://x.com/BlackShibaShop/status/2117415322495881236)）。
- 実在のデザインを先に作り、エージェントはそれに合わせて組む（[@AyCodeAI](https://x.com/AyCodeAI/status/2117304662860963870)、自社宣伝寄り）。方向性を具体的に伝える（[@kichijojiSINGI](https://x.com/kichijojiSINGI/status/2117887936326943031)）。「いい感じのメニュー」ではなく部品名で指示する（[@shun_nakaoka](https://x.com/shun_nakaoka/status/2118108530377122001)、教材宣伝）。
- unslopの作者自身が、日本語だと採点が思ったほど上がらないと書いていた（[@AIBizNavigator](https://x.com/AIBizNavigator/status/2117587613905293513)）→ 英語圏の除去スキルは和文組版に効きにくい可能性。和文行は人の目で直す前提を維持。
- unslopのチェックで26項目落ち、9回に分けて直して監査リストで再確認（[@themuscleai](https://x.com/themuscleai/status/2117315680211263874)、自己申告）。
- 宣伝・セミナー感想（AI社員SUMMIT関連の複数投稿、hallmark/impeccableのスター数紹介）は効果未検証のため不採用。

**BtoBのリード獲得**
- 問い合わせ前にサイトで見る1位は料金、「価格や費用の目安がわかる」を期待（HubSpot Japan調査の紹介、[@goen_marketer](https://x.com/goen_marketer/status/2117768806210924594), [同](https://x.com/goen_marketer/status/2117829202020110530)）。前回の「価格の前に価格の文脈」（@HaruWealth）と合わせて採用。
- BtoB 351サイトの72%で問い合わせ後の返信目安・流れが確認できず（アスレバ調査、[@logi_today](https://x.com/logi_today/status/2117857306130210931)。調査元はAI商談の事業者なので割り引く）。送信ボタンの手前に「送信後、2営業日以内にメールでご連絡します」（[@samudai_oza](https://x.com/samudai_oza/status/2117052370169602385)）。→ 完了画面だけでなく送信前にも書く。
- 製薬製造のBtoBで、見た目の良いマルチステップフォームのLPより、文章の多い素朴なページ＋短いフォームが勝った。見出しを「売っているものそのもの」に変えたらCVR 6.35%→12.31%（[@CiaranKeady_](https://x.com/CiaranKeady_/status/2117904953796706738)、自己申告）。
- CPLは指標として不十分、商談化まで見る（[@neil_992](https://x.com/neil_992/status/2117225220054356252)）。商談化率は獲得から何日経った分で評価するか営業とそろえる（[@kz_nakagawa](https://x.com/kz_nakagawa/status/2117814107512463735)）。
- タクシー広告で問い合わせが増えなかった。ターゲットは正しかったが「その人の1日」を見ていなかった（[@astrolabinc](https://x.com/astrolabinc/status/2117829193119768639)、1件のため候補止まり）。

**アクセシビリティ**
- Lighthouse 100でもスクリーンリーダーで使えるとは限らない。フォーカス順と状態の読み上げで人もエージェントも迷う（[@dunnohten](https://x.com/dunnohten/status/2117252576462655690)）。操作完了がスクリーンリーダーに通知されない例（[@captechsolution](https://x.com/captechsolution/status/2117251860449137045)）。決済などの主要導線をキーボード・スクリーンリーダーでテストに入れる（[@does_qa](https://x.com/does_qa/status/2118025727253549465)）。ラベルのないボタンはエージェントにも見えない（[@arturlinnikm](https://x.com/arturlinnikm/status/2117272661545902081), [@KeyoAPI](https://x.com/KeyoAPI/status/2117226846198866237)）。カスタム部品はNVDAで試す（[@sahildarz](https://x.com/sahildarz/status/2117538868602011824)）。

**ヒアリング**
- 「悩みは何ですか」ではなく「今は何点？一番の悩みは？それが解決したら何点？」と聞き、点数の理由と理想を語る言葉を見出しに使う（[@sunchysan](https://x.com/sunchysan/status/2117490203631788063)、1件のため候補止まり）。

**LP/CVR（既存ルールの再確認）**
- 広告の約束とLP見出しのズレ（[@LeoDalaz](https://x.com/LeoDalaz/status/2117271917010817435)）。5秒テスト・CTA数・フォーム項目を1つ削る（[@CloudPlaySol](https://x.com/CloudPlaySol/status/2117618850674196563)）。モバイル6秒の表示で多くがフォーム前に離脱（[@deloodin](https://x.com/deloodin/status/2117892674829132275)）。

---

## 追記 2026-11-09（X公開検索、2026-11-05以降の投稿 約35件を採用・参照）

**AIっぽさと直し方**
- 「LPをAI slopに見せない方法は？」という質問（[@callmidavid](https://x.com/callmidavid/status/2119040670933684360)、いいね526・返信107）への返信で多かったのは、形容詞でなく制約を渡すこと：書体1ペア・3色・実在の参考サイト、グラデと絵文字アイコン禁止、スクショを撮って自己批評させてから次へ（[@cbatinberk](https://x.com/cbatinberk/status/2119369222757265623)）、参考2〜3サイト・書体1つ・アクセント1色（[@iamdeepoo](https://x.com/iamdeepoo/status/2119322175471849910)）、「少なく頼む」入れ子カード禁止など（[@NixonPerinchery](https://x.com/NixonPerinchery/status/2119316771224293504)）、ムードボード（[@OdeyemiKevin](https://x.com/OdeyemiKevin/status/2119502811322818650)）、型の尺度・余白リズム・実際の原稿（[@tweaklify](https://x.com/tweaklify/status/2119364789675950366)、自社ツール宣伝）、書体と余白がいちばん効く（[@devfaizanali](https://x.com/devfaizanali/status/2119372760870965260)）、UI以外（車のメーター）も書体の参考にした（[@JakobyMorore](https://x.com/JakobyMorore/status/2119311105700876660)）。
- 先にプロトタイプ（Figma的なモック）を作らせ、その後で実装（[@NwidagKingsley](https://x.com/NwidagKingsley/status/2119353309643378880)）、Figma Makeでモック→Claudeに正確に再現させる（[@ogcodes_](https://x.com/ogcodes_/status/2119325116899234011)）。研修では「元となる資料デザイン」を渡すよう教えている（[@IUTytmr500](https://x.com/IUTytmr500/status/2118861958481064296)）。
- 反対意見：デザインスキルはノイズ、好きなサイトを指して設計システムを作らせ、プロンプトを盛りすぎるな（[@AAjulibe](https://x.com/AAjulibe/status/2119503565039206722)、1件）。
- AIが生成しがちな抽象的なキャッチ（「食卓に、秋のよろこびを。」）が新しい画像モデルでは減った（[@revolvtech](https://x.com/revolvtech/status/2118972818486383052)、ツール開発者）。"Supercharge your workflow with our seamless AI-driven ecosystem" は誰も話さない言葉（[@Jackson__Price](https://x.com/Jackson__Price/status/2119503766026166542)）。
- 定番の型の再確認：紫グラデ・機能カード3枚・「Get Started」・Inter（[@systratools](https://x.com/systratools/status/2118380439173837141)）、どのボタンも光ると重要なものが分からない（[@AnuragKanoria11](https://x.com/AnuragKanoria11/status/2118662460333056302)、宣伝）。紫グラデやキラキラ禁止ルールで作り直した（[@kurabelab](https://x.com/kurabelab/status/2119359198127612164)）。
- AIデザインの問題は品質より「AIだ」が先に伝わり訴求が入らないこと、コテコテの装飾と情報過多（[@PONZ100KG](https://x.com/PONZ100KG/status/2119064325952569602)）。AIっぽさもいずれ一つの様式として扱われる（[@kato_twr](https://x.com/kato_twr/status/2119368546644091348)）。
- Codexでslopを剥がす際、ブランドやデザインシステムを殺さない柔軟な制約にする（[@codex_lab_](https://x.com/codex_lab_/status/2119117120554557668)）。
- 宣伝（教材・ツール・イベント告知）は不採用。

**コントラスト・アクセシビリティ**
- 監査した小規模事業サイトの54%がコントラスト不合格。白地の薄いグレーで電話番号・営業時間・価格が書かれている（[@mkmccarty3](https://x.com/mkmccarty3/status/2118731704969863253)、監査者の自己申告）。料金ページで「free」が読めない（[@Overlap_AI2](https://x.com/Overlap_AI2/status/2118409829832147256)）。購入ボタンと背景の色あてゲーム（[@DuckmarkEC](https://x.com/DuckmarkEC/status/2119005197062320302)）。
- カード番号欄がスクリーンリーダーで「edit, blank」×4、labelがない（[@accessibleso](https://x.com/accessibleso/status/2118373078111846646)、サービス宣伝寄り）。生成UIは初回でスクリーンリーダーに通らないことが多い（[@ferlogs](https://x.com/ferlogs/status/2119204122742358252)）。自動チェックは出発点、キーボードと読み上げで静的ルールが見逃す問題を拾う（[@37off909](https://x.com/37off909/status/2118694838761840901)）。ECの決済が視覚障害者で成功率0%→WCAGに沿った再設計で100%（[@ajsejournal](https://x.com/ajsejournal/status/2118617147933151660)、論文紹介）。

**BtoB・EFO・計測**
- BtoBフォームは、営業に渡した後の使いやすさと離脱の兼ね合いを先に決めてから項目を組む（[@mo_mktg](https://x.com/mo_mktg/status/2118473549904253409)）。「住所、名前、連絡先」をとりあえず必須にするのはやめよう（[@no_fox_here](https://x.com/no_fox_here/status/2118629169131336146)）。
- 資料請求CPAは24%悪化、申込CPAは58%改善。途中の数字だけ見ると失敗に見える（[@Yoggy1123](https://x.com/Yoggy1123/status/2118238449048436950)、代理店の自己申告）。B2Bの成果シグナルはフォーム開始でなく質の高いリード、広告見出しとLP見出しを一語一句合わせる（[@theadgoose](https://x.com/theadgoose/status/2118357523010933162)）。
- 美容医療ではダウンタイムの不安、アフターケア体制をLPで見せる（[@medical_ad_lab](https://x.com/medical_ad_lab/status/2118506058025177353)、既存の「ペルソナ×心理的ハードル」の再確認）。
- 申し込みが少ないとき、見られていないのか・途中離脱か・申込画面か段階を分ける（[@aiteamos_jp](https://x.com/aiteamos_jp/status/2119014499218776248), [@shinya_horoiwa](https://x.com/shinya_horoiwa/status/2118871062729633842)）。
- ABテストで勝ったボタン文言をAI診断が「変えたほうがいい」と言った（[@microcopy_org](https://x.com/microcopy_org/status/2118645063735521544)）→ AIの監査結果より実測を優先。
- X広告のリード獲得広告（フォームがX内で完結）が全広告主に開放（[@webroni_news](https://x.com/webroni_news/status/2118240668502122576)）。デザインのルールではないので記録のみ。

**情報設計・ヒアリング**
- ワイヤーの情報設計の理由を理解せず「私のセンス」で崩すデザイナーへの不満（[@asairo_m](https://x.com/asairo_m/status/2119426975567913047)）。マニュアル理解→ユーザーヒアリング→情報設計→プロトタイプ→ビジュアル→ガイドライン化の流れ（[@seikei_kin](https://x.com/seikei_kin/status/2118502550911770890)、Aitria Designersの記事紹介）。既存のStep順の再確認。


---

## 追記 2026-11-12（X公開検索、2026-11-09以降の投稿 約30件を採用・参照）

**AIっぽさと直し方**
- 「vibe codedのLPは5秒で分かる」系の列挙：紫グラデ、見出しの一語だけ色違い、「✨ New」ピル、Fast/Secure/Simpleのアイコンカード3枚、スクロールで全部フェードアップ（[@reshax0](https://x.com/reshax0/status/2119783865296544068)）。全行中央寄せ、何が始まるか分からない「Get started」（[@nurnabidesigner](https://x.com/nurnabidesigner/status/2119729679968137244)）。光る玉・絵文字つきガラスカード6枚・誰か分からない推薦文（[@devaxsha](https://x.com/devaxsha/status/2120226380378239331)、自作スキルの宣伝）。「Build faster with AI」（[@_vmlops](https://x.com/_vmlops/status/2120453570122371303)）。既存の表でほぼカバー。スクロールのフェードアップは1件のため候補止まり。
- 最近のAIっぽい強調として「筆でざっと塗ったみたいな強調」（[@nagasaki_ponz](https://x.com/nagasaki_ponz/status/2119696002940883428)。同文の投稿 [@UGCoreCcrew](https://x.com/UGCoreCcrew/status/2120622639828046040) があるが同一文面なので1件扱い）。候補止まり。
- Claudeっぽい・Codexっぽいまで分かる、昔の「ホームページビルダーで作ったページ」と同じ感覚（[@takkwebw](https://x.com/takkwebw/status/2120489473360429348)）。曖昧な指示だとDribbble/Awwwards調の「学生の課題」になる（[@PaulyEulerA](https://x.com/PaulyEulerA/status/2120581609007263970)）。研修では元となる資料デザインを渡す（[@TKutschke](https://x.com/TKutschke/status/2120596614809326033)）、デザイン言語を伝え構造化して生成（[@ema_lounge_ai](https://x.com/ema_lounge_ai/status/2120278234587861108)）→既存Step 5の再確認。
- 反対方向の注意：「AIっぽい」という理由で修正指示が入り、AIっぽさは消えたが品質が落ちた（[@FClBrIAt71](https://x.com/FClBrIAt71/status/2120195961909919935)、パワポの例）。囲みをなくせば見やすいわけではない、デザインと視認性を天秤にかけないで（[@WLD_TRUNK](https://x.com/WLD_TRUNK/status/2120604145359241694)）。色とカスタムフォントに凝った案より情報設計を優先した案のほうが売れる（[@kuroruri](https://x.com/kuroruri/status/2120396977129263498)）。→ 直す基準は読みやすさとCV、として採用。
- Anthropicのデザイン指示書が同じ角丸カードの並べすぎや大文字の飾りラベルを定番として挙げている（[@yabi_labs](https://x.com/yabi_labs/status/2119726186771492957)）→既存の表の再確認。
- ルールベースでAIっぽさを検査する無料ツール「impeccable」を試した（[@hayato_ai_help](https://x.com/hayato_ai_help/status/2119993572602855723)）。1件、記録のみ。
- 宣伝（$49リデザイン、教材note等）は不採用。

**BtoBのリード獲得**
- 2027年にはBtoB広告はトップページに送らず、買い手の種類ごとに書かれたページに着地させる（[@maestrotimk](https://x.com/maestrotimk/status/2119882801671500257)、いいね24・ブックマーク26）。$40K/月の検索広告が全部トップページに着地している例で「セグメント別LP」か「商談に最適化する計測の修正」か、の問い（[@RobertJacubs](https://x.com/RobertJacubs/status/2119943143055561147)）。返信の多くは計測が先：フォーム送信に最適化したままだとLPを良くしても間違ったCVが増えるだけ（[@Lmin0711](https://x.com/Lmin0711/status/2119943636356075954)）、良い商談の定義を先に（[@acecreamu](https://x.com/acecreamu/status/2120176335092089024)）、計測を直してから最初のLPのセグメントを選ぶ（[@DmitryBBLV](https://x.com/DmitryBBLV/status/2120235785811038281)）。
- 業種を1つに絞ってLPをその相手だけに語らせる（[@foundrceo](https://x.com/foundrceo/status/2120425856506212488)）。見出しを広告の切り口と一語一句合わせる（[@Hsenju](https://x.com/Hsenju/status/2120502156017225799)、自社ツール宣伝あり）。広告の切り口ごとにサイトの文面を変える（[@brennandunn](https://x.com/i/status/2120155862329147749)、自社ツール宣伝）。
- 高額BtoBは初回訪問で決めない（[@Elsalearns](https://x.com/Elsalearns/status/2119816280765313476)）→既存の「手前の一歩」の再確認。
- 「AI搭載」「オールインワン」「パイプライン10倍」「数千チームが信頼」はどのBtoB SaaSのLPにもある（[@nocode_guy](https://x.com/nocode_guy/status/2120615045423931661)）。AI系はどのLPも同じに聞こえる（[@danifromik](https://x.com/danifromik/status/2119974758972563871)）。→ 常套句の行にBtoBの例を追加。
- 営業の返信が3時間後ならリードは失われる（[@RaphaMassagardi](https://x.com/RaphaMassagardi/status/2119880353410146474)）。デザインのルールではないので記録のみ。

**アクセシビリティ**
- 画像のalt、フォームのlabel、コントラスト、キーボードだけで通れるか、が最初の確認（[@LinnetStudio](https://x.com/LinnetStudio/status/2119890026763067645)、[@weboxcel](https://x.com/weboxcel/status/2120260363534876686)、[@TGG_Plano](https://x.com/TGG_Plano/status/2120086329098690918)）。問い合わせフォームをキーボードだけでTabで通す、写真はaltを付けるか装飾と明示する（[@equalworld_ai](https://x.com/equalworld_ai/status/2120611683328475410)）。375px・44pxタップ・alt・コントラスト・キーボード・フォームエラー（[@mdjunaidap](https://x.com/mdjunaidap/status/2120388552399987138)）。
- AIが書いたaltやメタ情報は見落とされやすく、人の確認が必要（[@AlDev0](https://x.com/AlDev0/status/2119821433580728656)、[@SayyidaSobiyyah](https://x.com/SayyidaSobiyyah/status/2119827352926789971)）。
- 登録フォームで必須項目を空のまま送信し、フォーカスがどこへ行くか確認する。スクリーンリーダー利用者に、ヒントなしでエラーを直して登録を終えられるか試してもらう（[@nirjharhubay](https://x.com/nirjharhubay/status/2120320262289993780)）。

**LP/CVR・計測**
- 「LP改善で5倍」は、何が増えたか・比較期間・元の数字を見る（[@Wassan_Wa3](https://x.com/Wassan_Wa3/status/2119626785621209463)）→既存の「数値は自己申告」の再確認。
- AIで改善案を出すと「もっともらしい」が混ざる、LPレビューでは「どこが迷わせるか」を先に書く（[@L_analysis](https://x.com/L_analysis/status/2120199319202791820)）。前回の @microcopy_org（ABテストの勝ち文言をAI診断が否定）と合わせて、AIの監査結果は仮説として扱うルールに採用。
- 広告→LP到達→フォーム到達→送信のどこで落ちたかを分ける（[@nabenabe8320481](https://x.com/nabenabe8320481/status/2120043351030510043)、[@noujirukun_lab](https://x.com/noujirukun_lab/status/2119622583167717383)）→既存の再確認。最初から個人情報を聞きすぎる（[@beku_AI](https://x.com/beku_AI/status/2119596583062757379)）→既存の再確認。

**ヒアリング・情報設計**
- 最初のヒアリングで7割決まる、残りは媒体そのものの知識（[@MasaDirector](https://x.com/MasaDirector/status/2120085554884645109)）。目立たせたいなら全部を目立たせない（[@discotech_manij](https://x.com/discotech_manij/status/2120146740859056405)、制作実績の紹介）→既存の再確認。

## 追記 2026-11-14（X公開検索、2026-11-12以降の投稿 約25件を採用・参照）

**AIでの作り方・AIっぽさ**
- 「もっと良く」ではなく「セグメントコントロール、下に固定のシート、スケルトンローダー」のように部品名で指示すると製品になる（[@moski____](https://x.com/moski____/status/2121242058027380822)）。AIっぽくしたくないが、参考になる例が少なく、欲しいものを言葉にできるほど知識がない（[@alvi_lai](https://x.com/alvi_lai/status/2120537263587074443)）。vibe codingのデザインではUIと操作の状態が見落とされがちで、エージェントに暗黙・明示の状態を洗い出させると分かりやすくなる（[@maxschen29](https://x.com/maxschen29/status/2121379095737176445)）。→ Step 5の2に追記。
- 8pxの倍数ルールが無視されてAI感が出る（[@VoidLoire](https://x.com/VoidLoire/status/2120441474001301629)）→ 既存の余白スケールの再確認。
- センター配置はAIっぽいと言われるが見やすく、AI感に気づかなかった（[@kenkenpa_3m](https://x.com/kenkenpa_3m/status/2121069649609773566)）。「AIっぽい」で修正指示が入り品質が落ちる（[@Freddywolf68](https://x.com/Freddywolf68/status/2120950211120181614)）→ 前回追加の「直す基準は読みやすさとCV」の再確認。
- 1回の指示で案が5つ出る時代、どこを直すかは人の目、「違和感に気づく力」で差がつく（[@yakumo](https://x.com/yakumo/status/2121088923833364633)）→ 既存のStep 5の5。
- AI製POPを見慣れて安心感を覚え始めている、見慣れで選ばれることもありそう（[@y_hiranai](https://x.com/y_hiranai/status/2121257576977559992)）。1件、記録のみ。
- 紫グラデ、「Revolutionize your workflow ✨」、絵文字つき機能カード3枚、ロゴのない「Trusted by 10,000+ teams」、フッターの© 2023（[@Sambhav06__](https://x.com/Sambhav06__/status/2120889359855690022)）。紫グラデ＋「Build faster with AI」（[@_vmlops](https://x.com/_vmlops/status/2120453570122371303)、前回分と同じ）。
- 宣伝（unslopスキル、Web技法図鑑、25項目監査プロンプト、Kombai等）は不採用。

**LP/CVR・CTA・計測**
- 本物の推薦文・レビューを使う（[@Noah_uiux](https://x.com/Noah_uiux/status/2121151405218046068)、「動画は10倍」は根拠なしのため不採用）。→ 前回の @devaxsha（誰か分からない推薦文）・@nocode_guy（「数千チームが信頼」）と合わせ、社会的証明の行に追記。
- ボタンが明確でも、押した後の約束があいまいなことがある。クリック後に何が起きるかを説明する（[@Mr_Indie_Hacker](https://x.com/Mr_Indie_Hacker/status/2121186051880276441)、記事）。あいまいな「Submit」ボタン、エラー表示が遅い、進捗表示がない（[@OptivSoft](https://x.com/OptivSoft/status/2120886839192031478)、制作会社の宣伝含む）。→ CTAのマイクロコピー行に追記。
- PCとモバイルではCVRが2倍以上違うことも珍しくなく、全体平均では分からない（[@signalz_jp](https://x.com/signalz_jp/status/2120743544692576369)）。BtoBの買い手も立ったままスマホで2分しかないことがある、やりたいことを上に（[@charles_haggas](https://x.com/charles_haggas/status/2120554867726877145)）。→ 計測行に追記。
- フォームの入力項目が増えていてCVRが急に下がった（[@megumiya_ooura](https://x.com/megumiya_ooura/status/2120774070266376585)）。項目7→3で25〜40%増（[@OnePointBusine1](https://x.com/OnePointBusine1/status/2120879335015960752)、数値は自己申告・宣伝）→ 既存の再確認。
- 広告とLPの訴求の一貫性は品質スコアにも関わる（[@minoru_ads](https://x.com/minoru_ads/status/2120538747603386430)）→ 既存のメッセージマッチ。
- 1日単位のCVRはぶれる。施策前後だけでなく変更しなかった群と比べる（[@ad_taiga](https://x.com/ad_taiga/status/2121370020823683247)）。1件、記録のみ。
- 「誰向けか」を先に書くと合わない人は離脱し合う人のCVRが上がる（[@rmrar81383427](https://x.com/rmrar81383427/status/2120818893002534922)）→ 既存のFV 5〜7秒テスト。
- LPは選ばれる瞬間をつくるが、選ばれる理由はLPだけではつくれない（[@YOKKO_fuefuki](https://x.com/YOKKO_fuefuki/status/2121031598753894606)）。記録のみ。

**BtoB**
- 「BtoB SaaSの営業VP向け」と書いたLPは誰向けにも読める。返信する理由を軸にしたLPは自分向けに読める（[@shikalova_cro](https://x.com/shikalova_cro/status/2121234490198786448)）→ 前回追加の買い手別ページの再確認。
- AIエージェントはLPではなくドキュメント・料金・レビューを読む（[@timjcarden](https://x.com/timjcarden/status/2120864464186851706)）→ 既存の料金の目安を出す、の補強。
- 安いリードの数ではなく商談1件あたりの費用を見る（[@radio213](https://x.com/radio213/status/2121228134473474150)）、フォーム送信後の追客が遅いと獲得費が無駄になる（[@FinleySkynner](https://x.com/FinleySkynner/status/2121336799641706565)）→ 既存の計測行の再確認。

**アクセシビリティ**
- 自前の部品を持ち込めると、キーボード操作・フォーカス管理・読み上げラベルを生成のたびに作り直さず、デザインシステム側に保てる（[@AscaiDevLabs](https://x.com/AscaiDevLabs/status/2121283570933301739)）。1件のため候補止まり。
- トップ100万サイトの95.9%にアクセシビリティのエラー（[@yakku_design](https://x.com/yakku_design/status/2120876132430205434)、WebAIM Millionの引用と思われるが投稿内に出典なし）。記録のみ。

## 追記 2026-11-15（X公開検索、2026-11-14以降の投稿 約20件を採用・参照）

**AIっぽさ・新しい定番**
- AIっぽさは「いちばんありがちな見た目」から来る：くすんだベージュや土の色、セリフ体、広い余白。作らせる前に似た分野の実物を集めて数えさせ、その根拠つきで案を出させている（[@y_fujisaki](https://x.com/y_fujisaki/status/2121441741492347130)）。→ SKILL.md冒頭の「新しいAIっぽさ」の例と、実在サイトを根拠に方向を決める一文に採用。
- vibe coderの誰もがブルータリズムUIを使っている（[@Piyush_NextGen](https://x.com/Piyush_NextGen/status/2121635150119555446)）。Claudeのデザイン言語がそのまま署名のように見える（[@cultwrlds](https://x.com/cultwrlds/status/2121744988434522153)）。→ 同上（新しい定番の例）。
- 他のvibe codedアプリと同じに見えた。ムードボード、動く水の背景、フィルムグレイン、読みやすい書体1つ＋個性のある書体1つで直した（[@ceciliakdesign](https://x.com/ceciliakdesign/status/2121748230044323854)）→ 既存の書体1ペア・案件固有のディテールの再確認。
- 客の好きなLP3つから配色と余白だけ抜き出させる（[@kobayashiyuto10](https://x.com/kobayashiyuto10/status/2121746002252267591)）→ 既存の「参考はルールだけ抽出」。
- vibe codedサイトは文字が多く、テキストのカードやチェックリストばかりでビジュアルがほとんどない（[@_Garg_Sarthak](https://x.com/_Garg_Sarthak/status/2121533093081436552)）。1件、既存の「実物のないヒーロー」行の補強候補。
- UIが似るのは既定のプロンプトが同じだから。1人のユーザー・1つの痛み・1つの画面を飛ばしている（[@_pash](https://x.com/_pash/status/2121565662900584496)）→ 背骨の「判断の欠如」の再確認。
- AIデザインが引き算を覚えてきた、ワイヤーが整っていれば一定の成果は出そう（[@maitake_web](https://x.com/maitake_web/status/2121424312968388932)）。AI製同士でもデザイン知識を介入させると情報の優先順位と視線誘導が変わる（[@mabuwo](https://x.com/mabuwo/status/2121481568195907782)）→ 既存の情報設計→ワイヤー優先の再確認。
- 宣伝（Hallmark 65項目のslopチェック、Web制作×ChatGPTキット、LP採点ツール等）は不採用。

**LP/CVR・計測**
- 広告を変えていなくても配信された相手が同じとは限らない。LPだけ直してCVRが上がっても前後比較だけでは理由は決まらない（[@nt773_marketlab](https://x.com/nt773_marketlab/status/2121608628755202517)、記事）。前回記録した @ad_taiga（変えなかった群と比べる）と合わせて2件 → Step 8に採用。
- LP改善には順番がある、全部作り直すと何が効いたか分からない（[@nishimura_meta](https://x.com/nishimura_meta/status/2121709765902377183)）。作り直してもCVRが変わらないときはヒートマップでFV直後の離脱を見る（[@kkrei33](https://x.com/kkrei33/status/2121575372005474323)）→ 既存の「1つずつ改善」「FV 5〜7秒テスト」。
- CTR低→広告、CTR高でCVR低→LP（[@anuenueisland](https://x.com/anuenueisland/status/2121511182037295379)、[@getadplus](https://x.com/getadplus/status/2121731260653453516)）。デバイスで割る（[@LuxWell202601](https://x.com/LuxWell202601/status/2121438283922018569)、宣伝含む）→ 既存の計測行。
- 直すべきは機能ではなく、FVに「誰向けか」の一文がないこと（[@helloshiva0801](https://x.com/helloshiva0801/status/2121579473242063190)）。適合条件をFVに書き、合わない人を予約前にふるい落とす（[@Modulyth](https://x.com/Modulyth/status/2121562206240379219)）→ 既存のFVテスト・「おすすめしない人」。
- ボタン色の0.2%改善より、まずオファー（[@AlwaysPunith_28](https://x.com/AlwaysPunith_28/status/2121453196446978223)）→ 背骨3の再確認。
- 売る側が伝えたい価値と客が払った理由は一致しない、購入者の言葉を見る（[@happyworkmama](https://x.com/happyworkmama/status/2121536364999033326)）→ 既存のヒアリング「お客様がよく使う言葉」。
- 記事LPを手前にはさむ（[@hiroki_muraoka](https://x.com/hiroki_muraoka/status/2121441742939472017)、自社コラムの宣伝）。1件、記録のみ。

**BtoB**
- 「best marketing agency」で1クリック9ドル払っても、LPの見出しが検索語を言っていない（[@ropewrites](https://x.com/ropewrites/status/2121714900238025002)）。広告の着地はLP（1オファー1役割）とサイトを分ける（[@digital_mkt_nj](https://x.com/digital_mkt_nj/status/2121432091065827554)、宣伝含む）→ 既存のメッセージマッチ・買い手別ページ。

**アプリ画面・状態**
- 待ち時間ごとに、何も出さない／スピナー／スケルトン／進捗／楽観的更新／生成中の逐次表示のどれが合うかを判断させるプロンプト（[@Kubai087](https://x.com/Kubai087/status/2121449497171841362)）。1件、記録のみ。

**アクセシビリティ**
- 今回の検索では実務的な新しい投稿は見つからず（日本語の「アクセシビリティ」「資料請求」検索は宣伝・個人の申込報告がほとんど）。

## 追記 2026-11-16（X公開検索、2026-11-15以降の投稿 約20件を採用・参照）

**フォームの到達確認（EFO・BtoB）**
- サイト公開前に問い合わせフォームから実際に1件送る：①送信完了が出る ②自動返信が届く ③担当者の受信箱に届く。テストはスマホから、見当たらなければ迷惑メールも（[@FocusCoreWeb](https://x.com/FocusCoreWeb/status/2121756826626597029)）。
- フォームを置く前に、大量送信対策、自動返信と社内の通知先、入力内容の保存先・期間・閲覧者を確認。通知先が異動・退職者のままになっていないか定期的に見直す（[@youteacherasia](https://x.com/youteacherasia/status/2122110801146527924)）。
- 修正依頼のサイトで、フォームのメールが外部メールサービスに届かずサーバー内で止まっていた（[@Ryo_DS3](https://x.com/Ryo_DS3/status/2121770160075981060)）。
- サイトのフォームがいつから動いていなかったか分からない、というお詫び（[@donantanken](https://x.com/donantanken/status/2121941307291820313)）。→ 4件をまとめてStep 7の確認画面・完了画面の行に採用。
- リードの返信が1日以内でなければフォームは名簿集めで終わる（[@siftydeals](https://x.com/siftydeals/status/2121770202400473237)）→ 既存の「いつ・誰から連絡が来るか」の補強。

**ヒアリング**
- リニューアル後に「前のほうがよかった」と言われる。困りごとだけでなく、残したいもの（ページ・デザイン・機能）を最初に聞く（[@tommyitenginner](https://x.com/tommyitenginner/status/2121800361165951008)）。1件、次回以降に裏付けが出たら検討。
- ヒアリングのメモが、実は自分が作りたいものを後から言語化する材料になっていた（[@sho_kaito_0703](https://x.com/sho_kaito_0703/status/2121811191836115047)）→ 既存の「好みより困りごと」の再確認。
- デザインの目的を「おしゃれに」で終えず、成果を1つの行動（申込・問い合わせ・来店・資料請求）に置き換えてから形にする（[@Tokyo_C_H](https://x.com/Tokyo_C_H/status/2121936250374692916)）→ 既存のCVの定義。

**AIっぽさ**
- vibe codedのLPはどれも3語の断片で話す：「Ship faster. Stay focused. Own it.」（[@Astrodevil_](https://x.com/Astrodevil_/status/2122019302920556985)）。1件、常套句行の補強候補。
- デザインスキルを読ませる以外に良い解決が見つからないが、時間がたてばスキルのガイドライン自体もslopになる（[@PreciousBa82157](https://x.com/PreciousBa82157/status/2121988346411180197)）→ 冒頭の「除去スキルの出力も型になる」の再確認。
- AIっぽいかどうかより、顧客が知りたい情報を明瞭に、不要な情報を最小限に、誤解を招かない日本語で（[@joseph6souza](https://x.com/joseph6souza/status/2121879426464182361)）→ Step 6注意の「直す基準は読みやすさとCV」の再確認。
- AIっぽさはLPの部品ごと（FV・ボタン・料金表・FAQ）に直す（[@yutafuru](https://x.com/yutafuru/status/2121823204956057873)、記事への誘導）→ 既存の「範囲を絞って小さく反復」。
- 「AIのデザインがダサい」の正体は参照の不在（[@freedomofeco](https://x.com/freedomofeco/status/2121933339817119768)）→ 既存の「見本を見せる」。
- 宣伝（Google Stitch・Modulifyの紹介、プロンプト集、デザイン見本サイト）は不採用。

**LP/CVR**
- ABテストでCVRが上がっても、反響後の成約率が落ちていたら意味がない（[@ad_taiga](https://x.com/ad_taiga/status/2121943800545472625)）→ 既存の計測行（商談化・申込まで追う）。
- 動画で魅力を伝え済みの流入では記事LPより商品LPが勝った（[@minoru_ads](https://x.com/minoru_ads/status/2121784103708291539)、数値は自己申告）。1件、記録のみ。
- きれいなLPでも流入チャネルが違えば誰もCVしない、コピーより先にチャネルを直す（[@rcmisk](https://x.com/rcmisk/status/2122088627857473848)）→ 既存のメッセージマッチ・CTR/CVRの切り分け。

**アクセシビリティ**
- vibe codedのUIがほぼ必ず飛ばすのはroving focusとtypeahead（[@__Ashiq__](https://x.com/__Ashiq__/status/2121828021485355118)）。1件、記録のみ。

## 追記 2026-11-17（X公開検索、2026-11-16以降の投稿 約20件を採用・参照。裏付け確認のため一部は2026-11-10以降まで遡った）

**アクセシビリティ：色だけで意味を伝えない**（Step 4の状態色に追記）
- コントラストは機能。本文4.5:1、色だけで意味を示さない、グレーにグレーは読めない、実機を日光の下で確かめる（[@Michael04_06](https://x.com/Michael04_06/status/2122192943800889832)）
- 入力エラーの赤枠は赤が見えない人には意味がない。「メールアドレスに@がありません」と文で添える（[@HRWebKind](https://x.com/HRWebKind/status/2122248639762309176)）
- 問い合わせフォームで未入力の欄は、赤枠だけでなく横に文で「電話番号を入力してください」と書く（[@equalworld_ai](https://x.com/equalworld_ai/status/2120898241818750986)）
- 選択中のタブは色だけでなく下線や太字も付ける（[@yama_plugins](https://x.com/yama_plugins/status/2120679107810001395)）
- 畳んだ後の状態が色だけで運ばれている。小さいと黄とオレンジが見分けにくいので小さな記号を残す（[@phongdesigns](https://x.com/phongdesigns/status/2121147150042374237)）

**アクセシビリティ：ダークモード・テーマ切替のコントラスト**（Step 6のコントラスト行に追記）
- テーマ切替後も、ボタン・入力欄のコントラスト、透過背景のロゴ、暗いまま残りがちなOG画像を確認する（[@MilosNitiva](https://x.com/MilosNitiva/status/2122263637326766415)）
- ダークモードに甘い基準はない。文字4.5:1（大きい文字3:1）、枠・アイコン・フォーカスリング3:1。背景だけでなく一段明るい面の上の文字も測る（[@tiffrentamine](https://x.com/tiffrentamine/status/2122307306805223725)）
- 公開日のダークモードで、黒いPNGロゴが黒に近いヘッダーに載っていた（[@valeharex](https://x.com/valeharex/status/2121028544252031032)）
- 黒に近い背景のグレー文字は、白背景の薄いグレーと同じく不合格になりやすい（[@houssam_atiche](https://x.com/houssam_atiche/status/2120622945135374825)）
- ライト・ダーク共通のブランド色は3:1（ボタン・大きい文字）なら両方で通る範囲があるが、4.5:1（本文）を両方で満たす色はない（[@markRussellDev](https://x.com/markRussellDev/status/2120207360996294717)、計算は投稿者の主張）
- コントラストは前景と背景の組で決まる。ライト・ダークそれぞれで組を全部測る（[@kunalbairwa232](https://x.com/kunalbairwa232/status/2122358032902607341)、自作ツールの紹介を含むため割り引き）
- 小規模事業者サイト12,682件の71.5%で文字コントラストが低い（[@MoonTailStudio_](https://x.com/MoonTailStudio_/status/2122207255693299975)、出典の確認なし）、WebAIM Million 2026で上位100万ページの95.9%が基本チェック不合格（[@plegotech](https://x.com/plegotech/status/2122452787329904657)、孫引き）→ 既存のコントラスト行の再確認。数字は根拠として使わない

**CTA・フォーム（既存ルールの再確認）**
- 「Get Started」は何を始めるのか分からず押されない。得られるもの（「枠を予約する」など）を書く（[@reshax0](https://x.com/reshax0/status/2122322998673969379)）→ 既存のCTA文言・マイクロコピー行
- 「無料相談」を押したら入力15項目。相談するか決める前に会社名・役職・住所まで求めると面倒になる（[@datamkting](https://x.com/datamkting/status/2122125005932921109)）→ 既存のフォーム項目行
- CPA・CVRが改善しても、問い合わせへの返信が何時間後かを見る（[@datamkting](https://x.com/datamkting/status/2122449687752159551)）→ 既存の返信の目安・商談化まで追う計測。運用側の話
- 入力エラーは謝罪より「何が起きたか」「どう直すか」の2つ（[@ykobayashi_work](https://x.com/ykobayashi_work/status/2122295760826048665)）→ 既存の空送信テスト
- フォームの入力項目数で離脱を見る（[@joe_siteaf](https://x.com/joe_siteaf/status/2122178737232117855)）→ 既存。UTAGEの紹介（@yuiro_inc）は宣伝のため不採用

**AIっぽさ・制作の進め方（既存ルールの再確認）**
- 共有された「AI slop」の例のほとんどは、AIは頼まれた通りにしていて、公開前に誰も結果を見ていなかった（[@yyjhao](https://x.com/yyjhao/status/2122405576974176370)）→ 既存のStep 5の4（監査を別工程で）
- vibe codedアプリはスケールより先に状態（空・読込中・エラー・オフライン）で破綻する（[@i1xhi](https://x.com/i1xhi/status/2122382203820605602)）→ 既存の3状態。オフラインは1件、記録のみ
- LP制作はデザインより先に情報設計を固める方が強い（[@brent_orti67997](https://x.com/brent_orti67997/status/2122283850554347781)）→ 既存のStep 3
- 「AIは足し算は得意。きれいなんだけど、なんか違う」（[@KAOTAKEAGARU](https://x.com/KAOTAKEAGARU/status/2122473939826020434)）→ 既存の「足すより引く」
- 「デザイン案をもっと出して」が出たら、原因は技術ではなく意思決定の仕組み（[@Tsukasa13711003](https://x.com/Tsukasa13711003/status/2122261706508484970)、本文は途中まで）→ 既存のStep 8の判断軸。1件、記録のみ
- 初回ヒアリング前に、サイトとパンフレットだけで分かる範囲の事業の俯瞰図を描いておく（[@kajicon8](https://x.com/kajicon8/status/2122181638868070612)）→ 既存のStep 1「手元の資料を先に読む」
- 不採用：DesignBookmark・Canva AI・unslopovich・素材サイトの紹介（宣伝）、Fable 5.2で受注した話（宣伝・自己申告）

## 追記 2026-11-18（X公開検索、2026-11-16 23:00 UTC以降の投稿 約20件を採用・参照）

**情報設計（構成の順番と見た目の強弱）**
- 情報設計で順番を決めても、デザイン上の強弱が逆なら意図は伝わらない。構成の順序と視線の順序の両方が揃って機能する（[@frameby_z](https://x.com/frameby_z/status/2122679669225107614)）→ Step 3の3に追記
- LPのFVでは見た目の綺麗さ以上に視線の流れ（情報が入ってくる順番）を意識する。強みがどこか分からない・どこを読めばいいか迷う状態だと離脱する（[@___eridesign](https://x.com/___eridesign/status/2122645931145519235)、本文は途中まで）→ 同上
- 情報の整理ができていない問題に、配色や装飾の調整だけでは根本的な解決にならない（[@ymnodesignf](https://x.com/ymnodesignf/status/2122735392847962489)）→ 同上
- 自由なイラストと規則的な情報設計（整ったグリッドの文章）の対比（[@keita_webcreate](https://x.com/keita_webcreate/status/2122468955453567257)、参考サイト紹介）→ 記録のみ

**AIっぽさ（既存ルールの再確認）**
- 「AIっぽい画面」を挙げた国内記事12件中10件が、同じデザインのカードを均等に並べる作りを挙げていた。トップのカード6枚を番号つき手順4つと小見出しつき段落に変えた（[@jumon_koubou](https://x.com/jumon_koubou/status/2122661030727995540)、自己申告）→ 既存のStep 6「同形カード3枚」「見出し→アイコン→テキストの繰り返し」
- 参考URLを渡して「いい感じにして」と一言頼んでも、AIっぽい出力は変わらなかった（[@koinu_ai_lab](https://x.com/koinu_ai_lab/status/2122749360727613803)）→ 既存のStep 5の2（形容詞ではなく制約と見本で渡す）
- 無難なAIっぽい画像を、市場で売れている実物を調べ直し、色の世界を1つに絞って作り直した（[@maa_sns_jidoka](https://x.com/maa_sns_jidoka/status/2122520739861631443)）→ 既存の冒頭「同じ業種の実在サイトを集める」
- AIが作った画面をそのまま出すと、のっぺりした安っぽいデザインになる（[@yuu_a_prog](https://x.com/yuu_a_prog/status/2122661277579284620)）→ 既存のStep 5の4
- AIっぽいデザインを見抜く目は磨き続けないと衰える。Tailwindっぽさも過去の話で流行がある（[@yhassy](https://x.com/yhassy/status/2122568487201902884)）→ 既存の冒頭「新しいAIっぽさ」
- AI生成アプリが似るのは、AIが最初に思いついたレイアウトで決めて誰も2案目を見ないから（[@Suryanshti777](https://x.com/Suryanshti777/status/2122738839328567557)、[@heyshrutimishra](https://x.com/heyshrutimishra/status/2122750559602323721)）→ どちらもFloot Designの宣伝のため割り引き、記録のみ（既存のStep 8「複数案と判断軸」）
- AI製に見えるのは毎回ゼロからスタイルを作るから。先にデザインシステムを渡す（[@mokhames1987](https://x.com/mokhames1987/status/2122784327050334281)、リポジトリ紹介）→ 既存のStep 4・Step 5の1
- UIがほとんど文字で表現されるAI感（[@yutoVR](https://x.com/yutoVR/status/2122567926322770157)、講演メモ1行）→ 11-15の「文字ばかり」と合わせて2件目。上のカード→段落の例と方向が逆なので記録のみ
- 「クリーム背景・細いセリフ・ピルボタン」がAI slopの典型（[@JohnxxWang](https://x.com/JohnxxWang/status/2122781599783874882)）→ 既存の冒頭の例。ツール宣伝のため割り引き

**BtoB・リード獲得・計測**
- リード獲得は、フォーム送信あたりの費用ではなく有効リードあたりの費用で見る（[@GoogleAdsGenius](https://x.com/GoogleAdsGenius/status/2122617478136140286)）、「フォーム送信」をCVにすると自動入札がスパム込みでフォームを埋める人を集める。折り返して本物だったリードだけを数える（[@ahmetselimcil](https://x.com/ahmetselimcil/status/2122740886660346137)）、広告はどの送信が顧客になったか知らない（[@zeeshangooglead](https://x.com/zeeshangooglead/status/2122751625609744504)）→ 既存のStep 7計測行「商談化まで追う」
- デモ・トライアルのフォームへのAIエージェントの送信が件数とCVRを水増しし、営業の時間を奪う（[@marko_metrics](https://x.com/marko_metrics/status/2122629328639046069)）→ 1件、記録のみ
- 予算や時期など1〜2問足すとリードは減るが、来た人は電話に出る（[@tryduggie](https://x.com/tryduggie/status/2122739599214796973)）→ 既存のフォーム行「質を絞る質問は1問まで」
- 製造業はRFQフォームで仕様・数量・技術要件を先に集める（[@nkv_dev](https://x.com/nkv_dev/status/2122625793125941572)、宣伝）→ 記録のみ
- LP到達率・スクロール率・フォーム開始率を広告ごとに並べると、広告側とLP側の改善を分けて評価できる（[@nexray_net](https://x.com/nexray_net/status/2122714407331594610)）→ 既存の計測行
- CPA悪化時にクリエイティブ・ターゲティング・予算・LPを一度に変えない（[@ad_cate2016](https://x.com/ad_cate2016/status/2122615739831955900)）→ 既存のStep 8「1つずつ改善」

**アクセシビリティ**
- AIエージェントはボタンの意味を見た目で判断できず、aria-labelなどアクセシビリティ層を読む。a11yがエージェントのUXになった（[@raufsamestone](https://x.com/raufsamestone/status/2122692876337287505)）→ 既存のStep 6「動作が分かるボタン名」。1件、記録のみ
- 全盲のVoiceOver利用者：「ネットで商品を選べること」と「最後まで安心して購入できること」は同じではない（[@oiken0802](https://x.com/oiken0802/status/2122494935974691270)、本文は途中まで）→ 既存の「主要導線をキーボードで通す」
- ツールによる自動診断と障害当事者の操作レビューの組み合わせ（[@UnleashMeet](https://x.com/UnleashMeet/status/2122464742946332846)）→ 既存の「自動スコアだけで合格にしない」

**マイクロコピー**
- 「66%」と「3人中2人」で伝わり方が変わる（[@microcopy_org](https://x.com/microcopy_org/status/2122655237420794206)、106%増は自己申告）→ 1件、記録のみ

- 不採用：アンチグリッドが2026年のトレンド（@kazm_n18、流行の断定）、unslop等のスキル・ツール紹介（@FoundryVibe、@TatsumiSho23、@voidinsteadface、宣伝）、ヒアリング7項目（@tatsu_studio、本文が途中までで内容を確認できず）

## 2026-11-19 追加（定期見直し。2026-11-18 08:00〜11-19 09:00 JSTの投稿）

**AIっぽさ**
- AIっぽくしないための禁止：フチ文字・ドロップシャドウ・光彩、文字の変形・飾りの線、カードの上や左の色帯。「使わない」で終わらせず代わりにどう整えるかまで指示する（[@kawai_design](https://x.com/kawai_design/status/2122985668410331295)、有料プロンプトの宣伝）→ AIっぽさ表の色帯カードを修正
- 同じLPで「AIっぽさ除去」スキル3種と素のプロンプトを比較。4つ中3つが同じ書体と同じ絵文字カードを選んだ（[@TabishHassanDev](https://x.com/TabishHassanDev/status/2123022731746869387)、スコアは本人の基準）→ 既存の「除去スキルの出力も型になる」
- 磨き直しを頼む前に375pxで開き、主ボタンが埋もれていたらスクショを送ってその1点だけ直させ、新しいスクショで確かめる（[@AnriVibeCode](https://x.com/AnriVibeCode/status/2123166274457125134)）→ 既存のStep 5「範囲を絞って小さく反復」と375px確認
- AIに「デザインして」と頼む前に、デザイナーとして自分にヒアリングさせた（[@sumocon](https://x.com/sumocon/status/2122942038442467825)）→ 既存のStep 1・Step 5-1

**ヒアリング**
- ヒアリング7項目：目的・コアメッセージ・ペルソナ・流入経路・ゴール・トンマナ（好きなサイトと苦手なサイト）・USP（[@tatsu_studio](https://x.com/tatsu_studio/status/2122967138743017881)）→ 既存のStep 1でほぼ網羅。「苦手なサイト」は既存の「避けたい印象」

**LP/CVR**
- 申込み直前に読み手は「料金の総額」「申し込んだら何が起きるか」「キャンセル・変更できるか」を確かめる（[@d_r_e_design](https://x.com/d_r_e_design/status/2123205172877054024)）→ 既存のCTA付近マイクロコピー
- 構成案は中身より先にFVを作る。FVで離脱しているなら下を直しても届かない（[@hiroki_muraoka](https://x.com/hiroki_muraoka/status/2123181957807034655)）→ 既存の5〜7秒テスト

**BtoBリード獲得**
- Google広告エディタ2.14は新規検索キャンペーンでAI Max（最終ページURL拡張を含む）を既定でオンにする。選んだLP以外に着地し、固定した見出しも外れる。BtoBではデモ広告のクリックがブログ・採用・ログイン画面に飛びうる。キャンペーンごとに固定か拡張かを決め、リードにならないページを除外する（[@louiejancevski](https://x.com/louiejancevski/status/2123084279420698932)）→ 1件、記録のみ（メッセージマッチに関わる）
- 資料請求は増えたのに商談が増えないなら、ダウンロード後の情報提供（事例・比較資料・セミナー）を見る（[@yoshikazunomori](https://x.com/yoshikazunomori/status/2122933080524505396)）→ 既存の「商談化まで追う」

**アクセシビリティ**
- スライダーには停止ボタンを。読んでいる途中で切り替わると集中しづらい人がいる（[@yama_plugins](https://x.com/yama_plugins/status/2122875462028566791)）→ アクセシビリティ行に追加（WCAG 2.2.2と一致）
- アイコンだけのボタンにラベルがないとスクリーンリーダーが何も読めない（[@qalaburlreview](https://x.com/qalaburlreview/status/2123174188135460963)、[@Vispero_HQ](https://x.com/Vispero_HQ/status/2123129694346256741)）→ 既存の「動作が分かるボタン名」

- 不採用：アンチAIスロップ素材集（@viktoroddy、宣伝）、AIっぽいUIを減らすスキル10選の紹介（@websitebooster_、紹介のみ）、ヒートマップ記事・LP診断・セミナー告知（@Leadplus_jp、@sugu_lp、@IncNadarak42472、@BtoB_hachiware、宣伝）

## 2026-11-20 追加（定期見直し。2026-11-19 09:00〜11-20 09:00 JSTの投稿）

**EFO・フォームの不安**
- 個人情報流出・詐欺報道が増え、クレカ登録や申込時の個人情報入力で大きく離脱する。LPやフォームで事業者の安全性を示すと申込率が上がった（[@D4Csuperdragoon](https://x.com/D4Csuperdragoon/status/2123429288074777005)、数値なし・体感）→ フォーム行に「何に使うかを入力欄の近くに書く」を追加
- 無料査定の段階で個人情報をがっつり取る形式はためらう人が多そう（[@L_FORCE_mtl](https://x.com/L_FORCE_mtl/status/2123001519196848583)、11-18）→ 既存の「今必要な項目だけ」と同趣旨
- 申込みが面倒：フォームが長い、最初から個人情報を聞きすぎる（[@Macho849Joan](https://x.com/Macho849Joan/status/2123032886844530797)、11-18）→ 同上
- 「絶対に漏らさないシステム」より、不要な個人情報をそもそも預からない選択肢がある（[@free_eng_live](https://x.com/free_eng_live/status/2123262538422911222)）→ 同上

**アクセシビリティ・状態**
- グレーアウトの無効ボタンを理由を知らずに出すと、スクリーンリーダー利用者が困る（[@jecture_a11y](https://x.com/jecture_a11y/status/2123446316760019237)、記事への誘導）→ 状態の行に追加
- 生成後に分かりにくい無効ボタンを出していたのを「Generate again」に変えた（[@woshiyanali](https://x.com/woshiyanali/status/2123283603127751034)、自社ツール）→ 同上の2件目
- div にクリック処理をつけてもボタンにならない（Tabで届かない、Enter/Spaceが効かない、読み上げされない）（[@kelvinescka](https://x.com/kelvinescka/status/2121296100590043516)、11-13）→ 既存の「キーボードだけで通す」

**LP/CVR**
- LP改善はボタン色の前に、広告とLPの訴求一致、FVで価値が伝わるか、申込前の不安解消の3点（[@yoshikazunomori](https://x.com/yoshikazunomori/status/2123295540574142755)）→ 既存のメッセージマッチ・5〜7秒テスト・不安への回答
- CTAを強めても判断材料が足りなければ押し切る設計になる。誰向けか、自分の状況として課題を確かめられるか、導入後に何が変わり何が変わらないか（[@Strategia_KH](https://x.com/Strategia_KH/status/2123545728534352157)）→ 既存の不安への回答・ベネフィット。「変わらないこと」も書く視点は1件、記録のみ
- 作り直す前に見直す5か所：最初の画面・ボタン・フォーム・表示速度・広告との言葉のずれ（[@aidac_kondou](https://x.com/aidac_kondou/status/2123234809644532052)、宣伝あり）→ 既存

**BtoBリード獲得**
- トップページは全員向け、LPはその検索に答える。入札をいじる前に、すでにCVしているページへ予算を寄せる（[@GoogleAdsGenius](https://x.com/GoogleAdsGenius/status/2123348756347199970)）→ 既存の「広告の着地をトップページにしない」
- BtoB SaaSのLPを11セクションから6に削り、60日後デモ依頼38%増（[@ignatdesigner](https://x.com/ignatdesigner/status/2123378945168986330)、自己申告）→ 1件、記録のみ

**情報設計**
- 新規ページの要望に、更新頻度と運用負荷を比べて既存ページの情報設計見直しを提案。作らなかった理由を説明できること（[@ren_it_career](https://x.com/ren_it_career/status/2123543092502376609)）→ 既存のStep 8「それ本当に必要ですか？」

- 不採用：AIっぽさを消すキット・スキル紹介（@synapse_vector、@TatsumiSho23、@Ivy_museAI、@iamtanzil_、@Dionisselamii、宣伝）、「Start a Free Trial」と「Request a Demo」が4:1（@bahuvidha、意味が曖昧で根拠なし）、vibe coded UIへの感想のみの投稿多数

## 2026-11-21 追加（定期見直し。2026-11-20 09:00〜11-21 09:00 JSTの投稿）

**メッセージマッチ・広告設定**
- Google Ads Editor 2.14で新規検索キャンペーンのAI Maxが既定オン。自動の検索語マッチ、AI生成の広告文、最終ページURL拡張を含む。公開前に設定を確認（[@OSDDigital](https://x.com/OSDDigital/status/2123703091329475031)）→ 11-19の @louiejancevski に続く2件目。Step 7のメッセージマッチ行に追加

**アクセシビリティ**
- タップ対象はWCAG 2.2で24×24 CSS px以上か十分な周囲の間隔。近接した小アイコンとリンクを確認（[@nickshiftlives](https://x.com/nickshiftlives/status/2123906897216434400)）→ 1件だがWCAG 2.2の達成基準2.5.8と一致。既存の「タップサイズ確保」を具体化

**AIっぽさ**
- プロのデザイナー35人がAIと人のデザインを名前を伏せて見比べた調査で、AI作品に多かったのは濃いグラデーションと光って見えるボタン（[@osarupolice](https://x.com/osarupolice/status/2123776626626277879)、調査の出典は投稿内で未確認）→ 既存のAIっぽさ表1行目と同じ
- 作る前に誰に何を見せるページかをPRODUCT.mdに書かせるのがAIっぽい無難なデザインを避ける近道（[@Claudecodehelp](https://x.com/Claudecodehelp/status/2123719031962103825)）→ 既存のStep 5の1
- 情報ぎっしりのAI製インスタ画像より、必要最低限を画像で伝えて本文へ誘導する方が読みやすい（[@web_maeco](https://x.com/web_maeco/status/2123636343062532373)）→ 既存の「主役を1つ」

**LP/CVR・BtoB**
- B2B広告で問い合わせが減ってもすぐLPを変えず、CTR・直帰など手前の数字から確認する（[@anan_e](https://x.com/anan_e/status/2123885601003028941)）／CPAはCPC÷CVR、まずどちらが動いたか分け、計測タグの欠けも確認（[@nexray_net](https://x.com/nexray_net/status/2123802276678488152)）→ 既存の計測行
- コピーを磨く前に、お客さんが実際に使った言葉（「最初は○○が不安だった」「Aと迷ったけど△△で決めた」）を集める（[@merumeruaffi](https://x.com/merumeruaffi/status/2123702892779692508)）→ 既存のStep 1・2
- AIでLPの案は安く作れても流入は増えない。小さな調整を量産せず、大きく違う案を少数テストし、その選定にレビュー・問い合わせ・アンケートを使う（[@AmitKolton](https://x.com/AmitKolton/status/2123839747445408067)）→ 1件、記録のみ
- ヒーロー下に信頼の証拠と価値の説明を足すABテストでCVR+7.48%（[@jay_neyer](https://x.com/jay_neyer/status/2123876536306774167)、自己申告）→ 既存の社会的証明
- 情報収集や比較がAIの中で済むようになり、サイトは「調べに来る場所」から「確かめに来る場所」へ。事例・サービスページほど情報設計が問われる（[@shin8ka10](https://x.com/shin8ka10/status/2123683706749776291)）→ 1件、記録のみ

- 不採用：AIっぽさを消すスキル・リソース紹介（@Dionisselamii、@FumiShingai、宣伝・まとめ）、AIスロップへの感想のみの投稿多数、ペルソナ（ゲーム）・求人などの無関係な投稿

## 2026-11-22 追加（定期見直し。2026-11-21 09:00〜11-22 09:00 JSTの投稿）

**アクセシビリティ・フォーム**
- デザイナーから、プレースホルダーに入力例やラベルを入れたデザインがいまだに出てくる（[@yshimizu125](https://x.com/yshimizu125/status/2124008041934999944)、#a11yconf_fukuoka）
- 入力欄にはすべてラベルを。入力すると消えるプレースホルダーはラベルではない。読み上げで飛ばされ、途中で何を聞かれていたか忘れる（[@mikwebsolutions](https://x.com/mikwebsolutions/status/2124143348521091339)）
- 予約フォームはプレースホルダーだけでなく欄の上に見えるラベルを（[@equalworld_ai](https://x.com/equalworld_ai/status/2122055837774680556)、11-15）／薄いグレーのプレースホルダー「MM/DD/YYYY」はコントラスト2:1前後になりがちで、日付の形式がそこにしかないと困る（[@equalworld_ai](https://x.com/equalworld_ai/status/2123078164247445761)、11-18）→ 計4件。Step 6のアクセシビリティ行のlabelに追記
- ブラウザの自動入力やパスワード管理ツールが使えるかもアクセシビリティ（[@emim](https://x.com/emim/status/2124007632079855705)）→ 1件、記録のみ
- Tabで移動できないフォームは使いづらい（[@kishimin_test](https://x.com/kishimin_test/status/2124011694599111050)）→ 既存のキーボード操作の行
- 大きな組織でアクセシビリティがばらつく最短の道は、各チームに部品を作らせること。デザインシステムに持たせる（[@desaraev](https://x.com/desaraev/status/2124262840865263753)）→ 11-14の見送り分と同趣旨。11-19の @ux_brad・@jecture_a11y は同文の投稿で独立した根拠とみなしにくく、受託の規模では効きにくいため記録のみ

**AIっぽさ**
- 同じお題でAIにLPを10回作らせると見出しも構成も同じ所に落ちる。デザインはそのままで言葉と順番だけ直した（[@tantakatannoke](https://x.com/tantakatannoke/status/2124110586569011670)）→ 既存の背骨1・Step 3
- AIっぽいデザインを避けるには禁止を挙げるだけでなく、代わりにどう整えるかまで指示する（[@Kanata_Muse](https://x.com/Kanata_Muse/status/2124081842974560283)）→ 既存の冒頭の注意
- LPに🎉が2つと出典のない「5x faster」があってAIスロップと判定された（[@yannessss_h687](https://x.com/yannessss_h687/status/2124271785822790003)）→ 既存の常套句・社会的証明の行
- 「vibe codedに見せるな」とAIに言うだけでは足りず、UI/UXと目的を理解し、AIが作りすぎた分をどこまで削れるか判断する必要がある（[@CarlsonJustin](https://x.com/CarlsonJustin/status/2124264296506868215)）→ 既存の背骨1

**LP/CVR・BtoB**
- 問い合わせが少ない原因はデザインの古さより、比べている人が知りたい情報が足りないことの方が多い（[@sakayu9803](https://x.com/sakayu9803/status/2124065361431826560)）→ 既存のStep 3のBtoB
- CPAが上がったらクリック単価とCVRのどちらが動いたかを先に見る（[@kazuya_addct523](https://x.com/kazuya_addct523/status/2124281718102425632)）→ 既存の計測行
- FVに全部詰め込まず、誰のためのサービスかから考える（[@aiteamos_jp](https://x.com/aiteamos_jp/status/2124087930390237268)）→ 既存の「主役を1つ」

- 不採用：AIっぽさ除去スキル・リソース紹介（@WakeAlen、@Dionisselamii、@Alok619308、宣伝・まとめ）、CRO代理店の営業投稿（@alex_momeni、@saadimarketing など）、ゲーム「ペルソナ」・イベントの入力フォームなど無関係な投稿

## 2026-11-23 追加（定期見直し。2026-11-22 09:00〜11-23 09:00 JSTの投稿）

**AIっぽさ（偽の証拠）**
- AI製LPの緑に点滅する「All Systems Operational」バッジは、何も監視していないただのCSSアニメのことがある。動くシステムより、その見た目の証拠を作る方がずっと簡単（[@srcbuild](https://x.com/srcbuild/status/2124494700237439133)）
- わざとAIが急いで作ったように見せるCSSフレームワーク「Slopstrap」の中身が、光るグラデ、不要なバッジ、動く統計の数字、偽の推薦文、角丸カードの入れ子（[@oldstackjournal](https://x.com/oldstackjournal/status/2124624035510378868)）
- vibe codedの料金ページは一瞬で分かる。偽のステータス行やグラデのスローガンなどのAIの癖に名前をつけて直すスキル（[@fildotai](https://x.com/fildotai/status/2124614396492316944)、自社スキルの宣伝で割り引き）→ 計3件（独立した非宣伝2件）。Step 6の「偽ダッシュボード」行に、つながっていない「稼働中」表示とカウントアップの数字を追加
- 同じグラデ・同じレイアウト・同じ偽の推薦文で、AI製LPは2秒で分かる（[@samongaro_](https://x.com/samongaro_/status/2124552488745345140)）／紫グラデ・全見出しInter・絵文字つき3カード・「unlock the power of」（[@rohanbhanot](https://x.com/rohanbhanot/status/2124513578359140417)、ツール紹介）→ 既存のAIっぽさ表・社会的証明の行

**AIへの指示**
- スライドのAIっぽさの原因は「見ずに・形だけ・1枚ずつ作る」こと。禁止ではなく「やめること→代わりに使うもの」の対で指示するのが効く、と人が作った資料395枚と照らして検証した記事の紹介（[@piske_cc](https://x.com/piske_cc/status/2124473171298685098)、検証は記事側の自己申告）→ 11-22の @Kanata_Muse（禁止だけでなく代わりにどう整えるかまで指示）に続く2件目。Step 5の2に追記
- AI製サイトが悪く見えるのはAIのせいではなく、曖昧な指示、参考なし、書体の軽視、適当な色、最初の出力をそのまま採用するから（[@GondhaleRitesh](https://x.com/GondhaleRitesh/status/2124451253971460225)）→ 既存のStep 5
- 「AIっぽさ」は余白と線の均一さに出る（[@hitoribizdesign](https://x.com/hitoribizdesign/status/2124352026301940116)）／HTMLで組むと余白や文字サイズが均一になりすぎる（[@bigmacfive](https://x.com/bigmacfive/status/2124318233238843769)）→ 既存の「均等すぎる余白」
- 画像生成は文字も中心でバランスを取るが、デザインの文字配置は下のラインで揃えるので、その違いがAIっぽさになる（[@nakanodelicacy](https://x.com/nakanodelicacy/status/2124397326492180765)、返信）→ 1件、記録のみ

**アクセシビリティ**
- AIエージェントのアクセシビリティ対応：画像のaltは全部「image」、ボタン名は全部「button」、コントラストは全部同じグレーにして解決。監査は通るが誰も使えない（[@GenesisProio](https://x.com/GenesisProio/status/2124594970661179757)）→ 既存の「AIが書いたaltは人が読んで直す」「自動スコアだけで合格にしない」
- デザイントークンは片方のテーマでコントラストを満たしても、もう片方で落ちる。同じ部品を両テーマに置き、通常・フォーカス・無効の状態まで確認（[@DominickNoval](https://x.com/DominickNoval/status/2124580600887840962)）→ 既存のダークモードの行。状態ごとの確認は1件、記録のみ
- 施工事例の詳細ページで「施工事例」がh1・個別タイトルがh2だと、見出しで移動する人にはどのページも主役が同じ。テンプレート1つで全ページ直る（[@tedekku0323](https://x.com/tedekku0323/status/2124609684820877581)）→ 1件、記録のみ
- 入力が不正な間に送信ボタンを無効にするのは悪いUX。押しても何も起きず、どの欄が原因か分からない。押せるままにしてエラーを示す（[@Jogoh95](https://x.com/Jogoh95/status/2124492092411896291)）→ 11-20に追加した状態の行と同じ

**LP/CVR・BtoB**
- LPのCVRが落ちたら文章を直す前に分母を見る。クリック基準とLP到達後のCVRを分けると、落ちたのは到達率だけのことがある（[@haku_ad5](https://x.com/haku_ad5/status/2124442797705240821)）／CPAが急に上がった原因はクリックの後にあることがある（[@nishimura_meta](https://x.com/nishimura_meta/status/2124608869297000612)）→ 既存の計測行
- ローン関連なら年収や自己資金の目安をLPに書く。申込は減ってもその後の審査通過率が上がる（[@yutayutayutaro5](https://x.com/yutayutayutaro5/status/2124427745300197727)）→ 既存の「おすすめしない人」・CVの質
- ヒーローの役目は、何をしていて次に何をすればいいかを伝えること。見出し1つ・補足1行・主ボタン1つ。2つ目の行動は目立たない文字リンクに（[@brisapages](https://x.com/brisapages/status/2124538779004195273)）／スマホで開いて見出しとボタンが最初の画面に収まらなければそれが最初の修正（[@710knl](https://x.com/710knl/status/2124518277825335334)）→ 既存の「1画面に主ボタン1つ」・375px確認
- B2B広告は「x alternative」「x vs y」「x pricing」をフレーズ一致で、キーワードごとにLPを1枚、H1と最初の段落にキーワード（[@Graphed](https://x.com/Graphed/status/2124608921184653620)）→ 既存のメッセージマッチ・BtoBの着地ページ
- 納品前に見出しを倍の長さに、写真を縦長に、ボタンを「無料30分相談を予約」にしてレイアウトが崩れないか試す（[@omburo_com](https://x.com/omburo_com/status/2124525847382016023)）→ 1件、記録のみ

**ヒアリング**
- 「どんなサイトに？」→「おしゃれな感じで」→「分かりました」で作り始め、納品後に全やり直し。クライアントの「おしゃれ」と自分の「おしゃれ」は違う（[@kazm_n18](https://x.com/kazm_n18/status/2124634787965255966)）→ 既存のStep 1（参考の「どこが」「なぜ」）

- 不採用：AIっぽさ除去のスキル・道具紹介（@AiAircle34052、@I_am_Aiabir、@zeewasd、@alex_atoms、@aiwaremax、@typedbynikolas、@1DevanshBuilds、宣伝・まとめ）、「フォーム項目1つで約4%減」（@LaurentiuPetran と @sitescore_ai が同文、無料診断の宣伝）、CRO代理店・LP制作の営業投稿（@connectazeem、@alex_momeni、@ecomricsi など）、デザインライブラリMCPの「CVR2倍」（@codex_lab_、宣伝）、ゲーム「ペルソナ」・各種申込フォームの告知など無関係な投稿

## 2026-11-24 追加（定期見直し。2026-11-23 09:00〜11-24 09:00 JSTの投稿）

**リニューアル・既存の成果を守る**
- 毎月30〜50件の質の高いリードが来ていた自社サイトをLovableで丸ごと作り直して公開したら、12月〜3月のリードがゼロに。休みや発信不足のせいにしていたが、旧サイトに戻したらすぐリードが戻った。シンプルなLPと文章のまま、すでに機能していたサイトだった（[@bradsmith](https://x.com/bradsmith/status/2124863251032735918)、本人の自己申告。378項目のチェックリストの配布つき）
- LPの小さな修正（見出しを分かりやすく、CTAを1つ、ボタンの近くに証拠）のほうが、全面リニューアルよりCVを動かすことが多い（[@BusinessInFrame](https://x.com/BusinessInFrame/status/2124970579916984524)、返信での一般論）
→ 11-16に見送った「リニューアルのヒアリングで変えたくない所も聞く」（1件）と合わせて3件。Step 1のリニューアルの行に、成果を生んでいる部分を先に洗い出して残す、一度に切り替えず旧サイトと比べ戻せるようにする、を追記

**AIっぽさ**
- Base44で毎日サイトを作る人のAI臭まとめ：「〜を、もっと〜に。」型の読点で区切った体言止めのコピー、見出し上の英語ラベル（01. – FEATURES）、意味のない絵文字・装飾アイコン、中身の薄い3枚カード、見出しの一部だけ色・グラデ（[@kei_english_ca](https://x.com/kei_english_ca/status/2124694172347285757)）→ すべて既存のAIっぽさ表にある
- Outlookのトップページが通常書体＋イタリックのセリフ体という「Claude既定・vibe coded」の見た目になっている（[@yungrexhar](https://x.com/yungrexhar/status/2124948956027445259)）→ 既存の「流行のイタリックセリフ」
- 緑×ベージュのAI感満載のデザインを直す（[@sytkm](https://x.com/sytkm/status/2124936739789906217)）→ 既存の「くすんだベージュ＋セリフ体」の新しいAIっぽさ
- ゼロから「よさそうな画面」を考えさせず、お手本の既存アプリの画面・動画を読ませ、密度と余白・文字サイズの順番・動きまで1対1で寄せる（[@satomi112504](https://x.com/satomi112504/status/2124790071371108558)、スキルの紹介）→ 既存のStep 5（見本を見せる）
- 「LPのデザイン考えて」と丸投げすると既視感しかないページになり、クライアントに「うーん」と言われる（[@nao23s](https://x.com/nao23s/status/2124820254476194210)）→ 既存のStep 5

**LP/CVR・BtoB**
- 広告用LPの作り方：出稿が伸びている広告とLPのずれを確認し、同種の広告で他社が送っているページの対象・ヒーロー・長さ・構成・画像を分解し、自社の話と証拠で同じ構造を作り、広告の配信先で直接テスト（[@pavcro](https://x.com/pavcro/status/2124665286670397824)、代理店）→ 既存のメッセージマッチ・実在サイトの共通点から方向を決める
- B2Bの料金ページの「Talk to sales」は、買い手には高くて値切れると読まれ、半額から交渉が始まる（[@_Shivam22s](https://x.com/_Shivam22s/status/2124868889695908214)）／「料金はお問い合わせ」は行き止まり（[@thenewpush](https://x.com/thenewpush/status/2124880771366400204)）→ 既存の「料金はお問い合わせくださいで済ませない」
- BtoBの買い手は問い合わせ前にかなり調べ終わっている。サイトに比べるための情報を置く（[@btob_matome](https://x.com/btob_matome/status/2124805908949782557)）→ 既存の「比較検討中の人の質問に答える」

**アクセシビリティ**
- プレースホルダーはHTMLのlabelの代わりにならない（[@bukivalearn](https://x.com/bukivalearn/status/2124837974932365563)）→ 11-22に追加した行と同じ
- 調査でよくある問題は低コントラスト文字（83.9%のページ）、説明のない画像（53.1%）、ラベルのない入力欄（51%）（[@primocollab](https://x.com/primocollab/status/2124827896103477541)、出典の調査名は投稿内で未確認）→ 既存の行
- 改正障害者差別解消法（2024年4月）で民間にも合理的配慮が義務化。ECはスマホ片手でカートまで行けるか（[@kubokeiju](https://x.com/kubokeiju/status/2124833692199928156)）→ 既存のアクセシビリティ行・375px確認

- 不採用：AIスロップ除去スキル・素材のまとめ（@nakalab777、@protoduct_ai、@Dionisselamii、@tetumemo、@uiuxpass など、宣伝・まとめ）、AIデザインセミナーの告知（@amity_sensei）、BtoB診断ツール（@miyawakidai、宣伝）、AI音声ヒアリングで転換率20%改善（@XnwvN、海外事例の紹介・自己申告）、X本体の新UIへの感想、ゲーム「ペルソナ」・各種申込フォームの告知など無関係な投稿


## 2026-11-25 追加（定期見直し。2026-11-24 09:00〜11-25 09:00 JSTの投稿）

**AIっぽさ**
- AIにWebページを作らせると、題材が違っても「左に大きな見出し・右に画像・その下に丸いバッジとカードの列」になる。Google DeepMindのPhilipp Schmid氏がGemini 4 Neon向けのデザインの作法を公開した、という紹介（[@FumiShingai](https://x.com/FumiShingai/status/2125332013481898245)、[@GEN_TECHCAMP](https://x.com/GEN_TECHCAMP/status/2125371924079669459)。元資料は未確認）→ 既存のAIっぽさ表（バッジ・カード）。元資料を読めたら内容を確かめる
- 避ける型をAIに調べさせて避けさせ、デザインのスキルにも従わせると結果がよくなる。既定値がvibe codedに見せている（[@builtbystef](https://x.com/builtbystef/status/2125020595498656163)、[@RoburnaBuilders](https://x.com/RoburnaBuilders/status/2125024683296788628)）→ 既存の冒頭の考え方・Step 5

**情報設計**
- 情報量の多いページは文章を削る前に「全員に常に見せる情報」と「必要な人だけが開いて読む情報」に分ける（[@mekaru2023](https://x.com/mekaru2023/status/2125356303132586311)）→ 1件のため見送り
- BtoBでチャットをLPの主役にする例が増えているが、チャットは情報設計の代わりにならず隠すだけ。多くの人は打つ言葉を当てるより見て回りたい（[@richiewxyz](https://x.com/richiewxyz/status/2125310976421487052)）→ 1件のため見送り

**LP/CVR・EFO**
- 問い合わせフォームの項目は①返信に必要か②対応の判断に必要か③あとから聞けるか、で見直す（[@smallbizlab0314](https://x.com/smallbizlab0314/status/2125097485702189131)、自分のnoteの宣伝を含む）
- 住所も役職も最初の問い合わせでは要らない。名前・連絡先・内容の3つから始める。SNSから来た人は面倒と思った瞬間に閉じる（[@tunerofeveryone](https://x.com/tunerofeveryone/status/2125099639611298039)）
- 買うのをやめた客は理由を言わない。項目の多さを見て閉じる（[@na__poleon](https://x.com/na__poleon/status/2125099472510128254)）
  → 上の3件をStep 7のフォーム行に反映
- 問い合わせが少なくてもサイトを作り直す必要はない。説明を分かりやすく、事例を追加、フォームを改善、疑問に答える記事（[@irick_web](https://x.com/irick_web/status/2125137298044186993)、制作会社）→ 11-24に追加したリニューアルの行の裏付け
- LPで離脱される理由は、何のサービスか分からない・自分に関係あると思えない・申し込む理由が弱い。FVで全部答えているか（[@shabu_ad](https://x.com/shabu_ad/status/2125023592815493432)）／デザインを触る前に広告の見出しとFVの言葉をそろえる（[@marketingbiz_jp](https://x.com/marketingbiz_jp/status/2125061849913667982)）→ 既存のFVテスト・メッセージマッチ

**アクセシビリティ**
- モーダルをEnterで開いてEscで閉じ、フォーカスが元のボタンに戻るかをリリース前に確かめる（[@jul1anodev](https://x.com/jul1anodev/status/2125320415757381785)）→ 1件のため見送り（既存の「キーボードで閉じられないモーダル」の延長）
- 明るい画面ですべての入力欄の枠が見えるか確かめる（[@nickshiftlives](https://x.com/nickshiftlives/status/2125168005344604170)）→ 既存のコントラスト行（入力欄の枠）

- 不採用：AIっぽさ除去ツール・無料プレゼント・LP監査ツールの宣伝（@4on_yon_x、@ClaudeCode_aca、@ardent__dev、@itsTeko0 など）、LP制作会社の作り直し保証のニュース、ゲーム「ペルソナ」・LP投資（ファンド）・LPガスなど無関係な投稿

## 2026-11-26 追加（定期見直し。2026-11-25 09:00〜11-26 09:00 JSTの投稿）

**AIっぽさ**
- AIが作ったLPの見分け方は、ベージュかネオン紫、すべての見出しの上の小さな大文字ラベル、カードの中のカード。Geminiチームが実験的なフロントエンドスキルでこれらを禁止した（[@mikenevermiss](https://x.com/mikenevermiss/status/2125498592295100594)、[@tetumemo](https://x.com/tetumemo/status/2125590617459978628)。どちらも紹介で、元資料は今回も未確認）→ 既存のAIっぽさ表（eyebrow・カードの入れ子）の裏付け
- vibe codedサイトだと最初に分かるのはグラデーションではなく書体と配色（[@bugingoflexon](https://x.com/bugingoflexon/status/2125581115029119196)）→ 既存の書体・色の行
- デザイナーには「AIっぽい」と分かるサイトも、作り方を知らない人には「きれいで見やすいサイト」に見えることがある（[@nakata_design](https://x.com/nakata_design/status/2125425715650937276)）→ 既存の注意書き（直す基準は読み手が読みやすくCVに効くか）

**情報設計**
- 価格・商品・生地・サイズ・注文方法・項目数の多いQ&Aまで載ったLPで、どこを見せ、どこを畳み、どこで行動を促すかの整理が参考になった（[@yama81627](https://x.com/yama81627/status/2125422975344361904)）→ 11-25の @mekaru2023（常に見せる情報と開いて読む情報に分ける）と合わせて2件。Step 3の1に反映
- FVは「3秒で伝わる」以上に、どの順番で情報に触れさせるか。読み手がどんな状況で、今いちばん何を知りたいか（[@ak_lpdesign](https://x.com/ak_lpdesign/status/2125700553485246966)）→ 既存のStep 3の2・FVテスト
- LPの見積もりの前に「どこから人を連れてくるか」を確かめる（[@ReikoOhi92927](https://x.com/ReikoOhi92927/status/2125726049980006479)）→ 既存のヒアリング（流入元）

**LP/CVR**
- 広告からのクリックが汎用のトップページに着地し、FVにセールの話がなかった。専用ページに作り直した（[@alex_momeni](https://x.com/alex_momeni/status/2125628087559917938)、制作側の自己申告で「5倍」）／広告は温度の違う3種類の買い手に話しかけているのに、多くは同じページに送っている（[@alex_momeni](https://x.com/alex_momeni/status/2125710626127487279)）→ 既存のメッセージマッチ・BtoBの着地ページの行
- レビューがなく、どこでも見るストック写真のLP。本物の顧客の声を1つFVに置く（[@danoedmund](https://x.com/danoedmund/status/2125656591227634071)）→ 既存の社会的証明・写真の行
- Google広告のセミナーで、会社概要や問い合わせ先など信頼性を担保するリンクをFV付近に置くことが推奨された（[@minoru_ads](https://x.com/minoru_ads/status/2125391439404372161)）→ 1件のため記録のみ
- vibe codedのLPはピクセルのイベント計測を気づかないうちに壊していることがある。必ず確かめる（[@ArijanJanes](https://x.com/ArijanJanes/status/2125650803809525784)）→ 1件のため見送り（既存の「計測できる状態」「公開前に1件送る」の延長）

**EFO**
- 検討段階の見込み客には、理由のない情報入力は警戒を生む。項目の削減は信頼が育つ前の壁を取り払う判断（[@daisuke_hiraoka](https://x.com/daisuke_hiraoka/status/2125560187843149998)）／必須項目26個の例（[@fuuba_ai](https://x.com/fuuba_ai/status/2125597594596581845)）→ 既存のフォーム行（11-25に具体化した部分）の裏付け

**アクセシビリティ**
- フォーカスリングが消えるのは、気づかれずに出荷されがちな退行（[@AIchanyi](https://x.com/AIchanyi/status/2125513521635246284)、自社ツールに触れる返信）／AI製UIはスクリーンショットでは良く見えても、実際に使うとコントラストとフォーカスで落ちる（[@QANTS_Options](https://x.com/QANTS_Options/status/2125509590028538285)）→ 既存のアクセシビリティ行・出力フォーマットの4（再レビューで退行を探す）

- 不採用：AIっぽさ除去ツール・スキル紹介の宣伝（@piske_cc など）、LP制作・求人の告知、ゲーム「ペルソナ」など無関係な投稿、vibe codedサイトへの悪口だけの投稿


## 2026-11-27 追加（定期見直し。2026-11-26 09:00〜11-27 09:00 JSTの投稿）

**AIっぽさ**
- AIに作らせたLP・HPのありがちなミス：青→紫のグラデーション、絵文字のアイコン、全部中央寄せ、左端や上に出る謎の帯。どんなルールを読み込ませるか次第（[@ke_ji11ke_ji](https://x.com/ke_ji11ke_ji/status/2125899644844802515)）／同じ紫グラデ・同じ角丸カード・同じ絵文字アイコンで、2秒で見抜かれ信頼を失う（[@cyrilXBT](https://x.com/cyrilXBT/status/2125869679512285316)、無料スキル紹介の前置き）→ 既存のAIっぽさ表の裏付け
- AIで作った食べ物のイラストにベタベタの太いゴシックのキッチンカーのポスターは、おいしそうに見えない（[@fukku_freepapa](https://x.com/fukku_freepapa/status/2125823526645198979)）→ 既存の「案件固有の素材を入れる」の裏付け（紙の販促物の例）
- AI製サイトが似るのは、モデルにUIをゼロから考えさせているから。実在のレイアウトを参照させる（[@pylok](https://x.com/pylok/status/2125818892530635109)、自社ツールの宣伝）→ 既存の「見本を見せる」の裏付け
- AIで作ったサイトはノートPCで良く見えても、スマホでは文字が重なりボタンが消えることがある（[@HeyBlessingek](https://x.com/HeyBlessingek/status/2125832216290714062)）→ 既存の375px幅の確認

**LP/CVR・BtoB**
- 初めて知った人が不安に思うこと（料金・実績・契約期間・担当者）の答えがサイトにないと検討途中で離脱する。売りたい情報より買う側が確認したい情報を先に（[@yoshikazunomori](https://x.com/yoshikazunomori/status/2125862125285335090)）／CTAの文言や配置の手前で、解消できていない不安がないかを見る（[@etsuhiko_kondo](https://x.com/etsuhiko_kondo/status/2125761203276325228)）→ 既存の「不安への回答」の裏付け
- 法人サイトは最初からページを増やしすぎず、何を提供する会社か・誰のどんな悩みを解決するか・問い合わせ先と受付方法をまず揃える（[@shigotodogu_lab](https://x.com/shigotodogu_lab/status/2125790395825062240)）→ 既存の裏付け
- BtoBの商品ページは「社内で検討します」の後に、印刷・PDF保存・上司への転送・会議資料への貼り付けで使われる（[@minatogrowth_sk](https://x.com/minatogrowth_sk/status/2125887900005101806)）→ 1件のため記録のみ
- デモ依頼フォームに「どこで知ったか」（AI検索なら使ったプロンプト）を聞く欄を置き、計測上の流入元と突き合わせる（[@imreetam](https://x.com/imreetam/status/2125934092763947294)、[@ekuzevska](https://x.com/ekuzevska/status/2125994969303220304)）→ 項目を減らす既存ルールと逆向きで、計測寄りの話のため見送り

**EFO・フォームの個人情報**
- 相談フォームの自由記述は脅迫の材料にもなる。美容外科の問い合わせ・予約フォームから2,736人分（希望施術や相談内容を含む）、別の企業で問い合わせフォームの延べ1万508件が漏えいした可能性（[@connect24h](https://x.com/connect24h/status/2125814941378871348)）／法律事務所のサイトの問い合わせフォーム経由で、氏名・連絡先に加え問い合わせ内容まで約1,828件が漏えい（委託先のメール配信サービスへの不正アクセス）（[@sore_shirabeta](https://x.com/sore_shirabeta/status/2125797964774027376)、[@mirislot1](https://x.com/mirislot1/status/2125812414348484664)）→ Step 7のフォーム行に、機微な業種では詳しい相談内容を最初のフォームで必須にしない、を追記

**アクセシビリティ**
- グラデーションの上の文字は一部だけ見えにくいことがあるので、一番不利なところでコントラストを測る（[@yama_plugins](https://x.com/yama_plugins/status/2125771757487542758)）→ 1件のため記録のみ
- WCAGの不適合の多くは、コントラスト・alt・ラベル・空のリンク・空のボタン・言語指定の欠落の6種類に集まる（[@bjohnson_pro](https://x.com/bjohnson_pro/status/2125954706875019686)）→ 既存のアクセシビリティ行の裏付け（言語指定は未記載だが1件）
- デザインスキルを読ませたClaudeのUIは見た目は良いがアクセシビリティがだめ（[@cayahuanca_](https://x.com/cayahuanca_/status/2125871720468975831)）／暗い背景の上の小さなグレー文字が読みにくい（[@MarcelDerau](https://x.com/MarcelDerau/status/2125981060265640244)）→ 既存のコントラスト行・出力後の監査の裏付け
- デジタル庁デザインシステムで、導入先に合わせた「ローカルデザインシステム」を作る方法と、アクセシビリティ確保の仕組みを損なわないための要件が公開された（[@digital_jpn](https://x.com/digital_jpn/status/2125791268097917216)）→ 参考資料として記録

- 不採用：AIっぽさ除去スキル・UIコンポーネント集の紹介（@Dionisselamii、@shubiecodes、@pagifye など）、LP制作・広告運用の告知、ゲーム「ペルソナ」など無関係な投稿

## 2026-11-28 追加（定期見直し。2026-11-27 09:00〜11-28 09:00 JSTの投稿）

X 約190件を確認（日本語・英語、10クエリ）。ルールの変更なし。いずれも既存ルールの裏付け、または1件のため記録のみ。

**AIっぽさ**
- AIっぽいデザインがバレるのはAIを使ったことではなく「誰も何も決めていないこと」（誰に向けたか・一番見せたい場所・何を捨てるか）（[@maslow_design](https://x.com/maslow_design/status/2126149011174256732)）→ 冒頭の考え方（AIっぽさは判断の欠如）の裏付け
- LPや広告がAIで作られていると感じた時点で身構える、ディスブランディングになりかねない（[@daruma_er_ist](https://x.com/daruma_er_ist/status/2126150015873958195)）→ 裏付け
- Googleが公開したフロントエンド向けデザイン指示で「黒背景にネオン紫」「左テキスト・右画像の定番2分割」を避け、題材に合う配色・余白・WCAG準拠のコントラストを指示している、という紹介（[@maruothecat](https://x.com/maruothecat/status/2126166383012753815)）→ 既存のAIっぽさ表の裏付け（元資料は未確認）

**社会的証明**
- 「月間20万インプ」などの実績を出すサイトほどクライアント名やURLが非公開で、ページ自体もAIっぽいことが多い。見る側が確かめられる実績を見せられるか（[@web_e_design](https://x.com/web_e_design/status/2126148543903883604)）→ CVチェックの「実名・ロゴ・出典で確かめられる社会的証明に限る」の裏付け

**EFO・フォーム**
- 最初はお名前・連絡先・ご用件だけ、詳しいことはやり取りの中で聞く（[@apo_raisecolor](https://x.com/apo_raisecolor/status/2126444830892978178)）／最初に聞くのは用途・対象・時期・場所くらいで十分（[@kawakami_FP](https://x.com/kawakami_FP/status/2126292459932282984)）／会社名・部署・役職・電話番号・検討時期と、営業に役立つ情報ほど項目を増やしたくなる（[@naoya_ktk](https://x.com/naoya_ktk/status/2126157920492491141)）／ボタンがスマホで見つけやすいか、項目が多すぎないか、送信後に完了画面が出るかを自分で試す（[@shigotodogu_lab](https://x.com/shigotodogu_lab/status/2126152783950905548)）→ 既存のフォーム行・完了画面の行の裏付け
- 腰痛の問診43項目をAIが会話で聞き取ると正しく入った割合は98.3%だが、時間は入力フォームの倍以上かかった（査読論文の紹介）（[@hijiri_bcg](https://x.com/hijiri_bcg/status/2126151526569611611)）→ 11-24に見送った「AI音声ヒアリングでフォームを置き換え」への反対方向の材料として記録のみ
- 法律事務所の問い合わせフォーム経由の漏えいで、相談本文までメール配信の委託先に渡っていた（[@connect24h](https://x.com/connect24h/status/2126218108176404926)）→ 11-27に追記した「機微な業種では詳しい相談内容を最初のフォームで必須にしない」と同じ件の続報

**CTA・導線**
- CTAボタンは位置・コピー・デザインを分けて検証。見た目を整える前に、ひと目でボタンと分かるか・どこに置くか（[@hiroki_muraoka](https://x.com/hiroki_muraoka/status/2126206960551047248)）／行き先が多すぎると決断できずに閉じる（[@premieraffili](https://x.com/premieraffili/status/2126305791728845098)）→ 既存ルールの裏付け

**BtoB・計測**
- BtoBの成果は数か月後に商談になるデモ依頼。着地ページと流入元をCRMに渡す（[@stijgmedia](https://x.com/stijgmedia/status/2126315150424650083)）→ 既存の「商談化まで追う」の裏付け。同じ投稿の「どこで知ったか」欄は、11-27と同じく項目を減らすルールと逆向きなので見送り
- 「今月は問い合わせが少なかった」は何と比べたものか。先月比と前年同月比で結論が逆になる（[@YKigu_Webbridge](https://x.com/YKigu_Webbridge/status/2126105280312394230)）→ 1件のため記録のみ（リニューアル前後の比較にも関係）

**アクセシビリティ**
- 決済ボタンはスクリーンリーダーで読み上げられるのに、Enterを押しても何も起きなかった（[@ChukwuChikwado](https://x.com/ChukwuChikwado/status/2126313698943775195)）／見た目は頼むのにマウスなしで動くかは誰も頼まない。Tabで自分で通す（[@globalainomad](https://x.com/globalainomad/status/2126372372475244955)）／Tabで進み、現在地（フォーカス）が見えるか確かめる（[@gyosan17](https://x.com/gyosan17/status/2126441671038837203)）→ 既存のアクセシビリティ行（主要な導線をTab・Enter・Escだけで通す）の裏付け
- ダークモードは背景と文字の色を反転するだけでは足りない（[@3xProduct_D](https://x.com/3xProduct_D/status/2126212965770613111)）→ 既存のダークモードの行の裏付け
- AIにUIの良し悪しを判断させる話がアクセシビリティや色味など小粒で、CV率への影響まで判断できてやっとスタートライン（[@bump_of_kiharu](https://x.com/bump_of_kiharu/status/2126180699829104718)）→ レビューを情報設計→CV→AIっぽさ→細部の順で返す既存の方針の裏付け

- 11-26に記録した「信頼性リンクをFV付近に」「vibe codingで作ったLPが計測を壊す」は、今回も2件目が出なかった
- 不採用：デザイン改善ツール・スキルの宣伝（@DenisJeliazkov、@Bagel8343 など）、制作・営業代行の告知、ゲーム・一番くじ「ペルソナ」など無関係な投稿

## 2026-11-29 追加（定期見直し。2026-11-28 09:00〜11-29 09:00 JSTの投稿）

**AIっぽさ**
- Anthropicのフロントエンドデザインのガイドが、暖かいクリーム＋テラコッタを「ありがちなAIの見た目」として挙げている。「美しいサイトを」と頼む前に、実際の読み手と中身を渡す（[@Alexel_Official](https://x.com/Alexel_Official/status/2126488347648643221)）→ 冒頭の「新しいAIっぽさ」の例（くすんだベージュ・クリーム背景）の裏付け
- ありがちなUIは、ありがちな入力から生まれる：ブランドのトークンも、実際の中身も、端のケースもない。最初の出力をそのままデザインにしない（[@linmakes](https://x.com/linmakes/status/2126610449978552461)）→ 既存の「案件固有の材料を必ず入れる」の裏付け
- AIで作ったものを直す仕事の大変さ、AI製に見えると「買いたい」が下がるかという国内の調査、定番の形はAIに任せてよい、をテーマにしたラジオ回（[@mochitaro_de](https://x.com/mochitaro_de/status/2126511430304424309)）→ 調査の中身は未確認のため記録のみ
- 実在サイトの参考をAIに渡すツールや、有名サービスのデザインルールを借りさせるリポジトリの紹介（[@_hniki](https://x.com/_hniki/status/2126711364404310157)、[@raw_logits](https://x.com/raw_logits/status/2126786402197074142)）→ 既存の「見本を見せる」の裏付け。ツール紹介のため割り引き

**情報設計・ヒアリング**
- 決定事項は打ち合わせ直後に文字で残し、「この認識で相違なければ着手します」と確認を取り、ワイヤーの段階で構成を握る。制作の失敗は最初の合意形成の手抜きから始まる（[@JobWakuwaku](https://x.com/JobWakuwaku/status/2126681107445981576)）→ 既存のヒアリング・白黒ワイヤーの順の裏付け
- SNSの反応はいいのに説明会の申込が増えないときは、投稿を増やす前に導線を見る。対象者・得られる内容・料金・説明会の目的まで迷わず分かるか（[@Oshima_Ozlink](https://x.com/Oshima_Ozlink/status/2126510641426891200)）→ 既存のメッセージマッチ・料金を出すの裏付け
- イベントのLPは、どんな催しかの判断材料が大抵ファーストビューの数秒の印象しかないので、FVにこだわる（[@yishiguro8](https://x.com/yishiguro8/status/2126480136317149547)）→ 既存のFVの5〜7秒テストの裏付け

**LP・CTA・EFO**
- 自己紹介ではなく証拠をページの最初に置き、そのすぐ下に購入ボタン（[@renobandonix](https://x.com/renobandonix/status/2126775875710464315)、CVが3倍以上は自己申告）→ 既存の社会的証明・CTA位置の裏付け
- 広告の約束と着地ページが合っているか、条件は分かるか、オファーは見つかるか（[@KaleenaDarrow](https://x.com/KaleenaDarrow/status/2126717697916367103)）→ 既存のメッセージマッチの裏付け
- 送料は払ってもいいが、購入フォームを全部埋める前に教えてほしい（[@tanasiichuk8](https://x.com/tanasiichuk8/status/2126674330662617411)）→ 1件のため記録のみ（EC案件で総額を入力前に見せる話。既存の「料金を出す」に近い）
- 登録導線を監査したら/loginが404、5項目の購入フォーム、Googleログインなし。住所欄は税番号を入れたときだけ出すようにした（[@imsubhodeb](https://x.com/imsubhodeb/status/2126538943206490116)）→ 既存の「後から聞けるものは最初のフォームから外す」の裏付け

**BtoB**
- 料金ページに数字がなくデモ依頼しかなかったので、AIエージェントがそのツールを候補から外した（[@zy1912](https://x.com/zy1912/status/2126700506252824728)、返信・1件）／ログインしないと購入できない店ではAIの買い物エージェントが諦める、というa16zの実験の紹介（[@John_Dietrich1](https://x.com/John_Dietrich1/status/2126507733511778805)）→ 「AIエージェントが読める料金・導線」は11-18の「a11yがエージェントのUXになる」と同系統。受託の判断材料としてはまだ弱いので記録のみ。料金を出す点は既存ルールの裏付け

**アクセシビリティ**
- 困ったときのヘルプがページごとに違う場所にあると、見つけ直す手間を利用者に渡す。ページをまたいだ案内の並びも見直す（[@gyosan17](https://x.com/gyosan17/status/2126807806867312996)）→ WCAG 2.2の3.2.6（一貫したヘルプ）と一致するが1件で、LP1枚の案件では効きにくいので記録のみ
- 「入力エラーです」だけでは直す場所が分からない。該当項目と何が問題かを言葉にし、その説明が届いているかまで見る（[@gyosan17](https://x.com/gyosan17/status/2126683411335229533)）→ 既存の「エラー欄の赤枠には何が・どう直すかの文」の裏付け
- ユーザビリティとアクセシビリティは重なるが、片方を確認しても他方は済んでいない。説明文が分かりやすくてもキーボードだけで送信できなければ障壁は残る（[@xtrategy_app](https://x.com/xtrategy_app/status/2126617357153964084)）→ 既存のキーボード操作の行の裏付け

- 11-26に記録した「信頼性リンクをFV付近に」「vibe codingで作ったLPが計測を壊す」は、今回も2件目が出なかった
- 不採用：デザイン改善スキル・プロンプトの宣伝（@casuallycoded、@themahis、@Jeffar_AI など）、LP制作の受注告知、ゲーム・イベントの入力フォームなど無関係な投稿

## 2026-11-30 追加（定期見直し。2026-11-29 09:00〜11-30 09:00 JSTの投稿）

**AIっぽさ**
- 「AIっぽいデザイン、バレる9つのポイント」：紫と青のグラデーション、ガラス風カードとぼやっとした光、アイコン代わりの絵文字、意味のないバッジと英字、どの画面にも書ける言葉、極太で詰まった文字など（[@halukik_0520](https://x.com/halukik_0520/status/2127168254020112666)）→ 既存のAIっぽさ表の裏付け
- vibe codingのサイトは3秒で分かる：#6366F1の紫→藍グラデーション、UIの見出しに絵文字、中央揃え本文の同じカード3枚（[@FoundryVibe](https://x.com/FoundryVibe/status/2127145682465436121)）／みんながAIにLPのコピーを書かせ、どのヒーローも「ワークフローを加速」と同じ約束をしている（[@YilmazcimUyar](https://x.com/YilmazcimUyar/status/2127111343756988701)）→ 既存のAIっぽさ表・「どの画面にも書ける言葉」の裏付け
- 求人を見て会社のサイトに行き、AI感のあるホームページだと「詐欺案件では」と慎重になる（[@tsuzuri_life8](https://x.com/tsuzuri_life8/status/2126912567918604478)、1件・読み手側の声）→ 11-29の「AI製に見えると購入意欲が下がる」調査（中身未確認）と同じ方向。冒頭の「AIっぽさは信用を落とす」の裏付けとして記録
- AIで受託の準備をしてつまずいた点：最初の版がAIっぽいデザインだった、載せた実績の数字が自分のものではなかった、AIの「確認しました」が確認できていなかった（[@taka_ITcon](https://x.com/taka_ITcon/status/2126866116693860483)）→ 既存の「数字は実データと出典があるときだけ」「生成後の監査は別工程」の裏付け
- デザインの型を先に渡して図のAIっぽさを消すスキルの紹介（色1つ・線1px・影なし）（[@Rucyinthefire](https://x.com/Rucyinthefire/status/2127037362571997426)）→ 既存の「見本を見せる」の裏付け。ツール紹介のため割り引き

**情報設計・ヒアリング**
- 「いい感じに」「お任せします」のまま作り始めると相手と違う絵を描いたまま進む。デザインの前に判断基準を言葉にしてそろえる（[@joshinishiguchi](https://x.com/joshinishiguchi/status/2127035230448206286)）→ 既存のヒアリング・ブリーフの裏付け
- LPのAIプロトタイプは、ブランドのルールは最小限にして、フィードバックするペルソナやレビューの背景情報を厚くしたほうがよさそう、という試行の感想（[@17_3840](https://x.com/17_3840/status/2127063207403745363)、1件・問いかけ）→ 記録のみ

**LP・CTA・EFO**
- LPのファーストビューとLINE登録の特典内容が食い違うケースが多い。広告の訴求と着地のメッセージをそろえる（[@xeno_strategy](https://x.com/xeno_strategy/status/2126889198376394989)）→ 既存のメッセージマッチの裏付け
- 「お客様の声」を打ち直したテキストで並べただけでは申込につながらない（[@Sheeema_market](https://x.com/Sheeema_market/status/2126862485323935859)、別アカウントのまとめの紹介）→ 既存の「確かめられる社会的証明」の裏付け
- 複数選ぶならチェックボックス、1つだけならラジオボタン（[@kawai_design](https://x.com/kawai_design/status/2127009691746386325)）→ 基本の部品選びで、既存ルールの範囲

**BtoB**
- SaaSの料金を隠すとAI経由の流入を取りこぼす、ChatGPTは曖昧なフォームを飛ばす（[@itsscatto](https://x.com/itsscatto/status/2127065647792148838)、数字は出典不明の自己申告で、テンプレートの宣伝）→ 11-29の @zy1912・@John_Dietrich1 と同じ「AIエージェントが料金・導線で離脱」の系統。対処は既存の「料金の目安や決まり方を出す」と同じなので、ルールは変えず記録のみ
- 販売サイクル90日のSaaSで、広告の計測を30日のフォーム送信で止めない（[@jurefuzul](https://x.com/jurefuzul/status/2127123200513286210)）／BtoBのパイプラインの漏れはリード不足より引き渡し：フォーム送信から最初の営業接触まで、24時間担当者のいないリードの割合（[@iGhuriz](https://x.com/iGhuriz/status/2126918332112613655)）→ 既存の「商談化までを計測」の裏付け
- サイト内の日程調整ツールを別のツールに戻したら問い合わせが増えた（[@yohei_web](https://x.com/yohei_web/status/2127086892693041359)、1件・ツール固有）→ 記録のみ

**アクセシビリティ**
- 全盲でVoiceOverを使う立場から、企業のサイトやアプリで大事なのは見た目の美しさだけではない（[@oiken0802](https://x.com/oiken0802/status/2126873788117917929)）→ 既存のアクセシビリティ行の裏付け
- #777777は白地で4.47:1（AA不合格）、#767676は4.54:1（合格）。灰色の文字は目分量で選ばず測る（[@yiranchen461871](https://x.com/yiranchen461871/status/2126949384843616360)）→ 既存のコントラスト基準の裏付け
- フォームの項目順・独自ドロップダウン・インラインエラーを変えたら、PRの前にキーボードとスクリーンリーダーで壊れていないか確かめる（[@Hronaut](https://x.com/Hronaut/status/2127073002500051177)、ツール紹介）→ 既存のキーボード操作の行の裏付け

- 11-26に記録した「信頼性リンクをFV付近に」「vibe codingで作ったLPが計測を壊す」は、今回も2件目が出なかった
- 不採用：情報漏えいニュースのまとめ、講座・制作実績の告知、ゲームや表計算の入力フォームなど無関係な投稿


## 2026-12-01 追加（定期見直し。2026-11-30 09:00〜12-01 09:00 JSTの投稿）

**AIっぽさ**
- AIっぽいデザインの大半は見た目ではなく情報が整理されていないことが原因。見た目だけ直すスキルでは足りず、その画面で「何を見せ、何をさせるか」を決めてから作らせる（[@hideki_climax](https://x.com/hideki_climax/status/2127223649321259214)、Before/After画像つき）→ 冒頭の「AIっぽさは判断の欠如」と情報設計を先にする手順の裏付け
- AIっぽさを消すスキルの紹介：紫〜ピンクのグラデーション、背景に光るぼかし、同じ形のカード3つ、薄いグレーで読みにくい文字、スマホで表がはみ出す（[@mtp_works](https://x.com/mtp_works/status/2127355161471500372)、ツール紹介）→ 既存のAIっぽさ表の裏付け
- AIっぽい制作会社サイトの直し方：誰を助けるかを1行で、「フルサービス」をやめて具体的な提案を1つ、数字つきの事例、主ボタンは1つ、スライダーとチャットボットのポップアップをやめる（[@askvexo](https://x.com/askvexo/status/2127512196808671274)、宣伝寄り）→ 既存の主役1つ・主ボタン1つ・確かめられる実績・自動スライダーの行の裏付け

**情報設計・ヒアリング・ペルソナ**
- AIペルソナの検証：自分のサイトの検索データで、掲載順位が近い150組のCTRの勝ち負けをAIに当てさせると、属性を決めたペルソナでは正答率約4割でランダム（50%）以下。「その検索語を入れた本人」として5回聞いて平均すると約70%（[@hastur_kato](https://x.com/hastur_kato/status/2127394973347971348)、1件・個人の実験）→ 属性で作ったペルソナをAIに演じさせて判断する危うさの材料。11-30の @17_3840（AIプロトにペルソナ情報を厚く）とは逆向きなので、ルールは変えず記録のみ
- LPの改善をAIに頼むときは、いきなり改善案を出させず、先に「このターゲットが途中で離れる理由」を仮説として挙げさせる（[@RikkunKoritutyu](https://x.com/RikkunKoritutyu/status/2127313687346384898)、1件）→ 記録のみ。既存の「どの段階で落ちているかを特定してから直す」と同じ方向
- BtoBは情報収集・比較検討・商談・見積もり・稟議と段階があるので、コンテンツを作る前に営業が顧客から聞いていることを聞く（[@ReikoOhi92927](https://x.com/ReikoOhi92927/status/2127542611301073368)）→ 既存のヒアリング・BtoBの行の裏付け

**LP・CTA・EFO**
- 広告のフック「腰痛を治す」に対して着地ページが「Support Harness V2」だと2秒で離脱する（[@AbdalHamid_CRO](https://x.com/AbdalHamid_CRO/status/2127481667652551079)）→ 既存のメッセージマッチの裏付け
- 大きな約束→すぐ製品の具体→ヒーロー直後に社会的証明→機能の詳細、の順で信頼を先に示すLPの分析（[@1Aakib](https://x.com/1Aakib/status/2127327564008145240)）／FVの3秒テスト：何をするものか、誰のためか、次の一歩は何か（[@uxdesignbydhruv](https://x.com/uxdesignbydhruv/status/2127467632035287489)）→ 既存のFV 5〜7秒テスト・社会的証明の位置の裏付け
- 問い合わせフォームで離れるのは、項目が多い・何を書けばいいか分からない・同じことを2回聞いている、の3つ。止まった項目の手前を見直す（[@akiokondo1976](https://x.com/akiokondo1976/status/2127372178681135169)）／アクセスは多いのに問い合わせが伸びないサイトを解析したら、フォームの項目が多すぎて離脱していた（[@megumiya_ooura](https://x.com/megumiya_ooura/status/2127236591135408445)）→ 既存のフォーム行の裏付け
- 問い合わせフォーム経由の個人情報漏えいの通知を受けて、任意項目への入力は最小限にすると決めた、という利用者側の声（[@woodnote_org](https://x.com/woodnote_org/status/2127310846196080889)）→ 11-27に入れた「機微な自由記述を最初のフォームで必須にしない」と同じ方向の、読み手側の裏付け
- 月の広告費で相手を選ぶ代理店が、予約ページに条件を確かめる項目がなく合わない相手と30分の通話を重ねていた。5項目で40秒で分かったはず（[@usesetupp](https://x.com/usesetupp/status/2127394717696745930)、1件・自社の話）→ 既存の「リードの質を絞る質問は1問まで」で扱える範囲。記録のみ

**BtoB**
- Google広告の検索インサイトのレポートで、検索語・表示された広告・着地先と、GoogleのAIが合わせた・書いた・広げた分を分けて見られる。BtoBのリード獲得では毎週AI側を確認する（[@louiejancevski](https://x.com/louiejancevski/status/2127432761644339606)）→ 11-21に入れたAI Maxの着地確認の裏付け

**アクセシビリティ**
- デザインシステムの基本：コントラスト4.5:1以上、本文16px以上・行の高さ1.5倍以上、タップ領域44×44px以上、リンクは色と下線で示す、リキッドレイアウト（[@knishiumi1](https://x.com/knishiumi1/status/2127354545688969326)）→ 既存のコントラスト・タップ領域・色だけで伝えないの裏付け（タップ領域はWCAG 2.2 AAの24pxを最低限、44pxは目安として既存のまま）
- 「エラーは赤くしてあるから分かるはず」は通じない。赤と緑などが見分けにくい人がいる（[@uxdaystokyo](https://x.com/uxdaystokyo/status/2127281470708297969)）→ 既存の「色だけで意味を伝えない」の裏付け
- AIが入力欄を埋めるアプリでは、Tabで提案を確定させない（Enterで確定、Escで取り消し、Tabはフォーカス移動だけ）。キーボード利用者が意図せずAIの値を確定しないため（[@groundedui](https://x.com/groundedui/status/2127427461172412481)、1件）→ 記録のみ
- コントラストと文字サイズは公開後より最初のモックで直すほうが安い（[@k0r37k1](https://x.com/k0r37k1/status/2127409039508427045)）→ 既存の裏付け

- 11-26に記録した「信頼性リンクをFV付近に」「vibe codingで作ったLPが計測を壊す」は、今回も2件目が出なかった
- 不採用：情報漏えいニュースのまとめ、講座・制作実績・代行サービスの告知、ゲーム・くじ・医療の投稿など無関係なもの


## 2026-12-02 追加（定期見直し。2026-12-01 09:00〜12-02 09:00 JSTの投稿）

**AIっぽさ**
- GoogleのGeminiチームが11月10日に公開したAI向けデザインの手順書（google-gemini/demolab の gemini-frontend-design）は、「食」「工芸」の依頼でクリーム＋赤茶に寄る、暗い灰色＋紫の光、見出し上の小さな英字ラベル、順番でもないのに振る「01」「02」を避けるものとして挙げている。投稿者も生成りの背景＋明朝の大見出し＋小ラベル＋横並びカード3枚の試作を不採用にした（[@zoroya_llc](https://x.com/zoroya_llc/status/2127603632854224961)）。元のSKILL.mdで「手順でない限り見出しに01・02やローマ数字を振らない」を確認（https://github.com/google-gemini/demolab/blob/main/skills/gemini-frontend-design/SKILL.md）→ Step 6のeyebrowの行に「順番でもない01・02」を追加
- 「いい感じのLPを」ではなく「このサイトのFVをモデリングして余白と文字サイズを合わせ、色はオレンジ1色に」と、参考・合わせる所・絞るものまで伝える（[@ai_hacks_jp](https://x.com/ai_hacks_jp/status/2127885965180186914)）→ 既存のStep 5の2（見本と制約で渡す）の裏付け
- ECサイトのUIをAIで改善していて「AIっぽさ」は残るが、見る人には分かりやすいと喜ばれる。判断の軸はAIっぽいかより迷わず買えるか（[@sotoubayaCEO](https://x.com/sotoubayaCEO/status/2127714436945481763)）→ 既存のStep 6の注意（直す基準は読みやすさとCV）の裏付け
- AIっぽさを消すスキルやプロンプトが出回っても、根本は似通ったデザインかどうか。自前のデザインパターンを持つ（[@Bright_Black_1](https://x.com/Bright_Black_1/status/2127574558089826479)）／AIっぽいUIを見つけて直すオープンソースのスキルが「anti-slop」という分野になりつつある、という紹介（[@Ldataengineer](https://x.com/Ldataengineer/status/2127896308581036241)）→ 冒頭の「禁止リストだけでは新しいAIっぽさになる」と同じ方向。記録のみ
- AIっぽいデザインのバレる9つのポイント（[@halukik_0520](https://x.com/halukik_0520/status/2127711815799103515)、自作スキルの宣伝で割り引き。画像の中身は未確認）→ 記録のみ

**技術（AIで組んだLP）**
- vibe codingで作ったLPはブラウザではきれいでも、全体をJavaScriptで描画しているとリンクのプレビューが空のカードになり、多くのクローラーには空のdivしか見えない。マーケティング用のページはサーバー側で描画し、公開前に一度ソース表示を見る（[@ssanri](https://x.com/ssanri/status/2127905286354559453)）→ 11-26に記録した「vibe codedのLPが計測を壊す」（@ArijanJanes）と同じ「ブラウザでは見えない壊れ方」として、Step 7の375pxの行に公開前の確認を追加

**情報設計・ヒアリング**
- 行政サイトは担当部署・制度で分類するが、市民は自分の困りごとで探す。整理することと見つけやすくすることは違う（[@wxyzxzd7](https://x.com/wxyzxzd7/status/2127671677756887395)）→ 既存のStep 1「好みより困りごと」・読み手起点の構成の裏付け
- ペルソナは本来インタビューから作るが、実務ではコストから仮説ペルソナも多い。AIペルソナは置き換えではなく、意思決定に要る精度と検証コストで使い分ける（[@althyphen](https://x.com/althyphen/status/2127773087685017783)）→ 12-01に記録したAIペルソナの話と同系統。記録のみ
- LP制作が止まる原因でいちばん多いのは原稿待ち。ヒアリング時点で決めておく（[@haconiwadesign7](https://x.com/haconiwadesign7/status/2127725900229931376)、1件）→ 記録のみ
- AIでデザイン案を3つ出して選んでもらう。「この2つの間くらい」から直す（[@yuta_ai_web](https://x.com/yuta_ai_web/status/2127734973855682761)）→ 既存のStep 8（複数案を判断軸つきで）の範囲

**LP/CVR**
- AIにLPの改善点を聞くと10個ほど返るが、全部直すと訴求がぼやける。まずFVと問い合わせ導線の2つ（[@shin_shin0322](https://x.com/shin_shin0322/status/2127720684659060900)）→ 既存のStep 5の4（直しは効く2〜3個に絞る）の裏付け
- 広告文・バナー・LPのFVが同じ相手に同じ価値を伝えているかを確かめる（[@kenma724](https://x.com/kenma724/status/2127908102737445342)）→ 既存のメッセージマッチの裏付け
- LP改善はユーザーが迷う理由（情報不足・価格の不安・フォームの面倒さ）を減らすこと。ヒートマップは仮説を立てる手段（[@ryotasa06056515](https://x.com/ryotasa06056515/status/2127690918652186838)）／FVの各要素は、クリックを求める前に何をするものか・誰向けかに答える（[@priyanshuscale](https://x.com/priyanshuscale/status/2127779759488733316)）→ 既存の裏付け
- ボタンのパルス・シャイン以外にもアニメーションをつけたABテストでCVRが落ちた（[@testo_tara](https://x.com/testo_tara/status/2127808966650659178)、1件・自己申告）→ 記録のみ。既存の「モーションはブランドの理由があれば可」のまま
- CVRのテストは、ページが良くなったからではなく来た人が変わったから勝つことがある（[@devbasu](https://x.com/devbasu/status/2127855481624363404)）→ 既存のStep 8（前後比較だけで効いたと決めない）の裏付け

**EFO**
- 問い合わせフォームがスマホで最後まで送れるか。予算未定なのに必須、エラーの直し方が不明。人が受信まで確かめる（[@kawa24t](https://x.com/kawa24t/status/2127567492755435769)、自分のnoteの告知）／会社名・住所2行目・電話は要る場合だけ（[@mizostoreforge](https://x.com/mizostoreforge/status/2127868181272305924)）→ 既存のフォーム行・「スマホから1件送る」の裏付け

**BtoB**
- 価格がサイトにないと電話するしかなく、多くの買い手はしない（[@tanuj_xyz](https://x.com/tanuj_xyz/status/2127676833986727968)、数字は出典不明）→ 既存の「料金の目安を出す」の裏付け
- BtoBの行動科学：オンラインの文章の大半は流し読みされる前提で削る（[@100inc_HubSpot](https://x.com/100inc_HubSpot/status/2127908860006465560)、イベントのレポート告知）→ 既存の流し読みテストの裏付け

**アクセシビリティ**
- 固定ヘッダーやCookieバナーがキーボード操作中のフォーカスを隠すことがある（WCAG 2.2の2.4.11/2.4.12）（[@UNTIC_BLOG](https://x.com/UNTIC_BLOG/status/2127605565841174827)、1件・自社記事）→ 記録のみ。2件目が出たらStep 6のフォーカスの行に入れる
- AIで作ったサイトでよく見る不足：名前のないアイコンボタン、プレースホルダーだけの入力欄、薄いグレーの文字、キーボードで閉じられないモーダル。公開前にTabとEnterだけで試す（[@nextstepsvibe](https://x.com/nextstepsvibe/status/2127840404209127823)）→ 既存のアクセシビリティ行がそのまま当てはまる
- 200%拡大で崩れない、コントラスト4.5:1、主要な写真のalt、大事な情報は画像ではなく文字で（[@Zeroneintl](https://x.com/Zeroneintl/status/2127863913186275544)）／価格の「円」など小さい文字のコントラスト（[@yama_plugins](https://x.com/yama_plugins/status/2127580879103094940)）→ 既存の裏付け

- 11-26に記録した「信頼性リンクをFV付近に」は今回も2件目なし
- 不採用：漏えいニュースのまとめ、ゲーム・アニメの「ペルソナ」、制作受付・講座・代行サービスの告知など無関係なもの



## 2026-12-03 追加（定期見直し。2026-12-02 09:00〜12-03 09:00 JSTの投稿）

**AIっぽさ**
- AIっぽい見た目を直すスキル4つを同じお題で比べたら、1つは逆にAIっぽくなった（[@yutafuru](https://x.com/yutafuru/status/2127994987501539458)、自分の記事の告知）→ 既存の「禁止リストを守るだけでは新しいAIっぽさになる」の裏付け
- 「いい感じにして」と頼むとAIは平均値を出す：白背景に紫グラデーション、角丸＋枠線のカード3枚横並び、虹色の棒グラフ（[@okbokb82](https://x.com/okbokb82/status/2128110264344351193)）／紫グラデーション、浮いたガラス風カード3枚、既定の余白、視覚的な階層がない（[@shaka_cx](https://x.com/shaka_cx/status/2127930047784792473)、自作キットの宣伝）→ 既存のAIっぽさ表の裏付け
- LPの見た目は良くなっても、文章や構成にAI感が残る（[@Ryota_Hazama](https://x.com/Ryota_Hazama/status/2128039243696291885)）／サイトの言葉まわりのAI感でチープに見える（[@purin__design](https://x.com/purin__design/status/2128098603914989679)）→ 既存の文言のAIっぽさの裏付け
- 削ぎ落としたデザインが好みだと、自作でもAIっぽく見えることが増えた（[@zerry_furai](https://x.com/zerry_furai/status/2127934282626990504)）／AIっぽいデザインは若い人ほど興ざめし、年配の決裁者には受けがよいことがある（[@ksuzumura](https://x.com/ksuzumura/status/2128152689318277284)、1件）→ 記録のみ。読み手と決裁者の評価がずれる可能性として覚えておく
- 選択肢をタップして次の問いに進んだとき、前の選択肢の位置にフォーカスが残る（[@mikt0427](https://x.com/mikt0427/status/2127973250085110182)、1件）→ 記録のみ

**LP/CVR**
- LPの仕事は「何をしているか」と「なぜこちらがよいか」を明らかにすること。説明できていない文章はデザインでは救えない（[@aarondelasy](https://x.com/aarondelasy/status/2128191718852010269)）→ 既存の「CVを動かすのは構成・論理」の裏付け
- 広告「5分で夕食」→LP「1998年から手作り」はメッセージのずれ。LPは広告が始めた会話の続きにする（[@ecomlab05](https://x.com/ecomlab05/status/2127987393190044002)）／CTR改善後に購入が減ったら広告の訴求とLPの期待値のずれを疑い、訴求別にCTR→LP到達率→購入CVRを追う（[@LUCENA_media](https://x.com/LUCENA_media/status/2127960957616083186)）→ 既存のメッセージマッチの裏付け
- 見出しはゼロから書かず、顧客レビューなどの調査から見つける（[@paddymedia](https://x.com/paddymedia/status/2128086381100429523)）→ 既存の「読み手の言葉を使う」の裏付け
- 最初に見えるボタンを「選ばれる理由」→「今すぐ申し込む」にして成約率約3.2倍の例（[@microcopy_org](https://x.com/microcopy_org/status/2128091055258009740)、数字は出典不明）→ 既存のCTA文言の裏付けにとどめる

**EFO**
- 問い合わせフォームは、入力を始めた人が最後まで送れたかを見て、動かなければどの欄で離脱しているかを見る（[@Rachel_hkz](https://x.com/Rachel_hkz/status/2128012054552625248)）→ 既存のStep 8の裏付け

**アクセシビリティ**
- テンプレートを選ぶ前に、最初のTabでスキップリンク、固定ヘッダーにフォーカスが隠れない、24×24pxのタップ領域、320pxで横スクロールしない、を試す（[@thepixel_dev](https://x.com/thepixel_dev/status/2128111947631436013)）→ 12-02の @UNTIC_BLOG に続く2件目。WCAG 2.2の2.4.11とも一致するので、Step 6のフォーカスに追記
- マウスを外して登録を最後まで通す。各段階でフォーカスが見えるか、空で送信したらフォーカスがエラーへ移るかは自動チェックでは分からない（[@GoQaai](https://x.com/GoQaai/status/2128172341632852458)）／コントラストは本文4.5:1、大きい文字3:1、アイコン・ボタン・入力欄の枠3:1、薄いグレーのプレースホルダーは落ちやすい（[@uptura](https://x.com/uptura/status/2128119492786135256)）→ 既存の裏付け
- Google Chromeチームが、AIのWeb開発で失敗しやすい10領域と公式スキル「Modern Web Guidance」を公開したという紹介（[@masato_ai_log](https://x.com/masato_ai_log/status/2128106235987923248)、元資料は未確認）→ 記録のみ

- 不採用：制作受付・案件募集・イラスト依頼の営業、AIO/LLMO調査のプレスリリース、資料請求アフィリエイトなど無関係なもの


## 2026-12-04 追加（定期見直し。2026-12-03 09:00〜12-04 09:00 JSTの投稿）

**AIっぽさ**
- AIっぽさを検査するツールで指摘が87件→0件になっても、測れるのは禁止事項を守れたかだけ。最後は人の目で見る（[@nonlabo_jp](https://x.com/nonlabo_jp/status/2128537966599700573)、自分の有料記事の告知）→ 既存の「禁止リストを守るだけでは新しいAIっぽさになる」「Lighthouse等の自動スコアだけで合格にしない」の裏付け
- 昔のデザイン、最近はやりの型、モデルごとにありがちな配色と文言を並べ、AI以降いろいろなデザインがありふれたものになった（[@ddmonyai](https://x.com/ddmonyai/status/2128300210074034600)）／AIのデザインがAIっぽく見えるのは「綺麗に揃いすぎている」、人の手の揺れがないからでは（[@tetsu_linkc19](https://x.com/tetsu_linkc19/status/2128323346190491844)、個人の感想）→ 既存のAIっぽさ表の裏付け。後者は1件のため記録のみ
- AIっぽさを除くデザインスキル（Impeccable、UI UX Pro Max、Hallmark、unslop系など）の紹介が多数（[@ronin_unbound](https://x.com/ronin_unbound/status/2128407641588425100)、[@samuelbushii](https://x.com/samuelbushii/status/2128508141612519484)、[@piske_cc](https://x.com/piske_cc/status/2128631223392362629) ほか）→ 紹介のみ。既存の「AIっぽさ除去スキルの出力も広まれば型になる」の注意どおり、使っても案件固有の材料を入れる

**情報設計・ヒアリング**
- サイト制作の流れは、ヒアリング（目的・お客さん像）→構成づくり（何をどの順で伝えるか）→デザイン。②に時間をかける（[@takumi_sano_dev](https://x.com/takumi_sano_dev/status/2128459242277318711)）→ 既存のStep 1〜3の順番の裏付け
- アンケート型LPで、設問を「聞きたいことの順」からユーザーの悩みの順に組み直したらCVRが改善（[@hiroki_muraoka](https://x.com/hiroki_muraoka/status/2128332718627045864)、返信・自己申告）→ 記録のみ（1件）

**EFO・CTA**
- フォームの項目を減らしても送信数が変わらないときは、フォームの手前を疑う。「資料ダウンロード」のボタンの先が問い合わせフォームなら、入力しやすくしても送信率は上がらない（[@getsutora](https://x.com/getsutora/status/2128436580532564093)）→ 記録のみ（1件）。ボタンの文言と押した先の中身が一致しているか、は2件目が出たらStep 7のCTA行に入れる
- 問い合わせフォームに10項目。会社が知りたい情報と、顧客が今伝えたい情報は違う（[@KazumasaW0331](https://x.com/KazumasaW0331/status/2128419217661997393)）／まずは名前・連絡先・内容の3つから、足りなければ後から足す（[@tribalworks](https://x.com/tribalworks/status/2128325853280952580)）→ 既存のフォーム行の裏付け
- BtoB SaaSで、メール認証を挟む長い導線をやめ、あえて入力項目を増やしたらCVR約3倍・CPA約3分の2（[@Anagrams_inc](https://x.com/Anagrams_inc/status/2128625354600501757)、自社事例の告知・自己申告）→ 既存の「BtoBで項目を足すか削るかは、営業が後で使うかと離脱の兼ね合いを先に決める」の範囲。数字は使わない
- 確認画面は入力ミスを防げる一方、送信前の離脱もある。つけない代わりに送信前の確認チェックボックスを置く（[@sevendesign2010](https://x.com/sevendesign2010/status/2128353648090755224)、制作会社の宣伝）→ 記録のみ（1件）
- BtoBのCROはフォームの送信数ではなく、営業が受け入れた商談で測る（[@PlanConversion](https://x.com/PlanConversion/status/2128628775701164433)、自社の宣伝）→ 既存のStep 7の「商談化まで追う」の裏付け

**アクセシビリティ**
- ブランドカラーを確かめたら、ティールのリンクが3.2:1、オレンジ地に白文字のボタンが3.0:1でWCAGの4.5:1を下回っていた（[@ASTGLdev](https://x.com/ASTGLdev/status/2128549912182739198)）→ 既存のコントラストのルールの裏付け

- 不採用：制作実績・講座・セミナーの告知、ゲームの「ペルソナ」、情報漏えいのまとめ、医療・歯科の広告など無関係なもの

## 2026-12-05 追加（定期見直し。2026-12-04 09:00〜12-05 09:00 JSTの投稿）

**AIっぽさ**
- Claudeに書き出させたWebサイトは、AIイラストのように「なんかAIっぽい」。調整なしで使うとダメ（[@07__10](https://x.com/07__10/status/2128712535742538175)）／AIっぽくないデザインを作るカスタムスキルを入れたら、AIっぽいデザインが出てきた（[@gothinMikkumiku](https://x.com/gothinMikkumiku/status/2128754210191872071)）→ 既存の「AIっぽさ除去スキルの出力も型になる」の裏付け
- 外注先のAIデザインの見分けポイントとして「異様に均一な余白」など（[@kazm_n18](https://x.com/kazm_n18/status/2128685226549448885)）→ 既存のAIっぽさ表の裏付け
- AIが作ったラフは情報が重複しているところが多く作り直しになるので、デザイナーにはワイヤーフレームで渡す（[@pei_kooo](https://x.com/pei_kooo/status/2128693239603667380)）→ 既存の「同じ情報を2か所に出さない」「ワイヤーで合意してからビジュアル」の裏付け
- 同じ横並び3カードのテンプレでも、印象は「どの色が広い面積を占めるか」で決まる（[@tayaworks](https://x.com/tayaworks/status/2128810827621019881)）→ 既存の「中立色8〜9割」の裏付け

**情報設計・ヒアリング**
- ChatGPTに作らせるとき、最初から「おしゃれに」と言わず、事業内容・ターゲット・目的→掲載要素→ワイヤー→デザインの順で（[@webcare_jp](https://x.com/webcare_jp/status/2128685739185483814)）／発注前にターゲット・伝えたいメッセージ・NGテイストを言語化しておく（[@kirakira_hidak](https://x.com/kirakira_hidak/status/2128687325324410930)）→ 既存のStep 1〜5の裏付け
- LPのコピーはサポート問い合わせやインタビューの中にある。顧客の言葉をそのまま使う（[@idemi181](https://x.com/idemi181/status/2128921527358042563)）→ 既存のヒアリング項目「お客様がよく使う言葉」の裏付け

**BtoB・CTA・EFO**
- BtoB設備のサイトで、業界ごとに問い合わせ前に確かめたいことが違うのに、全員が同じ道で同じフォームへ。「とりあえず見積もり」ばかり来るのは、確かめたいことを確かめられなかった人が多いから（[@webcompany_jp](https://x.com/webcompany_jp/status/2128680105572700348)、[@webcompany_jp](https://x.com/webcompany_jp/status/2128695035055022560)、制作会社の発信・同じ作者の2件）→ 記録のみ
- 「料金はお問い合わせください」のBtoBサイトが、AIによる比較検討のリストから外され始めている（[@arata_it](https://x.com/arata_it/status/2129000757940887810)）→ 既存の「料金の目安を出す」の裏付け
- 「click here」が3つ並ぶと行き先が分からない。リンクの文言を「植え付けカレンダーをダウンロード」のように行き先そのものにする（[@Postrexhq](https://x.com/Postrexhq/status/2128967617448673509)）→ 12-04の [@getsutora](https://x.com/getsutora/status/2128436580532564093)（「資料ダウンロード」の先が問い合わせフォーム）と合わせ、Step 7のCTA行に「文言と押した先の一致」として追加
- 必須は名前と連絡先だけに絞り、入力例を添える（[@i_wata02](https://x.com/i_wata02/status/2128820917090361532)）→ 既存のフォーム行の裏付け
- BtoBは指名検索だけでは変化が見えにくいので、フォームの「きっかけ」欄と商談での「なぜうちに？」を見る（[@vizlabo2025](https://x.com/vizlabo2025/status/2128979002006372663)）→ 見送り（11-27以降の「どこで知ったか」欄と同じ理由）

**アクセシビリティ**
- AIエージェントがカードの編集・削除ボタンを見つけられなかった。ホバーしたときだけ出るボタンで、スクリーンショットにもアクセシビリティツリーにも現れない（[@okshubhh](https://x.com/okshubhh/status/2128749666242335010)）→ 記録のみ（1件）。キーボード・タッチでも同じ問題になる
- AIで5分で作った決済ページを、マウスなしで最後まで通せるか（フォーカス・エラーの読み上げ・入力値が消えないか）（[@reercetin](https://x.com/reercetin/status/2128678177308594521)）／自動スキャンはコントラストやalt欠落は拾えても、altが「image123」かは分からない。キーボードとスクリーンリーダーで人が確かめる（[@resilinker](https://x.com/resilinker/status/2128897457991888918)）／テストがボタンを押せても、キーボードでは届かないことがある（[@karlgroves](https://x.com/karlgroves/status/2128849495081291780)）→ 既存のアクセシビリティ行の裏付け
- 全盲のVoiceOver利用者から、AIで画面を説明できても操作できるとは限らず、重要な情報を画像だけで出すと読み間違える（[@oiken0802](https://x.com/oiken0802/status/2128776336051253274)）→ 既存のalt・ボタン名の裏付け
- WCAGのコントラスト比は適合の基準、APCAは読みやすさを見る補助として使い分ける（[@walebuilds_](https://x.com/walebuilds_/status/2128807332482019405)）→ 記録のみ（1件）

- 不採用：AIデザインスキル・新モデルの紹介、講座の受講報告、制作実績の告知、フォームとは無関係な問い合わせの話題


## 2026-12-06 追加（定期見直し。2026-12-05 09:00〜12-06 09:00 JSTの投稿）

**AIっぽさ**
- 街のポスターや広告がAIっぽく見えるのは、写真も文字もきれいなのに全部が主張しているから（[@komakichi_ai](https://x.com/komakichi_ai/status/2129034354722787654)）／チラシやLPに得意なことを全部同じ大きさで載せると、何がいちばん得意か伝わらない。来てほしい人を決めて優先する（[@sowmo_office](https://x.com/sowmo_office/status/2129138723908456843)）→ 既存の「全部が主役」「主役を1つ」の裏付け
- Anthropic公式のfrontend-designスキルが、避ける目印として「クリーム色の背景に赤茶の差し色」などを挙げている（[@kurono_ai_ura](https://x.com/kurono_ai_ura/status/2129048132725948720)）／Claudeで作ったアプリはInter・紫→青グラデ・カードの入れ子で同じに見える（[@0xCortexq](https://x.com/0xCortexq/status/2129362432569000013)）／紫→ピンクのグラデ、光る背景、同じカード3枚（[@Ldataengineer](https://x.com/Ldataengineer/status/2129338293871608207)）→ 既存のAIっぽさ表と「新しいAIっぽさ」の裏付け
- タブ1つに緑のリング・オレンジの点・「working」の文字。1つの状態に3つの信号、余白もばらばら（[@esajuhana](https://x.com/esajuhana/status/2129338071665594633)）→ 既存の「状態色は1色1意味」の裏付け
- AIを使っていないであろうポスターも、AIっぽく見えるようになってきた。デザイナーがAI的なデザインに引っ張られているのでは（[@douran](https://x.com/douran/status/2129041080587084065)、推測）→ 記録のみ
- LPのワイヤーで、AIに先にたたき台を作らせると、それが基準になってしまう（[@SHElikes_kieh](https://x.com/SHElikes_kieh/status/2129188188350746723)、学習中の記録・1件）→ 記録のみ。既存の「見本を見せる」「先に構成を決める」と同じ方向
- デザイン生成モデルでLPを3案作ると、数字は仮のサンプルが入るので実データに差し替える（[@ResearchTamasan](https://x.com/ResearchTamasan/status/2129132642494976079)）→ 既存の「数字は実データと出典があるときだけ」の裏付け

**情報設計・LP/CVR**
- AIで数分でLPは作れても「問い合わせが来ない」は昔から同じ。スマホのFVで誰向けか3秒で分からない、表示が重い、など（[@GESTALT4](https://x.com/GESTALT4/status/2129186523526443224)）→ 既存のStep 7の裏付け
- 離脱率の高いブロックではなく、その直前で見込み客の期待とどんなズレが起きたかを見る（[@daisuke_hiraoka](https://x.com/daisuke_hiraoka/status/2129184044420333715)）／クリックは取れて申込が少ないならLPの途中、クリックが少ないなら画像と見出し（[@eru_wedad](https://x.com/eru_wedad/status/2129185453014237541)）→ 既存の「どの段階で落ちているか」の裏付け
- 広告の表現と記事LPの冒頭をつなげる（[@RikkunKoritutyu](https://x.com/RikkunKoritutyu/status/2129112392521170992)）／バナーとLPのFVの約束のずれ（[@kinryu_ec755](https://x.com/kinryu_ec755/status/2129014017914241223)）／広告とLPでメッセージと雰囲気を揃える（[@anuenueisland](https://x.com/anuenueisland/status/2129095828560359774)）→ 既存のメッセージマッチの裏付け

**BtoB・EFO**
- 法人向けの問い合わせフォームで、会社名のあとに予算・決裁者・導入時期。相談の段階では決まっていないこともある（[@Avrencal](https://x.com/Avrencal/status/2129080084862468123)）→ 既存の「リードの質を絞る質問は1問まで」の裏付け
- モックの段階で問い合わせフォームの項目も先に見せる。送る側の負担はデザインより先に決める話（[@ai_venture_lab](https://x.com/ai_venture_lab/status/2129006827186639006)、制作者の発信・1件）→ 記録のみ。2件目が出たらStep 3のすり合わせへ
- 項目を見直すとき「聞いたからには使う」前提にして、回答をAIで要約して担当に渡す（[@jiu_zuo89646](https://x.com/jiu_zuo89646/status/2129146544503107712)、1件）→ 記録のみ
- 問い合わせフォームを自分のスマホで送信してみる。必須項目・エラーの直し方・完了表示・通知メール（[@systemadmi_n](https://x.com/systemadmi_n/status/2129168909135937795)）→ 既存の確認画面・完了画面の行の裏付け
- フォームのクリックは成果ではない。送信成功のイベントで計測する（[@ArifulIslamCSE](https://x.com/ArifulIslamCSE/status/2129078299637022817)）→ 12-02に入れた「計測イベントが実際に発火するか」の裏付け
- BtoBのリード広告は、クリエイティブより着地先のほうが効くことが多い。Metaのリードフォームと自社LPで比較中（[@merrills](https://x.com/merrills/status/2129215699222425623)、テスト中・結果未公開）→ 記録のみ
- 屋根工事の27サイトで、タップで電話は26、スマホで2.5秒以内に主要な中身が出たのは3（[@WaheedZen](https://x.com/WaheedZen/status/2129325209429868564)、調査の紹介・中身未確認）→ 既存の「表示が速い」の裏付け

**アクセシビリティ**
- 報告書に署名する前に、自社サイトでキーボードだけで買い物をしてみる（[@invinci_inc](https://x.com/invinci_inc/status/2129206921932546091)）→ 既存のアクセシビリティ行の裏付け

- 不採用：AIデザインスキル・リポジトリ・生成モデルの紹介（数値つきのベンチマークは自己申告）、講座・制作実績・サービスの告知、フォームと無関係な問い合わせの話題


## 2026-12-07 追加（定期見直し。2026-12-06 09:00〜12-07 09:00 JSTの投稿）

**AIっぽさ**
- AIで作ったサイトのAIっぽさを消すときに見るところ：金額が「◯円〜」だけで終わっていないか、同じ写真の使い回し、書体の混在、セクションが詰まって息苦しくないか（[@Deisuke_maeda](https://x.com/Deisuke_maeda/status/2129556416159768686)）→ 既存のAIっぽさ表・料金の行の裏付け
- 自分のサイトからAIっぽい要素を外した：チップ、タグ、「01・02」の番号、ばらばらの文字組み、余計なボタン、重複した情報（[@AdamSzaloczi](https://x.com/AdamSzaloczi/status/2129664231960383994)）→ 12-02に入れた「順番でもない見出しの番号」の裏付け
- 暗い背景の次は、ベージュの背景＋セリフ体がAIの定番になった（[@kath3rinej](https://x.com/kath3rinej/status/2129689457435836813)）→ 既存の「新しいAIっぽさ」の例（くすんだベージュ＋セリフ体）の裏付け
- 営業の資料作成で生成AIを使う人の不満の3位が「生成AIっぽいデザインになる」（[@HorishitaKyohei](https://x.com/HorishitaKyohei/status/2129667213313667081)、調査の紹介・資料の話）→ 記録のみ
- AIで作ったデザインをそのままトレースして完成にはしない。FVの情報設計は人が考える（[@nocodestyle](https://x.com/nocodestyle/status/2129713608796074226)）→ 既存の作る順番の裏付け

**情報設計・LP/CVR・ヒアリング**
- LPは見た目より「なぜこの順番・この言葉か」を説明できる構造設計（[@natsu_aiaiai](https://x.com/natsu_aiaiai/status/2129523760596459762)）／売れるかはリサーチで決まる。訴求がずれていれば作り込んでも刺さらない（[@ryo_mktg](https://x.com/ryo_mktg/status/2129518491413733420)）→ 既存の考え方の裏付け
- 要望をそのまま受け取らず、条件や目的を一緒に整理する（[@creativemento](https://x.com/creativemento/status/2129410820262257129)）／「何を作るか→何のためか→どう実現するか」の順で聞く（[@saemukai_design](https://x.com/saemukai_design/status/2129403202378592668)）→ 既存のヒアリングの裏付け
- 結果のビフォーアフターに加えて、そこに至る過程のビフォーアフターも見せる（[@yama81627](https://x.com/yama81627/status/2129492042502058276)、学習中の分析・1件）→ 記録のみ
- 広告で約束した割引がLPのFVに見えない（[@devevangelist](https://x.com/devevangelist/status/2129682933485367297)）→ 既存のメッセージマッチの裏付け
- Googleがランディングページの上に重ねるバナーを既定でオンにするという話題に、スマホでFVの見出しとCTAが押し下げられるという懸念が複数（[@kretoio](https://x.com/kretoio/status/2129584680374513804)、[@shiyam_kashfiq](https://x.com/shiyam_kashfiq/status/2129580670561181763)）→ 記録のみ。元の発表は未確認

**BtoB・EFO**
- 購入で離脱する定番は、項目の多さ、送料が後から出ること、ゲスト購入がないこと（[@ronitbuildsweb](https://x.com/ronitbuildsweb/status/2129701113893106063)）→ 11-29の @tanasiichuk8 と合わせて2件。Step 7のマイクロコピーの行に「総額を入力より前に」を追記
- 入力欄が「相手」だけだと誰の名前か迷う。入力する人が迷わない欄名に（[@jim_app_x](https://x.com/jim_app_x/status/2129721045649146144)）／番地の欄の直下に先回りの一言を置いて誤入力を防ぐ（[@ideamans](https://x.com/ideamans/status/2129697711691821540)）→ 既存のラベル・エラーの行の裏付け
- 価格を隠すBtoBサイトはAIの比較から外される。目安価格や導入条件を先に出す（[@KenySyukatsu](https://x.com/KenySyukatsu/status/2129604617038385299)）→ 既存の「料金の目安を出す」の裏付け

**アクセシビリティ**
- 固定のナビをすりガラスにするなら、いちばん明るい写真の上でコントラストを確かめる（[@chrisjessdy](https://x.com/chrisjessdy/status/2129705512371659058)、1件）→ 記録のみ
- ホームページの平均エラーは56.1件、低コントラストが83.9%、ラベルのない入力欄が51%（[@primocollab](https://x.com/primocollab/status/2129470965360808086)、調査の紹介・出典未確認）／ストアの56%が低コントラスト、45%が名前のないリンク（[@neologiks](https://x.com/neologiks/status/2129646164907888878)、出典未確認）→ 既存のアクセシビリティ行の裏付け
- 障害のある方や高齢の方に実際に操作してもらう。ツールや基準だけでは見えない課題がある（[@CULUMU_Design](https://x.com/CULUMU_Design/status/2129502872073015635)）→ 既存の「最後は人の目」の裏付け

- 不採用：デザイン特化モデル「Juice-1」などの紹介（「AIっぽさのないページ92%」は開発元の自己申告）、プロンプト集・リソース集、講座・制作代行の告知、スワイプ型LPの数値つき事例（自己申告）



## 2026-12-08 追加分（2026-12-07 08:50〜12-08 09:00 JST、X 約230件を確認）

**AIっぽさ**
- AIにサイトを作らせるとき、同じ依頼で足す物だけ変えて5通り比べ、いちばん効いたのは「お手本のサイトを渡す」（[@Andante_liberal](https://x.com/Andante_liberal/status/2129844390155935925)）／vibe codedに見えたLPに、好きなサイトのスタイルを参考として渡して作り直させた（[@kail_designs](https://x.com/kail_designs/status/2129891876107084097)）→ 既存のStep 5「見本を見せる」の裏付け
- AIで作ったサイトが紫になるのは、Tailwindの既定色とLLMの仕組みのせい（[@hsyvy](https://x.com/hsyvy/status/2129827909699547405)）／紫グラデ・キラキラアイコン・「AI-powered copilot」の見出しで埋もれる（[@jatinthakur009](https://x.com/jatinthakur009/status/2129892343079981202)）→ 既存のAIっぽさ表の裏付け
- AIっぽさはセンスではなく伝え方の問題（[@ChesterLee14](https://x.com/ChesterLee14/status/2129962136071717342)、ツール告知を含む）→ 既存の裏付け

**LP・CVR**
- 創業者のLPで毎回直す4点：3秒で分かる見出し、FVに実際のプロダクト画面、主CTAは1つ、スマホで速い表示（[@buildwithzak](https://x.com/buildwithzak/status/2130010148433543488)）／見出しで何をして何が得られるか、証拠を随所に（[@evanseech](https://x.com/evanseech/status/2130029656694784269)）→ 既存のStep 7の裏付け
- BtoB SaaSは広告と営業はそこそこでも、リードから商談への段で落ちている（[@DrifLotfi](https://x.com/DrifLotfi/status/2129916220770066823)）→ 既存の「商談化まで追う」の裏付け

**BtoB・EFO**
- BtoBの広告は、クリックしてすぐ問い合わせる人はほとんどいない。一度帰って社内で相談してまた来るので、初回で決めてもらう前提で作らない（[@tsuginote_kouza](https://x.com/tsuginote_kouza/status/2129880597048824093)）→ 既存の「手前の一歩を用意する」の裏付け
- 7年前に3社共同で出したBtoBサイトチェックリストの最新版（[@sogitani_baigie](https://x.com/sogitani_baigie/status/2129780431717634465)）→ 記録のみ。チェックリストの中身は未確認
- iPhoneのSafariは文字が16px未満の入力欄をタップすると画面を拡大する。入力欄を16px以上にし、拡大禁止の設定で止めない（[@pozojorge](https://x.com/pozojorge/status/2130004161299120259)、[@Designesy](https://x.com/Designesy/status/2129981435377299821)、過去分として [@iutech_jp](https://x.com/iutech_jp/status/2108029619727401108)、[@tenkabu_jp](https://x.com/tenkabu_jp/status/2114552599789629563)、[@BuiltByCA](https://x.com/BuiltByCA/status/2120701865927254377)）→ 複数の実務者が同じ直し方を挙げており、Step 7のフォームの行に追記
- 入力中にその場で誤りを知らせる（[@MaziarMoradpour](https://x.com/MaziarMoradpour/status/2129921659729477908)、1件）→ 記録のみ

**アクセシビリティ**
- コントラストは四捨五入しない。白地の#777は約4.48:1で4.5:1に届かない（[@0x99M](https://x.com/0x99M/status/2129893711651786986)、ツール告知を含む／[@alekdobrohotov](https://x.com/alekdobrohotov/status/2122807153152970962)、[@HermosoAI](https://x.com/HermosoAI/status/2120547136215318567)）→ 3件。Step 6のコントラストの行に追記
- デザイン特化モデルで作ったページ23件のうち、12件が:focus-visibleなし、10件が16px未満の入力欄、21件がaxe-coreのWCAG 2.2 AAで不合格（[@Designesy](https://x.com/Designesy/status/2129981435377299821)、投稿者の調査）／エージェントにはデザイントークンとCIでのa11yチェックが要る（[@blockforge_ui](https://x.com/blockforge_ui/status/2129877498121076839)）→ 既存の「自動スコアだけで合格にしない」「見えるフォーカス」の裏付け
- 公開前のチェック：altか装飾指定、H1は1つ、見出しを飛ばさない、見えるフォーカス、4.5:1（[@ketu_patel_09](https://x.com/ketu_patel_09/status/2129954081913573633)）／アイコンだけのボタンに読み上げ用の名前（[@yama_plugins](https://x.com/yama_plugins/status/2129796312531128722)）→ 既存の裏付け

- 不採用：デザインスキル集・リポジトリ集の紹介、無料配布の告知、LP生成ツールの売上の話題、数値つきの広告事例（自己申告）



## 2026-12-09 追加分（2026-12-08 08:50〜12-09 09:00 JST、X 約200件を確認）

**AIっぽさ（見え方と直し方）**
- 紫の次の「第2世代」の型：オートミール色の背景（#FBF9F5）、セリフの見出し、テラコッタのボタン、飾りの「01」ラベル。禁止リストだけだと灰色のミニマルという3つ目の型に寄るので、実物の見本とデザイントークンが要る（[@JasonChouLucky7](https://x.com/JasonChouLucky7/status/2130128594508931238)、Hacker Newsの投稿の紹介）／紫を避けるとベージュ背景・雑誌っぽい書体・テラコッタやセージ色に寄る。直し方は媒体と課題に合う方向を選ぶこと（[@toyopi_unravel](https://x.com/toyopi_unravel/status/2130271183493042261)、同じ投稿の紹介）／頼むたびにクリーム色の背景と赤茶の差し色、明朝の見出しになる。目印を名前で指定して外す（[@ClaudeCode_UT](https://x.com/ClaudeCode_UT/status/2130102114106114525)、[@SLT_OFFICIAL_JP](https://x.com/SLT_OFFICIAL_JP/status/2130160962288361921)）／ベージュの背景、見出し上の金の短い線と小さなラベル、意味のない大きな輪、同じ形のカード（[@taka_ITcon](https://x.com/taka_ITcon/status/2130104438815863241)）→ 4件以上。Step 6の配色の行とeyebrowの行に追記
- AIへの指示・制約の文言（「No Mocks」など）が画面の文言に漏れる（[@JasonChouLucky7](https://x.com/JasonChouLucky7/status/2130128594508931238)／[@ThingXai](https://x.com/ThingXai/status/2130143441346838561)「leaked prompt copy」／ガイド「LLM UI Smells」の紹介で原因の1つに「コンテキストリーク」（[@nagasawatsubasa](https://x.com/nagasawatsubasa/status/2130270424634151142)））→ 3件。Step 6の文言の行に追記
- 経緯を知らない別のAIに、お客さんの目線で見てもらうのがいちばん効いた（[@taka_ITcon](https://x.com/taka_ITcon/status/2130104438815863241)、1件）→ 記録のみ
- 屋号にかけた絵が真ん中に来て、何をしてくれる所か伝わらない（[@ClaudeCode_UT](https://x.com/ClaudeCode_UT/status/2130102114106114525)、1件）→ 既存の「主役を1つ」の範囲
- 紫グラデ→単色、カード3枚→1つを大きく、角丸と影は必要な所だけ、常套句→数字、動きは1か所（[@beejuu88](https://x.com/beejuu88/status/2130429718738432083)）／飾りの状態ランプや偽の数値バッジをCIで止める（[@lucky1store](https://x.com/lucky1store/status/2130372916001005902)）→ 既存の裏付け
- 営業資料にAIを使う人の不満の3位が「生成AIっぽいデザインになる」（[@nakai_kento_ai](https://x.com/nakai_kento_ai/status/2130188132457058341)、調査の紹介・元資料未確認）→ 記録のみ

**情報設計・ヒアリング・CV**
- 対面で繰り返し出た疑問を残しておくと、LPで何から伝えるか決めやすい（[@rintaro_estra](https://x.com/rintaro_estra/status/2130154153867694191)）／デザイン修正の原因が品質ではなくヒアリングにあることがある（[@kattsu_web](https://x.com/kattsu_web/status/2130230787652059309)）→ 既存の裏付け
- 予想できる反論は離脱される前にページで答える（[@mirrunsads](https://x.com/mirrunsads/status/2130437268892741977)）／広告とLPの約束・オファー・言葉をそろえる（[@TejasGirish](https://x.com/TejasGirish/status/2130218322298015912)、[@kretoio](https://x.com/kretoio/status/2130230540548657477)、[@BiTechXConnect](https://x.com/BiTechXConnect/status/2130356135211471239)）→ 既存の裏付け

**EFO・アクセシビリティ**
- 広告タグの自動の詳細マッチングが、送信前の入力中のフォームの値（銀行の申込フォームのハッシュ化した社会保障番号）を広告プラットフォームへ送っていた報告（[@howdyadeel](https://x.com/howdyadeel/status/2130328048775872844)、PPC Landの報道の紹介）→ 記録のみ（報道1件。2件目が出たら、機微な業種のフォームの行に「広告タグが入力中の値を送っていないか確かめる」を検討）
- React 19 はServer Actionの後、エラーでも入力欄を空にするので、送った値を返して戻す（[@coding_kimchi](https://x.com/coding_kimchi/status/2130345626097303784)）→ 既存の「修正しても入力値が残る」の実装面の注意。記録のみ
- 枠が赤くなるだけのエラーは、色を見分けにくい人にも読み上げの人にも伝わらない。文で伝える（[@yuinodesign](https://x.com/yuinodesign/status/2130422168924106848)）／マウスを置いてTab・Enter・Escで操作を終えられるか確かめる（[@smnaymurrahman](https://x.com/smnaymurrahman/status/2130348687411003688)）→ 既存の裏付け

- 不採用：デザインスキル集・リポジトリ集の紹介、LP生成ツールの売上の話題（同文の宣伝投稿が多数）、求人

## 2026-12-10 追加分（2026-12-09 08:50〜12-10 09:00 JST、X 約140件を確認）

**AIっぽさ（見え方と直し方）**
- 「AIっぽいデザインはやめて」と言い続けても変わらず、見本を直接見せたら20分で変わった（[@AIromu_official](https://x.com/AIromu_official/status/2130581636530192660)）／「もっとオシャレに」より配色・書体の参考資料を渡す（[@queru_kun](https://x.com/queru_kun/status/2130769463964483693)）→ 既存の「見本を見せる」の裏付け
- 仕事によってはAIっぽいデザインのほうが問い合わせが多いこともある（[@amir_ghraizi](https://x.com/amir_ghraizi/status/2130553586316644834)）→ 12-03の「年配の決裁者には受けがよい」に続く2件目。既存の注意書き（直す基準はAIっぽいかではなく、読み手とCV）の範囲
- クリエイティブ系の会社のサイトにAI感が丸ごと出ていると、実際の制作物まで不安になる（[@leoris_pr](https://x.com/leoris_pr/status/2130513153708654689)）→ 既存の裏付け（信頼の面）
- 「AIっぽくしないで」と言われたら、画像・デザイン・文章のどれをそう感じるのかを聞き返す（[@sugimisu](https://x.com/sugimisu/status/2130673524058861966)、1件）→ 記録のみ
- 見た目だけでなく「AIっぽい機能」も削る（[@buildinhoo](https://x.com/buildinhoo/status/2130793303994212558)、1件）→ 記録のみ

**情報設計・CV**
- Y Combinator のB2B・SaaS企業169サイトで最初のセルフサービス用ボタンを押して行き先を数えた調査：「Get started」は70中28がデモ依頼・営業フォームに着き、「Sign up」「Start for free」などは99中3。サイト数の集計で実験ではない。文言を決める前に入口のボタンを全部押して一覧にする（[@hirohayashi](https://x.com/hirohayashi/status/2130586775462842389)、Cuestonの自社調査の紹介）→ 12-05に入れた「ボタンの文言と押した先を一致させる」の裏付け
- 他社のリスティクルをAIで写しても、広告・オファー・買い手が違えば成約しない（[@alex_momeni](https://x.com/alex_momeni/status/2130701077137727584)）／意図の強い流入を汎用ページに送らない（[@MikeScott614](https://x.com/MikeScott614/status/2130655389427351835)）→ 既存のメッセージマッチの裏付け
- チラシ課題で、テンプレートを置き換えただけでは何が必要な情報か分からない。まず情報設計（[@ruth27_pha](https://x.com/ruth27_pha/status/2130637153806020754)）／紙のラフとLP設計は読者の目線に沿う点で近い（[@momoko_kuji](https://x.com/momoko_kuji/status/2130580506823753820)）→ 既存の裏付け
- 2見出し×2画像×2CTAの多変量テストは1日550訪問で112日、A/Bなら28日（[@OptibaseIO](https://x.com/OptibaseIO/status/2130741844615090493)、ツール会社）→ 記録のみ

**アクセシビリティ**
- 入力欄の場所を示すのが枠線だけなら、WCAG 1.4.11で背景と3:1が要る。Tailwind v3のgray-200（#E5E7EB）は白地で約1.2:1（[@andresmclavijo](https://x.com/andresmclavijo/status/2130682149640585685)）→ 11-25の @nickshiftlives（入力欄の枠が見えるか）に続く2件目で、基準として確かな事実。Step 6のコントラストの行に追記
- 押せるのに薄いグレーのボタンは無効に見える。disabled属性がなければ文字は4.5:1が要る（[@colorsinspo](https://x.com/colorsinspo/status/2130656207891247449)）→ 既存のグレーアウトの行の範囲。記録のみ
- フォームのエラーを色だけでなく言葉でも伝える（[@Dai__Macky_web](https://x.com/Dai__Macky_web/status/2130465658525929879)）／文字のコントラスト4.5:1・大きい文字3:1（[@saemukai_design](https://x.com/saemukai_design/status/2130514525170667991)）／Cookieバナーのキーボード・ラベル・フォーカス（[@ecom_back](https://x.com/ecom_back/status/2130669853346525654)）→ 既存の裏付け

- 不採用：デザインスキル集・UIライブラリ集・リポジトリ集の紹介（同趣旨の宣伝投稿が多数）、決済最適化の数値事例（自己申告）、求人

## 2026-12-11 追加分（2026-12-10 08:50〜12-11 09:00 JST、X 約230件を確認）

**AIっぽさの見え方と直し方**
- AIっぽいデザインの正体のひとつは、欧文前提のデザインの文法をそのまま日本語のサイトに持ち込んでいること（[@tkglabs](https://x.com/tkglabs/status/2131037763894149601)）／AI任せのCSSは文字組みが英語向けになり、それがAIっぽいサイト感の一つ（[@CryptoMzcr](https://x.com/CryptoMzcr/status/2130981965105074599)）／日本語ページの読点のアキ、スマホの1文字改行を実測して直すスキルの紹介（[@ryma_jp](https://x.com/ryma_jp/status/2130840562463064525)、作者による告知）→ 別々の2人が同じ原因を挙げ、直す場所も一致。Step 6の和文の行に追記
- AIっぽさの相談に「なぜそう感じるかを言葉にできるか」と返す。なんとなく作らせると違和感が残る。操作感のAIっぽさは利用者の操作の流れへの配慮がないこと（[@taku_eng1](https://x.com/taku_eng1/status/2131155228422746338)）／AIデザインがひどいのは考える段階を飛ばすから（[@jamesruben](https://x.com/jamesruben/status/2131072726475391337)）／AI slopは平均の平均。既定の溝から押し出す必要がある（[@MTSlive](https://x.com/MTSlive/status/2131149229188079729)、Canvaの共同創業者の発言の紹介）→ 既存の背骨（判断の欠如）の裏付け
- 「AIっぽさを消して」と頼むと別の定番に寄る。避けたいクセを具体的に伝える（[@1010suzujun](https://x.com/1010suzujun/status/2131154491286192507)）／目印の表：紫グラデ、同形カード3つ、見出し上の小さな英字、全部中央ぞろえ（[@diki_tt](https://x.com/diki_tt/status/2130976913304723679)）／毎週ゼロから作った画面で色・書体が増える。トークンを土台に（[@SapnilBhat2309](https://x.com/SapnilBhat2309/status/2131175075378512259)）→ 既存のStep 5・Step 6の裏付け

**情報設計・ヒアリング**
- WFで「誰に・何を一番・どの順で・どこで行動」を先に決める（[@anuenueisland](https://x.com/anuenueisland/status/2131173906983846043)）→ 既存の裏付け
- リニューアルの成功を数字で決める（採用ならエントリー数、BtoBなら資料請求数。今の数字と目標をセットで）（[@biffy_phonogram](https://x.com/biffy_phonogram/status/2130952157989925354)）→ Step 1のCVの定義の範囲
- 「やってほしいこと」より「避けたいこと」のほうが早く決まるので先に聞く（[@akanishi121](https://x.com/akanishi121/status/2130907573549486109)）→ Step 1の「避けたい印象」の範囲
- 手戻りが多いときは、どの段階でずれたかをディレクターと振り返る（[@ingktks7](https://x.com/ingktks7/status/2130854581907436011)）→ 記録のみ

**LP/CVR・EFO**
- CVRの相談では先にLP以外（流入の質、広告とLPのずれ、価格の違和感）を見る（[@arai_artpeace](https://x.com/arai_artpeace/status/2130976333903843719)）→ 既存のメッセージマッチと計測の行の裏付け
- リードを増やす前に、広告のLPからスマホで1件送り、正しい担当に届くか、CVが1回だけ記録されるかを確かめる（[@Aiwebservices](https://x.com/Aiwebservices/status/2131165482749227447)）／入札をいじる前に自分でフォームを送り、電話をかけ、計測が発火しているか確かめる（[@jasonwilson777](https://x.com/jasonwilson777/status/2131080488957657262)）→ 既存のStep 7（実際に1件送る・計測の発火）の裏付け。CVの二重計上は1件のみで記録のみ
- LP冒頭で悩みを1つだけ書くと当てはまらない人が離脱する。切り口の違う悩みを3つ並べる（[@kinryu_ec755](https://x.com/kinryu_ec755/status/2130861514068558272)）→ 1件、記録のみ

**BtoBのリード獲得**
- BtoBの経営者の58.5%が営業と話す前に候補を1〜3社に絞る。決め手は料金公開・専門記事・似た会社の事例（[@tomita_tatap](https://x.com/tomita_tatap/status/2130909970870968692)、調査の紹介。数値は出典側の調査）→ 既存の「料金の目安を出す」の裏付け
- B2Bの買い手の69%が、サイトと営業の言うことが違ったと回答（Gartner、2025年6月の調査の紹介）。古いFAQと料金ページで価格が違うなど、サイト内の矛盾も信頼を落とす（[@techhelpcanada](https://x.com/techhelpcanada/status/2131071452313178340)）→ 1件、記録のみ

**アクセシビリティ**
- placeholderの使用を型で禁止し、人の注意力に頼らずコードで守る（[@DEAF_ENGINEERS](https://x.com/DEAF_ENGINEERS/status/2130866402047459449)、デジタル庁デザインシステムの活用例の紹介）→ 既存のラベルの行の裏付け
- WCAG 2.2をFigmaの設計段階に組み込んだEC刷新の事例紹介（[@UnleashMeet](https://x.com/UnleashMeet/status/2131162069391360011)）／Chrome DevToolsのコントラスト表示でAA・AAAの境界が線で見える（[@frequency44kHz_](https://x.com/frequency44kHz_/status/2131015864527024588)）→ 既存の裏付け

- 不採用：デザインスキル集・リポジトリ集・プロンプトツールの宣伝（多数）、ゲーム・画像生成のAI感の話題（UIと無関係）、広告運用の数値事例（自己申告）


## 2026-12-12 追加分（2026-12-11 09:00〜12-12 09:00 JST、X 約260件を確認）

**AIっぽさの見え方と直し方**
- AIっぽさの正体はグラデではなく下の層。作り直す前に監査したら、見出しが何を解決するか言っていない、社会的証明がない、メッセージと立ち位置がない、だった（[@denizdoingstuff](https://x.com/denizdoingstuff/status/2131526045215920246)、監査の売り込みつき）／AIで作ったページはどれもクリーム背景・大きなセリフ見出し・テラコッタのボタン。CSSの前に誰向けか・何を覚えてほしいかを決めさせ、真似しそうな定番を名指しで避けさせると直る（[@jaydenliSH](https://x.com/jaydenliSH/status/2131292698350858320)）→ 既存の背骨と、12-09に足した「紫を避けた先の定番」の裏付け
- 要素ごとに「どの行動・判断を支えるか、クリック前に見えるべき情報は何か、見落としたら何が起きるか、位置・大きさ・色の理由」を言わせ、答えられない要素は消すというプロンプト（[@Fred834567](https://x.com/Fred834567/status/2131305491108376724)）→ 背骨4（判断を言葉で説明）の裏付け
- 造形の特徴だけで「AIっぽい」と判断するのは表層的（[@mochichi_design](https://x.com/mochichi_design/status/2131242707402256684)）／大漁旗は原色と余白を埋め尽くす点でAI以前からのAIっぽいデザイン。注意を集める目的が先鋭化するとこうなる（[@yomogida](https://x.com/yomogida/status/2131358511082987526)）→ 記録のみ

**情報設計・ヒアリング**
- 営業に「お客様が選んだ決め手」を集めてもらいFV案のたたき台に。響く言葉でも根拠を示せないものは外す（[@fukuoka_yocco](https://x.com/fukuoka_yocco/status/2131363531224383926)）／LPは反論が聞こえない営業。購入前の問い合わせ20件から疑問をそのまま写し、上位3つにFVで答える（[@Nitish_builds](https://x.com/Nitish_builds/status/2131375600749211708)）→ 既存のStep 1（よく受ける質問）・Step 2（生の声）・Step 7（不安への回答）の裏付け
- 情報設計で大切なのは説明の長さではなく結論までの速さ（[@yuko_matsumotoo](https://x.com/yuko_matsumotoo/status/2131205182172299588)）→ 既存の範囲

**LP/CVR・EFO**
- 上位3本の広告と着地ページを並べ、見出しが広告の言葉か、オファーと数字が同じか、広告の証拠がFVにあるかを見る（[@peterac_](https://x.com/peterac_/status/2131383769307246814)、ベンダー自身の事例は1件のデータとして扱うと本人が明記）→ 既存のメッセージマッチの裏付け
- 検討段階（CVまでの距離）でCTAのゴールを変える：情報収集層は資料・メルマガ、検討層は相談・デモ、即決層は申込（[@natsu_aiaiai](https://x.com/natsu_aiaiai/status/2131335702726201754)）→ BtoBの「手前の一歩」の範囲。BtoB以外への一般化は1件のため記録のみ
- アプリのLPは、何をするアプリか1行、ストアのバッジをFVに、宙に浮いたスマホのモックではなく実際の画面、プライバシー・規約・サポートのリンクが生きているか（[@rickmulia](https://x.com/rickmulia/status/2131211621389214047)）／広告流入の大半はスマホなのに大画面で確認・承認している（[@CLMB_SOLUTIONS](https://x.com/CLMB_SOLUTIONS/status/2131472896551993775)）→ 既存の実物の画面・375px確認の裏付け
- ヒートマップの見方：到達率が急に落ちる位置、読み飛ばされた位置、リンクのない画像や文字へのクリック（[@getsutora](https://x.com/getsutora/status/2131207335515127931)）→ Step 8の範囲

**BtoBのリード獲得**
- 生のデモ申込を広告に学習させると、学生・求職者・対象外の安いクリックを集めてCVが増えたと報告する。商談化・受注をオフラインCVとして戻す（[@JSHorwitz](https://x.com/JSHorwitz/status/2131216511813439763)）／比較サイトのリードは3社同時の問い合わせで商談化が少なく掲載をやめた（[@AI_BtoB_marke](https://x.com/AI_BtoB_marke/status/2131199220409627127)）／AIで記事を増やしPVは3倍でも問い合わせは増えず、自社データや取材を入れた記事に絞ったら増えた（[@AI_BtoB_marke](https://x.com/AI_BtoB_marke/status/2131523860520751313)、数値は自己申告）／計測漏れは自社の計測側にあることが多い（[@untetheredoffce](https://x.com/untetheredoffce/status/2131206395353538872)）→ 既存の「商談化まで追って判断」の裏付け

**アクセシビリティ**
- 制作会社8社のサイトをWCAG 2.2で診断して多かった自動検出の不備の1位は、アイコンだけのリンク・ボタンの名前（aria-label）の欠落、2位がコントラスト不足（[@junkyo_jp](https://x.com/junkyo_jp/status/2131384328433390061)、診断サービスの告知つき）／虫めがねや×だけのボタンは読み上げで「ボタン」としか読まれない。aria-labelで名前をつけると音声操作で呼ぶ名前にもなる（[@RaplsWorks](https://x.com/RaplsWorks/status/2131313332179071053)）→ 別々の2件が同じ不備と直し方を挙げた。Step 6のボタン名の行に追記
- 読み上げられるだけでは足りない。日付の選択や本人確認ができ、エラーの直す場所が分かり、手続きを完了できるまでが大事（[@oiken0802](https://x.com/oiken0802/status/2131373446760206552)、VoiceOver利用の当事者）→ 既存の「主要な導線を通す」の裏付け
- 2024年4月から民間にも義務になったのは合理的配慮の提供で、Webアクセシビリティの確保は「環境の整備」として努力義務のまま。「法律で義務になったから」と説明しない（[@izuizu](https://x.com/izuizu/status/2131181536720683204)）→ 1件、記録のみ
- Tabで移動したとき場所が分かるかを人の目でも確かめる（[@yama_plugins](https://x.com/yama_plugins/status/2131285151028257154)）→ 既存の裏付け

- 不採用：デザインスキル集・DESIGN.md集・リポジトリ集の宣伝（多数）、ゲームやイラストのAIっぽさの話題（UIと無関係）、広告運用の数値事例（自己申告）


## 2026-12-13 追加分（2026-12-12 09:00〜12-13 09:00 JST、X 約200件を確認）

**AIっぽさの見え方と直し方**
- Anthropicのfrontend-designスキルは、既定のAIのLPに目印がある（クリーム背景・セリフ見出し・テラコッタのボタン・どこも同じ角丸カード）と認めたもの。色を4〜6色名前つきで先に決める、書体を意図して選び行長80字未満、モデルが最初に出すレイアウトを禁じて文章で計画、大胆な一手は1か所だけ、ボタンは結果を言う（[@benmathew](https://x.com/benmathew/status/2131630897212309750)）／いまのLPはどれもセリフ見出しとベージュのボタン（[@ImmuneFOMO](https://x.com/ImmuneFOMO/status/2131827954829443170)）→ 既存の「紫を避けた先の定番」とStep 4の裏付け
- AIっぽさの目印：見出しごとの角丸アイコンタイル、文中の一語だけイタリックセリフ、カード側面の太い色帯、ベージュ、カードの入れ子（[@iamcodesavan](https://x.com/iamcodesavan/status/2131782266787360889)、ツール紹介）→ Step 6の表で拾えている
- スクショだけ渡すと余白・ベースライン・何を省いたかが伝わらず、ウェブの既定値で埋められる。カード1枚を7行の指定に書き直し、最後に「足さないもの」を書いた（[@Parker_EV_UX](https://x.com/Parker_EV_UX/status/2131557357780168705)、数値は自己申告）→ 既存のStep 5（制約と禁止の対で渡す）の裏付け
- AIで作った管理画面は1280×800に大きなカード3枚しか入らず、止まっている案件の担当者が隠れる。直すと8件が1画面に入り理由と担当がそばに出る（[@mswnlz](https://x.com/mswnlz/status/2131759624768377175)、スキルの紹介）→ アプリ画面の情報密度の話として記録のみ（1件）

**情報設計・ヒアリング**
- 全部目立たせようとして苦戦したら、クライアントに優先順位を2つまで決めてもらう（[@yuzu_designlab](https://x.com/yuzu_designlab/status/2131663315101524150)）／いちばん目立つべきなのはいちばん伝えたいこと（[@NAGASA_design](https://x.com/NAGASA_design/status/2131705892995514467)）→ 既存の「主役を1つ」の裏付け

**LP/CVR・EFO**
- 見出しを知らない人に読み上げ、5秒で誰向けか言えなければ書き直す（[@samossa_](https://x.com/samossa_/status/2131799751741915393)）／「Get started」より「Start your free trial」のほうが押した先が分かる（[@nmdxr1](https://x.com/nmdxr1/status/2131707997592166816)）→ 既存の5〜7秒テスト・CTA文言の裏付け
- CTRの高いクリエイティブに配信が寄ったが、LPとの親和性がなく離脱しCVRが下がった（[@haji28290](https://x.com/haji28290/status/2131588359558762751)）→ 既存のメッセージマッチの裏付け
- 料金ページで離脱する人の多くは高いと思っているのではなく、合わなかったらどうなるかが不安（隠れた上限・解約条件・想定外の費用）（[@danilmub](https://x.com/danilmub/status/2131716078460137843)）→ 既存のマイクロコピー・総額の行の範囲

**BtoBのリード獲得**
- 1,201のBtoBソフトウェアサイトの652フォームを読んだ調査で、流入元（キャンペーンタグ・広告クリックID・参照元）を送る隠し項目があったのは33%、従業員10人以下では5%。予約リンクで流入元を渡していたのは143件中3件。リードがCRMに「direct」で入る（[@_junaidkhalid1](https://x.com/_junaidkhalid1/status/2131728715688124730)、計測ツール会社の調査の紹介）→ 11-28の @stijgmedia（着地ページと流入元をCRMに渡す）に続く2件目。入力欄を増やさずに済むので、これまで見送ってきた「どこで知ったか」欄とは別に、Step 7の計測の行に追記
- BtoBの問い合わせ・資料請求経験者221人の調査で、サイトで確認したものの1位は料金・費用の情報（54.4%）（[@goen_marketer](https://x.com/goen_marketer/status/2131630138479824938)、Cone調査の紹介）→ 既存の「料金の目安を出す」の裏付け
- 中間CVでリードとの接点を増やす（[@cjunos_web](https://x.com/cjunos_web/status/2131675433728966809)、記事告知）→ 既存の「手前の一歩」の範囲
- AIで発注先の候補を洗い出す人が増え、AIの答えに名前が出なければ比較に入れない（[@sjinkawa0625](https://x.com/sjinkawa0625/status/2131584855167455335)、HubSpot Japan調査の紹介）→ 11月の料金公開とAI比較の話の延長。記録のみ

**アクセシビリティ**
- モーダルを閉じたらフォーカスはどこへ行くか。開くと中へ移る、Tab・Shift+Tabが中にとどまる、Escで閉じる、閉じると開いたボタンへ戻る、裏のページに届かない。マウスで確かめるデザインレビューでは出てこない（[@senthilk979](https://x.com/senthilk979/status/2131750933726146850)）→ 11-25の @jul1anodev に続く2件目。Step 6のキーボード操作の確かめ方に追記
- アクセシビリティの自動チェックは、ラベルがないことと悪いラベル（「button 47」）を区別すべき。属性があるかではなく体験を試す（[@claudegptai](https://x.com/claudegptai/status/2131580045470937465)）→ 既存の「動作が分かるボタン名」「自動スコアだけで合格にしない」の裏付け
- AIが画面を説明できても、入力欄やボタンがVoiceOverで操作できなければ手続きを完了できない／認証で失敗した理由が読み上げられなければ直せない。複数の認証方法から選べること（[@oiken0802](https://x.com/oiken0802/status/2131630130279944426)、[@oiken0802](https://x.com/oiken0802/status/2131735833539486097)、VoiceOver利用の当事者）→ 既存の「主要な導線を通す」の裏付け
- prefers-reduced-motionに対応して演出を抑える（[@nagix](https://x.com/nagix/status/2131647655201976736)）／翻訳したページでaltを訳し忘れると読み上げが別の言語になる（[@bkmacdaddy](https://x.com/bkmacdaddy/status/2131541545358639275)）→ 1件ずつ、記録のみ

- 不採用：ゲーム（テイルズ オブ ジ アビス）のビジュアルのAI感の話題（UIと無関係、多数）、デザインスキル集・リポジトリ集・プロンプトの宣伝（多数）、新モデルの告知（Juice-1など、中身未確認）

## 2026-12-14 追加分（2026-12-13 09:00〜12-14 09:00 JST、X 約250件を確認）

**AIっぽさの見え方と直し方**
- Google Geminiチームのgemini-frontend-designスキルの紹介：既定のベージュ（クリーム＋テラコッタ）と黒地にネオン紫を避け題材から配色、書体は2ファミリーまで・本文サイズ3つまで、50/50の2分割ヒーローをやめる、ヒーローの下に3〜4項目のKPIの帯を置かない、公開前に描画されたページを確かめる（[@markj_williams](https://x.com/markj_williams/status/2132197843133956238)、紹介。一次資料のSKILL.mdで「左寄せH1＋長い段落＋ボタン＋下線リンク＋区切り線＋下に3〜4列の数字」を右の画像と並べる型を禁じ、H1を半分の幅に閉じ込めるとどのサイトも同じテンプレに見えると書いていることを確認）→ 12月の @maruothecat（左テキスト・右画像の定番2分割）に続き、一次資料も確認できたので、Step 6のレイアウトの行に追記
- 「LLM UI Smells」をネガティブプロンプトにして7モデルで日本のSaaS LPを生成し、実在のSaaSサイトと並べて比べた記事（[@laiso](https://x.com/laiso/status/2131991825238065249)、記事告知。中身は未確認）→ 記録のみ
- 自分のダメ出しを50項目の採点基準にしてAIに採点させ、自分の点数と比べて基準を合わせている（[@suesan_va](https://x.com/suesan_va/status/2132125633727852964)）→ AIの監査を人の判断と照らし合わせる話。1件、記録のみ
- Claudeでコーディングしても、先に自分でレイアウトを組んでいたのでAIっぽくなりにくかった（[@siyukat](https://x.com/siyukat/status/2132186797203746860)）→ 既存のStep 5（見本を先に渡す）の裏付け
- 同じデータでカード3枚から8件が1画面に、止まっている項目・担当・理由が一緒に見える（[@goboltman](https://x.com/goboltman/status/2131980612403601531)、スキルの宣伝）→ 12-13の @mswnlz と同じスキルの同じ例とみられ、独立した2件目ではないので記録のみ

**情報設計・ヒアリング**
- 一般的な構成がどのLPにも刺さるとは限らない。流入したときユーザーがどう思っているかはAIの競合調査では出ず、ヒアリングで分かった（[@yuta_ai_web](https://x.com/yuta_ai_web/status/2132083677383286871)）／「ホームページをどうにかしたい」の奥の本当の困りごとは手作業の予約管理だった（[@yahYusuke](https://x.com/yahYusuke/status/2132232820471046453)）→ 既存のStep 1（困りごとを聞く・流入元と購買意欲）の裏付け
- 家計簿アプリで、いちばん上に「今月あといくら使えるか」、ボタンは「レシートを撮る」にし、入力フォームは最下部から外した（[@rey_uxdesign](https://x.com/rey_uxdesign/status/2132083111290937405)）→ 既存の「主役を1つ」の裏付け

**LP/CVR・EFO**
- 広告から7日で868人来て見学予約0件、予約ボタンより「土地情報」のバナーが押されていた（[@8P0yrazt87128](https://x.com/8P0yrazt87128/status/2132114694286848131)、有料記事の宣伝。数値は自己申告）→ 既存の「CTA周りに余計なバナー・リンクがない」の裏付け
- CTAは色を変える前に押した先を見直す。「詳しくはこちら」より得られるものが見える文言（[@kinryu_ec755](https://x.com/kinryu_ec755/status/2132069258662486402)）→ 既存のCTA文言の裏付け
- 料金カードの真上に置いた「AIへのプロンプトをコピー」欄が、有料の修正キットを買わずに直せると伝えてしまっていた（[@vladzhirnov](https://x.com/vladzhirnov/status/2132258111331410416)）→ CTA周りに余計なものを置かないの範囲

**BtoBのリード獲得**
- BtoBの問い合わせフォームは広告を増やすより先に項目を減らす。会社規模・予算・導入時期は商談で聞ける（[@yosashusaku](https://x.com/yosashusaku/status/2131952265229463734)）→ 既存のStep 7のフォームの行の裏付け
- 料金を全部は無理でも目安だけ出すと、予算が合わない相談が減り営業の時間が守られる（[@KenySyukatsu](https://x.com/KenySyukatsu/status/2131949730964086984)）→ 既存の「料金の目安を出す」の裏付け

**アクセシビリティ**
- ボタンが読み上げられても、何をするためのボタンか分からなければ使えない（[@oiken0802](https://x.com/oiken0802/status/2132098210751504417)、VoiceOver利用の当事者）→ 既存の「動作が分かるボタン名」の裏付け
- 1ページにh1を1つ、ページが何かを名前にする。スクリーンリーダー利用者は最初にh1へ飛ぶことが多い（[@qalaburlreview](https://x.com/qalaburlreview/status/2132225055446736924)）→ 1件、記録のみ
- AIで制作は速くなったがアクセシビリティの課題は増えた、という記事の紹介（[@msthrgc](https://x.com/msthrgc/status/2132248281829048402)）→ 既存の裏付け
- 予約フォームがスクリーンリーダーやキーボードの利用者を締め出すと売上を失う（[@AgentCheckHQ](https://x.com/AgentCheckHQ/status/2132115581243641899)、ツールの宣伝）→ 既存の「主要な導線を通す」の範囲

- 不採用：ゲームのキャラクターデザインのAI感の話題（多数）、デザインスキル集・ライブラリ集の宣伝（多数）、ココナラ登録の宣伝、ペルソナ（ゲーム）の話題

## 2026-12-15 追加分（2026-12-14 09:00〜12-15 09:00 JST、X 約270件を確認）

**AIっぽさの見え方と直し方**
- 同じ形のカードが延々と並ぶとAIっぽく感じる。最初の指示で避けたいレイアウトを伝える（[@mina_o18](https://x.com/mina_o18/status/2132417148664652201)）→ 既存のStep 6・Step 5の裏付け
- AIのサイトは紫グラデ・カード3枚・「Get started」で似る。デザインスキル、参考サイト3つ、ヒアリングを先に、プロンプトは最後（[@chazrt](https://x.com/chazrt/status/2132309902714380717)）→ 既存のStep 5の裏付け
- 複数のエージェントが作ると、1つが勝手に作った新しい型を他が真似て「コピーのコピー」になる。コードを書く前に全員が従うデザインの核と手順を決める（[@putrikarunian](https://x.com/putrikarunian/status/2132596765929181502)）→ 既存の「デザインシステムを先に固定」の裏付け
- AIビルダーで作られた約52,000サイトのうち、AndroidでCore Web Vitalsを3つとも満たすのは18.8%（同種のサイト全体では52.1%）。半数以上は単純な紹介ページやLPなのにReactアプリとして組まれている（[@faisalahammadwp](https://x.com/faisalahammadwp/status/2132540624557457439)、Chromeのエンジニアの調査の紹介。数値は調査元の発表）→ 既存の「表示が速い」「JavaScriptだけで描画しない」の裏付け

**情報設計**
- 作り手の演出の要求ばかりで、何を知りたくて来るか、どの順で出すか、どう比較しやすくするかの視点がない（[@reiobox](https://x.com/reiobox/status/2132364905735180648)）→ 既存のStep 3の裏付け
- 世界観は統一されているが、目が止まる場所がない。ヒアリングで何を伝えたいかを聞き直して修正（[@saemukai_design](https://x.com/saemukai_design/status/2132604797933203792)）→ 既存の「主役を1つ」の裏付け
- 購入検討の過程でどんな不安・疑問が出るかと、それにどの情報をどのタイミングで出すか（[@Gerbera5515](https://x.com/Gerbera5515/status/2132581399211409918)）→ 既存のStep 2・Step 7の裏付け
- LPの判断軸をAIで言語化するとき、その商材特有の事情か、他の案件にも使える考え方かで扱いを変える（[@etsuhiko_kondo](https://x.com/etsuhiko_kondo/status/2132308092326924725)）→ スキル運用の考え方として記録のみ

**LP/CVR改善**
- 広告ごとに6つのLPが機能するのは、各ページの最初の画面で広告の約束を繰り返しているから。結果は層ごとに読む。6つの層を混ぜたCVRでは、どの層が広告費を回収しているか分からない（[@empyredev](https://x.com/empyredev/status/2132515965535739967)）
- まず一番費用を使っている広告に合うページを1つ作り、訪問あたりの購入で読み、次のページを決める。1ページが答えられるのは1人だけ（[@alex_momeni](https://x.com/alex_momeni/status/2132531766091276344)）→ 上と合わせて、Step 7の計測の行に「広告・読み手の種類ごとに分ける」を追記
- 広告の成果が落ちたとき、価格のところでページが離脱させていることが多い（[@RobbyBlanchard1](https://x.com/RobbyBlanchard1/status/2132523102261141998)）→ 既存の「段階ごとに特定」の範囲
- クリックはあるが売れない広告のLPをスマホで客のように開くと、カートボタンが写真の2画面下、GIF1つで5.8秒の表示、配送日がタブの中に隠れていた（[@itsTeko0](https://x.com/itsTeko0/status/2132539493727322466)、ツールの宣伝・自己申告）→ 既存の「判断に要るものは畳まない」の範囲

**EFO**
- 工務店はフォームの項目を減らすより先に、連絡先を渡す手前の導線を見直す（[@koumuten_taro](https://x.com/koumuten_taro/status/2132589950009045195)）→ 既存の「手前の一歩」の裏付け
- 入力欄の22%（122件中27件）にラベルがなく、プレースホルダーだけ（[@AbleAisle](https://x.com/AbleAisle/status/2132464093927752081)）→ 既存の「欄の外に常に見えるlabel」の裏付け
- フォームにSMSの認証コードを足すと、コードが届く言語がフォームと違うなどで静かにCVRが落ちる（[@John_Porrini](https://x.com/John_Porrini/status/2132485558429421641)、1件）→ 記録のみ
- 夜中に届いたリードは、朝いちばんに返した会社が取る。広告ではなく返信の速さの問題（[@GoodFellasTech](https://x.com/GoodFellasTech/status/2132476541346955658)、宣伝）→ 既存の「いつ連絡が来るか」の範囲、記録のみ

**BtoBのリード獲得**
- B2Bの買い手で提供元サイトでAIの回答を確かめる人の48%が価格を確認する。「営業に問い合わせ」では数字は隠れず、AIの推測が残るだけ（[@thelifeofashUK](https://x.com/thelifeofashUK/status/2132453266915008534)、Forresterの調査の紹介）
- 最低席数や年払いの条件を価格のすぐ隣に置くと、AIの回答が条件抜きで数字だけを引用しにくくなる（[@aswinshok](https://x.com/aswinshok/status/2132348546430926897)）→ 上と合わせて、Step 3の料金の行に追記
- BtoBなのに問い合わせの入口がLINEだけになっていないか（[@date_tokyo_uni](https://x.com/date_tokyo_uni/status/2132349364324737249)、1件）→ 記録のみ
- 製品が自分の環境で使えるか聞いた人に、チャットボットが答える前にメールを求めるなら、それはチャット窓の形をしたフォーム（[@thepmfguy](https://x.com/thepmfguy/status/2132552297469383093)、[@dcancel](https://x.com/dcancel/status/2132521183446724701) への返信）→ 記録のみ

**アクセシビリティ**
- アプリの更新で、前は操作できたボタンが読み上げられなくなることがある。ボタンの名前、入力欄の役割、操作の結果を確かめられる設計が要る（[@oiken0802](https://x.com/oiken0802/status/2132611601979281460)、VoiceOver利用の当事者）→ 既存の「再レビューで退行も探す」と「動作が分かるボタン名」の裏付け
- AIが画像を説明できても、企業が代替テキストを省いてよいわけではない（[@oiken0802](https://x.com/oiken0802/status/2132460614308016339)）→ 既存のaltの行の裏付け
- 主要100万サイトの調査で、課題のあるページの割合が6年ぶりに増えた（[@bacon_kobayashi](https://x.com/bacon_kobayashi/status/2132382304630976969)）→ 既存の裏付け
- 白文字＋オレンジ#ff6600は2.94:1で、大きい文字の3:1にも届かない（[@ZainShaikh](https://x.com/ZainShaikh/status/2132501115396595721)）→ 既存のコントラストの行の範囲

- 不採用：デザインスキル集・UIライブラリ集の宣伝（多数）、新モデルの話題、ゲーム・イラストのAI感の話題、ペルソナ（ゲーム）の話題


## 2026-12-16 追加分（2026-12-15 09:00〜12-16 09:00 JST、X 約240件を確認）

**AIっぽいデザインの見え方と直し方**
- AIにLPのサンプルを作らせるとミニチュア風のモックになる。「何を作るか」だけでなく「どこを見れば納品レベルか」を最初に渡す：ダミー枠をやめて実写真と本番の構成、均一なカードの羅列をやめて見出しと余白に強弱、汎用文をやめて業種固有の図解と導線（[@sora464558](https://x.com/sora464558/status/2132798673306493049)、自己申告）→ 既存の「見本を見せる」「案件固有の材料を入れる」の裏付け
- 好きなアプリのスクショ1枚を「再現して」と渡すとAIっぽくなる。同じアプリ・同じ端末・同じモードの画面を3〜5枚（設定・ホーム・詳細・フォーム。オンボーディングは除く）集めて、画面をまたいだ作りを読ませる（[@MomenBuilds](https://x.com/MomenBuilds/status/2132984874931769562)）→ 既存の「スクショではなく制約で渡す」（12-13 @Parker_EV_UX）の範囲
- AIのスライドは数字を読む前に分かる：黒背景、ネオンの紫、大きな数字が入った同じ箱が4つ（[@tobiadonadon_](https://x.com/tobiadonadon_/status/2132967143645893032)、スキル配布の宣伝）→ 既存の「数字の帯は出典のある数字が判断に要るときだけ」（12-14）の範囲
- AI企業のサイトはベントーグリッド・グラデーション・ブロブばかりで見分けがつかない。問題はバイブコーディングではなく独自のポジショニングがないこと（[@jatinthakur009](https://x.com/jatinthakur009/status/2132690243526820301)、制作の宣伝）→ 背骨の考え方1の範囲
- BtoBの比較検討・発注担当者向けの意識調査で、約9割がコンテンツに「AIっぽさ」を感じた経験があり、その後問い合わせや資料請求を取りやめたという紹介（[@dzd02664_2](https://x.com/dzd02664_2/status/2132815440485466504)、調査の紹介で中身は未確認）→ 記録のみ
- 「AIっぽくしないで」と何度言ってもAIっぽい画面しか出てこないので、やり方を変えた（[@yutafuru](https://x.com/yutafuru/status/2132832683646472547)、中身はリンク先で未確認）→ 記録のみ（12-11 @1010suzujun と同じ方向）

**ヒアリングとペルソナ**
- 「良い感じで」と頼まれたら、そのまま作らず参考デザインを3パターン送って選んでもらい、近いものから落とし込む（[@kenta_design38](https://x.com/kenta_design38/status/2132858467342062004)）→ 既存の「参考サイトのどこが好きか」の範囲
- 売ろうと考えるほど売り込み臭い言葉が出る。ペルソナになりきってLPを読み、「煽られている感じ」「本当かな」を拾う（[@ryo_mktg](https://x.com/ryo_mktg/status/2132793854445445535)）→ 既存のStep 2の範囲

**LP/CVR改善**
- 広告を出す前に、広告とLPを並べて声に出して読む。見出しが広告の約束を繰り返していなければ、クリックの行き場がない。直しはたいてい1行（[@ChikQuintans](https://x.com/ChikQuintans/status/2132923673312969079)）→ 既存の「メッセージマッチ」の裏付け
- 料金ページでバッジを1つ動かしただけで、CVRは両方6.1%のまま、訪問あたりの売上が$4.20と$5.80で違った。CVRだけでは勝ちを見落とす（[@OptibaseIO](https://x.com/OptibaseIO/status/2132811221560697314)、ツールの宣伝・自己申告）→ 既存の「商談化・申込まで追って判断」の範囲

**EFO**
- 最初の問い合わせフォームに要るのは4つ：誰か、連絡先、どこにいるか、何が必要か（[@Webdriftio](https://x.com/Webdriftio/status/2132887157920416196)）→ 既存の「今必要な項目だけ」の範囲
- ラベルのない入力欄は商品ページで23%、トップページで2%。多くは数量の欄（[@AbleAisle](https://x.com/AbleAisle/status/2132885258160709875)）→ 既存の「欄の外に常に見えるlabel」の裏付け（12-15に続く同じ調査の続き）

**BtoBのリード獲得**
- BtoBのデモ依頼への返信は平均5時間近く、約3割は返信しない。フォームの直後にカレンダーを置き、数分で返す（[@Zach_Calhoon](https://x.com/Zach_Calhoon/status/2132833303195480201)）→ 既存の「完了後は次の一歩（日程予約など）」の範囲

**アクセシビリティ**
- 極細の縦スクロールバーはアクセシビリティ上の問題（[@opinali](https://x.com/opinali/status/2132972307467608409)、1件）→ 記録のみ

## 2026-12-17 追加分（前回以降の投稿）

**AIっぽい見え方と直し方**
- AIにデザインを任せると出てくる飾り：水玉の背景、見出しの横のハートや星、カードの左だけの色の太線、線の上の丸い番号、ぷっくりしたボタン（[@ai_jitsumulabo](https://x.com/ai_jitsumulabo/status/2133170328293843181)）→ 左の色帯・不要な番号は既存の行の範囲。水玉・ハートや星・ぷっくりボタンは記録のみ（1件）
- AIに画面を作らせて決まっていない所にぶつかったら、AIに選ばせず質問として貯め、デザイナーがまとめて答えて1ルール1ファイルの文書にする。同じ用途のボタンが2種類あるときAIが片方を選ぶと、それがAIっぽさの種になる（[@enhanced_jp](https://x.com/enhanced_jp/status/2133004680641085490)、公開記事の紹介。約3か月で質問約100件・ルール38件は記事の発表）→ 背骨の考え方1（判断の欠如）の裏付け。記録のみ
- AIで自作したページの最初の画面で帰られる所5つ：誰向けの何の店か分からない、次に押すものが分からない、写真が重い、写真の上の文字が読めない、見出しの最後の1字だけ次の行に落ちる（[@minorivoice](https://x.com/minorivoice/status/2133140260133429491)）→ 既存の5〜7秒テスト・CTA1種類・和文の改行の範囲

**ヒアリング**
- 「何を載せたいか」より「なぜ今リニューアルなのか」を聞けたときのほうが提案がずれない（[@takuyamanashi](https://x.com/takuyamanashi/status/2133142591793504683)）→ 既存の「今いちばん困っていること」の範囲

**LP/CVR改善**
- 見出しの下の「誰向けか」の行が小さくて薄いグレーだった。大事なら読めるようにする（[@sarauix_](https://x.com/sarauix_/status/2133100684287393972)）→ 既存のコントラストの行の範囲
- 料金ページのCVRが0%だった原因は、価格でも文言でもなく、スマホでチェックアウトのボタンがリダイレクトのループに入っていたこと（[@QuiseBuilds](https://x.com/QuiseBuilds/status/2133200583112704200)、自己申告）→ 既存の「スマホから実際に1件送る」の範囲
- A/BテストでテストパターンのCVRが上がったのに、新しく足したセクションはほとんど読まれていなかった。勝った理由を取り違えると次の改善も外れる（[@_jade_kk](https://x.com/_jade_kk/status/2133344692494364866)、記事の告知）→ 記録のみ（Step 8の「実測を優先」の延長、1件）

**EFO・アクセシビリティ**
- 分かりやすいラベル、本物の入力欄、何が悪いかを言うエラー。スクリーンリーダーに効くことはAIエージェントにも効く（[@daavvid_ux](https://x.com/daavvid_ux/status/2133124757734477899)）→ 既存のlabel・エラーの行の範囲
- スクロールバーの色を変えたら背景とのコントラストを確認する。scrollbar-width を thin にすると細くて操作しにくくなる（[@hiro_ghap1](https://x.com/hiro_ghap1/status/2133156433197994301)）→ 12-16の @opinali に続く2件目。Step 6に追記

## 2026-12-18 追加分（2026-12-17 09:00〜12-18 09:00 JST、X 約260件を確認）

**AIっぽい見え方と直し方**
- AIっぽい画面の8割は「余白・色・見出し比率の基準がないこと」が原因（[@naka_1717](https://x.com/naka_1717/status/2133457172386152943)、スキル紹介）→ 背骨の考え方1・Step 4（余白スケール・色・ジャンプ率）の裏付け
- バイブコーディングで作ったサイトが同じに見えるのは既定のまま出すから。公開前にInter以外の書体・ブランドカラー1色・実画面スクショ・余白スケール（8/16/32）の4点を変える（[@microDesignn](https://x.com/microDesignn/status/2133532666515374185)）／AIが作る画面に紫グラデ・カードの入れ子・不揃いな余白・アイコン代わりの絵文字が出るのはデザイン基準を渡していないから（[@RealMarvelX](https://x.com/RealMarvelX/status/2133546887277855174)、リポジトリ紹介のため割り引き）→ Step 4・Step 6の既存表の裏付け
- 「デザインをいい感じにする機能」がAIに組み込まれたら、今度はそれが新しい「AIっぽいダサさ」になる（[@horo_duel](https://x.com/horo_duel/status/2133368659418771676)）→ 背骨の「禁止リストやAIっぽさ除去スキルの出力も広まれば型になる」の裏付け

**情報設計・ヒアリング**
- 採用案件で対面ヒアリングの結果、Webサイトが原因ではないと判断したら採用サイトを提案しない。HowではなくWhyから始めないと予後がおかしくなる（[@SunLive21_hory](https://x.com/SunLive21_hory/status/2133388714365849950)）→ Step 1（困りごとを聞く）・Step 8（「それ本当に必要ですか？」）の裏付け

**LP/CVR改善・EFO**
- LPの成約率が低い会社ほどFVを綺麗にしようとするが、離脱は綺麗さではなく「自分のことだ」と気づく前に起きる。直す順番はデザインの前に「誰の、どの瞬間か」の一文（[@Ryu1524358](https://x.com/Ryu1524358/status/2133669625296527394)）／申込につながるLPはデザインの前に「誰のどんな場面か」「3秒で伝わる」「一番押してほしいボタン1つ」「広告〜申込後までひとつながり」が決まっている（[@ak_lpdesign](https://x.com/ak_lpdesign/status/2133683661547438512)）→ 背骨2・Step 2・Step 7の裏付け
- 問い合わせフォームを必要な項目だけに絞って入力の手間を減らしたら、問い合わせが増えた（[@orepote_academy](https://x.com/orepote_academy/status/2133518066109587551)）／デモ導線の落とし穴：多すぎる項目、「送信後に何が起きるか」がない、行き止まりの完了画面、自動返信メールがない、流入元を取っていない。スマホでも自分で送って確かめる（[@DFrancoMedia](https://x.com/DFrancoMedia/status/2133577332921160165)）→ Step 7の既存ルールの裏付け
- 電話する前にお客を逃す4つ：価格がない（「〜円から」すらない）、メニューがPDF、14項目の問い合わせフォーム、営業時間内の電話のみ（[@Pecanly](https://x.com/Pecanly/status/2133626325181087998)）→ 価格・項目数は既存の範囲。メニューがPDFは1件として記録のみ
- AIに作らせた診断LPがエラーゼロで動いていたのに、裏側で配信同意記録だけ30日で自動削除される仕様が勝手に入っていた。公開時のテスト送信では気づきにくい（[@shotatykr](https://x.com/shotatykr/status/2133364771177328778)）→ 1件のため記録のみ（AI生成コードのバックエンド仕様確認）

**BtoBのリード獲得**
- 商談相手だけを説得しても発注は決まらない。BtoBの提案で必要なのは、担当者が社内に持ち帰って説明できる材料（なぜ今か・放置すると何が困るか・他ではなぜ足りないか・費用に対して何が変わるか・導入時に誰の協力が必要か）（[@corp_branding](https://x.com/corp_branding/status/2133442069272334736)）→ 11-29の @minatogrowth_sk（社内で印刷・PDF保存・上司への転送・会議資料への貼り付けに使われる）に続く2件目。Step 3のBtoBの行に追記
- 問い合わせフォームを9項目→4項目に減らしたら送信数は1.8倍になったが、電話番号を外したせいで営業がすぐ連絡できず商談率が下がった。電話番号だけ戻して5項目に。項目は少ないほど良いとは限らない（[@AI_BtoB_marke](https://x.com/AI_BtoB_marke/status/2133451562727161928)、自己申告）→ Step 7「BtoBで項目を足すか削るかは、営業が後で使うかと離脱の兼ね合いを先に決めてから組む」の強い裏付け
- BtoBサイトの刷新は一度に全部作り直さず段階的に進める（[@Keonrodriguess](https://x.com/Keonrodriguess/status/2133692968674758919)）→ Step 1「丸ごと作り直して一度に切り替えず」の裏付け
- マイクロCVを入れるかの判断軸：メインCVが月30件未満なら学習の材料として検討、月100件以上ならメインCV単独を優先。BtoBは成約まで数週間〜数か月かかるため、料金ページ閲覧や資料DLを中間指標にする（[@signalz_jp](https://x.com/signalz_jp/status/2133427094881251470)）→ 広告運用の設計寄りのため1件として記録のみ

**アクセシビリティ**
- エージェントはボタンにすべき所をdivで書きがち。クリックできるdivにはキーボードフォーカスも役割（role）もなく、一部の利用者が操作できない。jsx-a11yでビルドを落とす（[@theahruhte](https://x.com/theahruhte/status/2133521097471799345)）→ 11-13の @kelvinescka（divにクリック処理をつけてもTabで届かずEnter/Spaceも読み上げも効かない）に続く2件目。Step 6のアクセシビリティ行に追記
- マウスなしでモーダルを使えるか：jsx-a11y・axe-core・Firefoxでroleとnameを見て、手でTabが中に留まるか・Escで閉じてフォーカスが戻るかを試す（[@agentgid](https://x.com/agentgid/status/2133457169307877726)）→ Step 6の既存ルールの裏付け
- 視覚障害者の業務利用では、画面上は保存ボタンでも読み上げが「ボタン」としか伝わらない、入力欄の名前・エラー原因・登録完了が分からない、更新で以前は使えた機能が壊れることがある。導入時だけの確認にしない（[@oiken0802](https://x.com/oiken0802/status/2133464717549330574)、有料記事の告知）→ Step 6（ボタン名・label・状態の読み上げ・再レビューでの退行確認）の裏付け
- BtoBでアクセシビリティが購買要件になっている。買い手からVPATやキーボード・スクリーンリーダー対応を求められる（[@KeelGRC](https://x.com/KeelGRC/status/2133653950238712013)）→ 1件のため記録のみ

- 不採用：UIライブラリ・デザインスキルまとめの宣伝投稿（多数）、制作の募集・告知、関係のないプロダクト告知
## 2026-12-19 追加分（2026-12-18 09:00〜12-19 09:00 JST、X 約220件を確認）

**AIっぽい見え方と直し方**
- AIっぽさをなくす小手先の方法よりも、戦略コンセプトの設計・品質の判断・成果につなげる力が本質であり、そこを押さえればAIっぽさも抜ける（[@10nz](https://x.com/10nz/status/2133717630246883419)）→ 背骨1〜3の裏付け
- 公開中のサイトを測ってFigmaにデザインシステムを起こし、アクセシビリティまで見直してAIのルールにした事例。ゼロからAIに作らせるより、既存資産を人が整理して渡すほうが改修の現場に合う（[@bacon_kobayashi](https://x.com/bacon_kobayashi/status/2133722182639612345)）→ 既存サイト改修時の進め方として1件記録のみ

**情報設計・ヒアリング**
- デザイン案を出してボツ案が出たとき、選ばれた理由だけでなく「選ばれなかった理由」を丁寧にヒアリングすると正解への手がかりが見える（[@MasaDirector](https://x.com/MasaDirector/status/2133869346808267038)）→ Step 8（複数案での判断軸）の補足として1件記録のみ
- 「LPを作りたい」「広告を出したい」といったクライアントの要望と本質的な課題は必ずしも一致しない（[@coeur_crea](https://x.com/coeur_crea/status/2133726288250904722)）→ Step 1（困りごとを聞く）・Step 8の裏付け

**LP/CVR改善・EFO**
- 配信中の記事LP 48本を実測した報告（自己申告・記事告知）：1文の中央値は26字、画像と画像の間の本文53字、最初の申込リンクは本文の8割以降が主流と、一般的な目安とズレがあった（[@CMOAI_icra](https://x.com/CMOAI_icra/status/2133754797492724166)）→ 記事LP向けの参考値として1件記録のみ（保証された基準にはしない）
- クリックは取れるのにCVRが低いとき、広告文とLPの訴求ズレが起きやすい（[@hiro_ads](https://x.com/hiro_ads/status/2133759180129325275)）／検索語句〜クリック〜LP構成の流れにズレがあるとすぐ離脱する（[@kirakushu_ad](https://x.com/kirakushu_ad/status/2133828123808727277)）→ Step 7（メッセージマッチ）の裏付け
- 法人・医院向けのページと問い合わせフォームを在宅の顧客と分けたことで問い合わせが増えた（[@SBj21oSSEqRPLMZ](https://x.com/SBj21oSSEqRPLMZ/status/2134051574016282783)、自己申告）→ Step 2（目的別の導線分離）・Step 3（買い手ごとのページ）の裏付け
- 問い合わせフォームから送信しても送信履歴も返信も来ず、電話するしかないのかという利用者の不満（[@scarletblast](https://x.com/scarletblast/status/2133772613763977592)）→ Step 7（自動返信・受信箱までのテスト送信）の裏付け

**BtoBのリード獲得**
- BtoBでサイトからの問い合わせが増えない原因は、見た目よりもサイトの作り（構造・設計）にあることが多い（[@taka___life](https://x.com/taka___life/status/2133938592024338731)）→ 背骨2・3の裏付け
- 安いCPLで集めたインスタントフォームのリードは電話に出ないゴミリードになりやすい（[@braydenbassmb](https://x.com/braydenbassmb/status/2134009503028752867)）→ Step 7（CPLではなく商談化・申込まで追う）の裏付け
- SaaSのLPで「残り2枠！」のような偽の限定・タイマーはB2Bの買い手に見抜かれ、商談前に信頼を壊す（[@appexfunnel](https://x.com/appexfunnel/status/2133992005084782646)、監査オファー付きのため割り引き）→ Step 3（高額・BtoBは煽らない）の裏付け

**アクセシビリティ**
- バイブコーディングで「アクセシビリティ負債」が溜まりやすい（Smashing Magazine記事の要約）：divで作った偽ボタン、ラベルなし入力欄、フォーカス迷子、ARIA誤用。自動検査で見つかるのは最大40%（ツールによっては13%）で手動確認が必須。後から1行のウィジェットで直そうとして訴訟になった例もあり、最初のプロンプトや開発ルールに要件を入れるべき（[@enochan](https://x.com/enochan/status/2133714267727921445)）→ 偽ボタン・手動確認はStep 6の裏付け。1行ウィジェットによる後付け対策の危険性は1件として記録のみ
- クライアントにアクセシビリティ対応の必要性を聞かれたときの説明：障害者差別解消法の改正、SEOの構造面、全ユーザーの使いやすさ（[@kazm_n18](https://x.com/kazm_n18/status/2133757154985419250)）→ 法的義務の説明の仕方は12-12の @izuizu（Webアクセシビリティ確保自体は努力義務）と温度差があるためルール化はせず記録のみ
- 「上品だから」と本文を薄いグレーにせず、コントラスト比4.5:1以上を数値で確認する（[@astrolabinc](https://x.com/astrolabinc/status/2133789353327444198)）→ Step 6（コントラスト）の裏付け
- バイブコーディングで作ったサイトはアクセシビリティやパフォーマンスが崩れていることが多い（[@syuuen_zetsubo](https://x.com/syuuen_zetsubo/status/2133879344569421853)）→ Step 6・Step 7の裏付け

- 不採用：UIスキルまとめ・ライブラリ紹介・モーション生成ツールの宣伝投稿（多数）、制作者募集、関係のない問い合わせ窓口告知

## 2026-12-20 追加分（2026-12-19 09:00〜12-20 09:00 JST、X 約235件を確認）

**AIっぽいデザインの見え方と直し方**
- コードが通ることと画面が壊れていないことは別。AIに画面を作らせるときは、完了条件にスマホ幅・PC幅の実画面スクショ確認を入れる（[@my_ai_butler](https://x.com/my_ai_butler/status/2134428232112058678)）→ Step 5・Step 7（375px幅確認）の裏付け（スクショ確認を完了条件に含める点は1件目として記録）
- AI生成物を1つずつ直しながら修正理由を言語化した記録：すでに強調されている文字に装飾を重ねない、意味のない装飾は削る、シャドウは目立たせるためではなく文字を読ませるため（[@hide_arugana](https://x.com/hide_arugana/status/2134428711428706781)）→ 背骨4・Step 5・Step 6の裏付け
- 「かわいさ」をハート・星・水玉・蛍光ペン下線などの図形飾りで出すのはAIっぽさ。写真・余白・色・書体・動きで出す（[@ai_jitsumulabo](https://x.com/ai_jitsumulabo/status/2134416123651084442)）→ Step 4・Step 6の裏付け
- 「おしゃれにして」と頼むほどAIの画面は量産型になる。ページをパーツに分け、パーツごとに見本を1枚渡す（[@kawara46](https://x.com/kawara46/status/2134311391045488939)）→ Step 5（見本を見せる）の裏付け
- AIっぽさとして見抜かれる表現の多くは数年前なら堅実なフロントエンドだったが、特定の型を使い回しすぎたことで均質に見えるようになった（[@ItsAdam_UK](https://x.com/ItsAdam_UK/status/2134429098076184937)）→ 冒頭の「新しいAIっぽさ」の裏付け

**情報設計・ヒアリング・ペルソナ**
- LPのペルソナを「30代男性」で止めず「進路に迷い将来が不安」まで深掘ると、コピーの優先順位と配置の根拠が定まる（[@kenta_design38](https://x.com/kenta_design38/status/2134305627249983807)）→ Step 2の裏付け
- 会社を一文で言うときは「誰の・何を・どうする会社か」を素直に書く。きれいなコピーより、AIの引用にもそのまま使われる明確な一文が効く（[@t_mao_probel](https://x.com/t_mao_probel/status/2134089832469033242)）→ Step 1（ブリーフ）・Step 6（詩的キャッチを避ける）の裏付け

**LP/CVR改善・EFO**
- 広告バナーだけ派手な煽りにして誠実なLPへ着地させると温度差で即離脱する。色味・温度感・期待値をFVで揃え、CTA付近に送料や証拠を置く（[@kinryu_ec755](https://x.com/kinryu_ec755/status/2134253809828598145)、[@Pepfounders](https://x.com/Pepfounders/status/2134418200993345769)）→ Step 7（メッセージマッチ・CTA付近のマイクロコピー）の裏付け
- 同一18日間でLPのPVはGoogle広告クリックの3.7〜4.2倍だったため、PVを分母にするとCVRが実態より小さく出る（[@ad_bartolomeo](https://x.com/ad_bartolomeo/status/2134166849864519919)、自己申告）→ Step 7（計測）の参考として1件記録のみ
- スマホでLPを開くとフォームの半分が切れている例（[@bsraveryy](https://x.com/bsraveryy/status/2134409699051143281)）／忙しい読み手向けなのに12項目のフォームを強いる矛盾、まずは最小項目から始める（[@learnwithazhar](https://x.com/learnwithazhar/status/2134295190361739404)、[@actionist_real](https://x.com/actionist_real/status/2134400661660066117)・監査誘導あり割り引き）→ Step 7（375px幅・フォーム項目削減）の裏付け
- ホームページの見出しは「ようこそ」「信頼の品質」などの抽象語を避け、業種・地域・選ぶ理由を入れる（[@nexiiom](https://x.com/nexiiom/status/2134423676057502075)、チェックリスト誘導あり割り引き）→ Step 7（具体的な見出し）の裏付け

**BtoBのリード獲得**
- B2Bサイト973社の調査引用（Quotient）：76%が「営業に相談」を主CTAにしているが、その場で日程調整できるのは5%のみ。53%は予約カレンダーもチャットもなく、37%は14日間返信が来なかった（[@louiejancevski](https://x.com/louiejancevski/status/2134318548474343863)）→ Step 3（手前の一歩）・Step 7（完了後の日程予約・返信テスト）の裏付け
- サービス企業27社の監査報告（自己申告・自社サービス誘導あり割り引き）：13社が返信目安の記載なし、16社が営業時間外の導線なし（[@airasolutionshq](https://x.com/airasolutionshq/status/2134344945301610684)）→ Step 7（いつ誰から連絡が来るか明記）の裏付け
- B2Bの買い手はゼロからではなくスプレッドシートや競合を使っており、乗り換えて「何の手間をやめられるか」を示さないと現状維持を選ぶ（[@appexfunnel](https://x.com/appexfunnel/status/2134400663052558554)、監査オファーあり割り引き）→ Step 3・Step 7（ベネフィット）の裏付け
- 「B2B買い手の72%が価格掲載を期待（Gartner）」「価格非掲載で直帰率38%増（ChartMogul）」といった広く引用される数字は原典に当たらない（[@sinanisoglu](https://x.com/sinanisoglu/status/2134333409824473363)）→ 出典未確認・自己申告の数字を保証値として使わない方針の裏付け

**アクセシビリティ**
- AIは「見た目がすっきりするから」と `outline: none` でフォーカス枠を消しがち。消さずに `:focus-visible` で整える（[@TheDevWhoShips](https://x.com/TheDevWhoShips/status/2134172439043301721)）／AIコード監査で見るべき項目として、divボタン・aria-label・alt・見出し順に加え「フォーカスの枠を消していないか」が挙がる（[@yuu_a_prog](https://x.com/yuu_a_prog/status/2134260340829700244)）→ 既存記録（@Designesy：AI生成23件中12件が`:focus-visible`なし）と合わせ3件の根拠として **Step 6に追記**
- 問い合わせフォームをマウスなしでTabキーだけで通せるか確認する。後付けのオーバーレイウィジェットは不要で、HTML/CSS（DOMとコントラスト）自体を直すほうが有効（[@egmermarketing](https://x.com/egmermarketing/status/2134187034637980150)、[@getaistackdeals](https://x.com/getaistackdeals/status/2134229624863576259)・ツール宣伝あり割り引き）→ 12-19の @enochan（1行ウィジェット後付けのリスク）と合わせ複数根拠として **Step 6に追記**
- 固定ヘッダーでTabフォーカスが隠れる問題（WCAG 2.2 Focus Not Obscured）は `html` に `scroll-padding-top` を指定する（[@Mrzhanggggg](https://x.com/Mrzhanggggg/status/2134174553547161785)）→ Step 6（固定ヘッダーの下に隠れないか確認）の裏付け
- トーストや絞り込み件数などフォーカスを奪わずに出る状態通知は `role="status"`（緊急エラーは `role="alert"`）を付ける（WCAG 4.1.3、[@rajnunna_a11y](https://x.com/rajnunna_a11y/status/2134278864901910762)）→ Step 6（状態の読み上げ）の裏付け
- ライト・ダーク両モードでボタン文字のコントラストをWCAG 2.2 AAで検証（[@KDirnbauer](https://x.com/KDirnbauer/status/2134168751226704002)）→ Step 6（ダークモード両方で測る）の裏付け

- 不採用：UIスキル・プロンプトまとめやカラーツール等の宣伝投稿（多数）、制作案件募集、AIイラスト・動画・ゲーム関連の話題
## 2026-12-21 追加分（2026-12-20 09:00〜12-21 09:00 JST、X 約263件を確認）

**AIっぽいデザインの見え方と直し方**
- 「AIっぽくしないで」と頼んで7業種（カフェ・美容室・爬虫類カフェ・犬カフェ・ブライダル・うどん屋）のサイトを作らせたところ、7回とも生成り色＋明朝体＋テラコッタになり背景とアクセントの色コードまで一致。AIっぽさを消したのではなく2段目の定番に逃げただけ（[@YuiWorksLab](https://x.com/YuiWorksLab/status/2134637411825340574)）→ 冒頭・Step 5・Step 6（紫を避けた先の定番）の強力な裏付け
- デザイン特化モデルJuice-1とClaude Opus 5.5をブラインド比較したZenn記事の紹介：デザインシステムを渡さないと平均順位差3.5だが、決まりとトークンを渡すと0.75まで縮まった（[@enhanced_jp](https://x.com/enhanced_jp/status/2134589962876252649)、1人による各1回生成）→ Step 5（デザインシステムを先に渡す）の裏付け
- AIっぽさ自動検出ルール63件を検証：薄い文字のコントラスト不足・既定フォント・見出し階層飛ばし・紫系配色は拾えるが、カードの入れ子や狭い余白は拾えない。客観的に効く部分と拾えない部分の切り分けが要る（[@muse_kensho_lab](https://x.com/muse_kensho_lab/status/2134465343682965776)）→ Step 5（最後は人の目で潰す）・Step 6（自動スコアに頼らない）の裏付け
- 初期のタイトル画面がAI感強めだったため、「ロゴデザインに合わせてキャラクターやUIのデザインを生成する」方法に落ち着かせた（[@okita_mitsuwo](https://x.com/okita_mitsuwo/status/2134635541601915142)）→ 冒頭・Step 4（案件固有のブランド素材を起点にする）の裏付け
- カンプの数値を「点」で写すのではなく「この余白は可変か固定か」という余白の法則性を実装前に握る（[@wsh__official](https://x.com/wsh__official/status/2134518354157113548)、自社サービスの誘導あり割り引き）→ Step 4（余白スケール）の裏付け

**情報設計・ヒアリング・ペルソナ**
- ホームページの最初の画面で確認する3点：①誰向けか ②どんなサービスか ③次に何をすればいいか（[@CHIHONappaDS](https://x.com/CHIHONappaDS/status/2134768303335768426)）→ Step 7（FVの5〜7秒テスト）の裏付け
- 数千ページのリニューアルを「小さく試す」提案、CVRは悪くないLPを「お問い合わせの中身」から見直す提案（[@takelogtake](https://x.com/takelogtake/status/2134566593011347501)）→ Step 1（丸ごと作り直さない・CVの質）の裏付け

**LP/CVR改善・EFO**
- 見た目の美しさより、見込み客が迷わず判断できる順番で情報が並んでいるかがCVRを左右する（[@daisuke_hiraoka](https://x.com/daisuke_hiraoka/status/2134574592622825955)）→ 背骨2・3、Step 3の裏付け
- ヒーローに同じ大きさ・同じ重さのボタンを2つ（「Start free trial」「Book a demo」）並べたら両方のCVが落ちた。2つ要るなら主ボタン1つ＋もう1つはテキストリンクにする（[@ShirleyPatCRO](https://x.com/ShirleyPatCRO/status/2134678965428121943)、自己申告）→ Step 4（1画面に主ボタン1つ）の裏付け。副CTAをテキストリンクにする具体策は1件目として記録のみ
- 申し込みフォームの見直し7点：外せる項目は外す、必須は連絡に必要なものだけ、スマホで入力しやすく、何のフォームか・次に何が起きるか、個人情報と費用の有無、送信後の返信目安、自分のスマホで送る（[@TOSHI27127](https://x.com/TOSHI27127/status/2134782257865031709)）→ Step 7の裏付け
- 問い合わせフォームはエラーを出さずに届かなくなることがある。サイトを変更した後と数か月ごとにテスト送信する（[@AuraGridLabs](https://x.com/AuraGridLabs/status/2134505573580185867)）／公開前に別アドレスから1通送り、通知受信・迷惑メール確認に加え、入力された返信先へ手動で返して相手側で受信できるかまで確かめる（[@sui_biyori](https://x.com/sui_biyori/status/2134463796747907388)）→ 既存の通知先見直し（@youteacherasia）と合わせ複数根拠として **Step 7（テスト送信の行）に追記**
- 広告出稿前のQAでシークレットウィンドウ＋ダミーUTMでLPを開き、条件一致予約・条件不一致・途中離脱の3経路を通す（[@roshanp](https://x.com/roshanp/status/2134481665259110672)）→ Step 7（流入元の隠し項目・実送信確認）の裏付け

**BtoBのリード獲得**
- 資料ダウンロードを一律にリードとして評価すると、業界動向調査〜比較検討まで温度差が混ざり商談化率のボトルネックを見誤る（[@Take_workstyle](https://x.com/Take_workstyle/status/2134785933056823542)）／リード単価が安くても商談化率や受注までの期間まで見て判断する（[@merciramasser](https://x.com/merciramasser/status/2134766793096831250)）→ Step 7（CPLではなく商談化・申込まで追う）の裏付け
- 従業員1〜10名の小規模B2B企業ほど知名度・信用不足を補うため導入事例を公開すべき（[@anan_e](https://x.com/anan_e/status/2134757239865155745)）／AI検索で競合の施策を調べていた企業から、自社の支援事例経由で問い合わせが来た実体験（[@sicgram](https://x.com/sicgram/status/2134799552196866202)）→ Step 3（導入実績・事例）・Step 7（社会的証明）の裏付け
- 料金ページとFAQ・ヘルプの古い情報が食い違うと買い手の信頼を落とす（[@fetelo12](https://x.com/fetelo12/status/2134657575727890813)、自社AIツールの宣伝あり割り引き）→ 12-11の @techhelpcanada に続く言及だが宣伝を含むため今回は記録のみ
- デモ依頼フォームを業務メールのみに絞り裏側で企業情報を補完し、条件に合うリードにその場で日程予約枠を出す構成（[@getaiform](https://x.com/getaiform/status/2134703609761902598)、事例引用・ベースライン未記載のため数値は参考扱い）→ Step 7（最小項目・完了後の日程予約）の裏付け

**アクセシビリティ**
- 音声読み上げでネットショッピングをする際、商品説明は読めても商品の種類や数量を選択できないことがある（[@oiken0802](https://x.com/oiken0802/status/2134529231879283175)）→ Step 6（主要導線をキーボード・読み上げで最後まで通す）の裏付け
- 電話番号が3分割されているのに自動フォーカス移動しない、入力フォーム上でEnter送信できないUIの不満（[@go_anzennni](https://x.com/go_anzennni/status/2134454524853330159)）→ Step 6（キーボード操作）・Step 7（フォーム入力性）の参考として1件記録のみ
- リポジトリにアクセシビリティ監査・UIコントラスト確認など単一役割のレビュー担当を分けて置いている事例（[@webdevcody](https://x.com/webdevcody/status/2134748265044144349)）→ Step 5（監査を別工程として行う）の裏付け

- 不採用：AIツール・スキルまとめやテンプレート販売の宣伝投稿（多数）、案件募集、AIイラスト・ゲーム・ファッション関連の話題

## 2026-12-22 追加（定期見直し。2026-12-21 09:00〜12-22 09:00 JSTの投稿）

**AIっぽさ・デザインシステム**
- AIっぽいデザインを避けるには禁止事項だけでなく「飾り線を外したら見出しを本文に近づけ前の段落とは離す」のように改善指示とセットで渡す（[@kawai_design](https://x.com/kawai_design/status/2134944466201158048)）→ Step 5（禁止は「やめること→代わりに使うもの」の対で渡す）の裏付け
- ダッシュボードがいかにもAIデザインだと、専門家の関与なくAIだけで作ったツールに見えてバックエンドまで不安になる（[@wurst_design](https://x.com/wurst_design/status/2134878790476238923)）→ 背骨1（AIっぽさが信頼を損なう）の裏付け
- デザインスキルを多数入れるより、1つのデザインシステムを先に定義するほうがAIっぽさを防げる（[@ssupti_](https://x.com/ssupti_/status/2134965471216877945)）／余白の選択肢と各状態（hover・focus・disabled・loading）を先に決めておかないと角丸や余白が崩れる（[@ai_katsuyo_book](https://x.com/ai_katsuyo_book/status/2135008052944478279)）→ Step 4・Step 5の裏付け
- AI生成UIのタイポグラフィ修正は「他は変えず、サイズ最大4段・太さ2種・等幅フォントとeyebrowを外す」のように範囲を絞って指示する（[@sargampr](https://x.com/sargampr/status/2134929509111517396)）→ Step 5（範囲を絞った反復）・Step 6（不要なeyebrow）の裏付け
- 主要なNext.js＋shadcn/uiリポジトリ10件を走査すると、色の直書き・インラインstyle・生ボタンなどデザインシステムからの逸脱が多数起きている（[@sachintwtss](https://x.com/sachintwtss/status/2134969991770542399)、自社ツール宣伝あり割り引き）→ Step 4（トークン化・コンポーネント統一）の参考
- AIはECサイト等の学習データの平均に引っ張られ、高単価やサービスLPでもファーストビューに価格を入れたがる（[@megumi_m0529](https://x.com/megumi_m0529/status/2134926334103310425)）→ 1件、記録のみ

**情報設計・ヒアリング・LP/CVR・EFO**
- クライアントが「広告を出したい」と言っても本当の原因が認知不足や集客導線にあることが多く、要望の背景まで掘り下げるヒアリングが最重要（[@guchi_mkt](https://x.com/guchi_mkt/status/2134841032369918402)）→ Step 1（好みや要望より困りごと・本質的な課題を聞く）の裏付け
- AIに文章を短くさせると大切な情報まで消えることがある。文字数を減らすことと情報を整理することは別（[@tsuna__design](https://x.com/tsuna__design/status/2135037231178055860)）→ Step 3（削る前に常時見せる情報と開く情報に分ける）の裏付け
- 広告とLPのミスマッチは入稿前に①ターゲットと呼びかけの一致 ②特典・無料条件の一致 ③遷移先ボタンの計測動作 の3点で防ぐ（[@kinryu_ec755](https://x.com/kinryu_ec755/status/2134976707342074154)）／リデザイン前に計測修正・広告約束とFV見出しの一致・決済摩擦の除去を行う（[@varelafz](https://x.com/varelafz/status/2135042623891272092)、数値は自己申告）→ Step 7（メッセージマッチ・計測発火）の裏付け
- ブラウザのオートフィル（自動入力）で入力したのに入力扱いにならずエラーで真っ赤になるフォームが多い。input/changeや自動入力の検知、blur・送信時の検証タイミングを整える必要がある（[@marimamiac](https://x.com/marimamiac/status/2134815995349057753)）→ 11-22の @emim（自動入力対応もアクセシビリティ）に続く2件目。Step 7のフォーム項目に追記
- 問い合わせフォームの送信完了画面をスマホで見ると、次に押してほしいボタンが画面外に落ちていることがある（[@hitori_web_yama](https://x.com/hitori_web_yama/status/2135140762387923135)）／テスト送信で未着・自動返信の古さ・スマホでの送信ボタンの押しにくさを確かめる（[@MiraiBridgejp](https://x.com/MiraiBridgejp/status/2134849624158732596)）→ Step 7（スマホからの実送信・完了画面の次の一歩）の裏付け

**BtoBのリード獲得**
- AIに比較表を作らせる時代、「詳細は要問い合わせ」の会社はそもそも比較候補に入らない可能性がある（[@peoplex_eng](https://x.com/peoplex_eng/status/2134947868125602160)）／B2BのLPで料金を隠すメリットとデメリットの整理（[@anan_e](https://x.com/anan_e/status/2135119632113828275)）→ Step 3（料金は「お問い合わせください」で済ませず目安や決まり方を出す）の裏付け
- 問い合わせが増えているBtoB企業の実績は「①効果の数字 ②顧客ロゴ ③詳細インタビュー（反省点含む）」の3点セット。事例は商談化率を押し上げる役割（[@ren_aoi0422](https://x.com/ren_aoi0422/status/2134993555521479022)、外部調査データ引用）→ Step 7（実名・ロゴ・出典のある社会的証明）・Step 3（検討材料）の裏付け
- 資料請求のCPAが合っていても商談設定率が低ければ採算が合わない。商談率・商談獲得単価・受注率・CPOまで追う必要がある（[@shinnosuke_99_k](https://x.com/shinnosuke_99_k/status/2134833766015308233)）／Google広告のLP評価が高くてもB2Bデモにつながらなければ意味がない（[@JoseMorenoPPC](https://x.com/JoseMorenoPPC/status/2135140758025871648)）→ Step 7（手前のCV数ではなく商談化・申込まで追う）の裏付け

**アクセシビリティ**
- 問い合わせフォームでもアクセシビリティ非対応（プレースホルダーのみでラベルなし、色だけのエラー表現、Tab移動不可）は離脱率に直結する（[@kazm_n18](https://x.com/kazm_n18/status/2134848852079575252)）→ Step 4（色だけで伝えない）・Step 6（ラベル・Tab操作）の裏付け
- 自動チェッカーで満点でもキーボード操作でメニューから抜け出せない罠は見つからない。自動化で拾える項目と人によるキーボード・拡大・スクリーンリーダー確認を組み合わせる（[@desaraev](https://x.com/desaraev/status/2135091685344604403)）／自動テスト済み（全テーマのコントラスト）と未実施（人による読み上げ・当事者検証）を分けて記録する（[@iamjamie](https://x.com/iamjamie/status/2134936926117662990)）→ Step 6（自動スコアだけで合格にせず手動で通す）の裏付け
- 出口対応になりがちなアクセシビリティを、新規サイトは企画段階（入口）から組み込む（[@securecat](https://x.com/securecat/status/2134976990461784543)）→ Step 4〜6（設計段階から組み込む）の裏付け

- 不採用：AIツール・スキルまとめやテンプレート販売の宣伝投稿（多数）、案件募集、ゲームUI・ホビー・イベント告知などの無関係な投稿

## 2026-12-23 追加（定期見直し。2026-12-22 09:00〜12-23 09:00 JSTの投稿）

**AIっぽさ・デザインシステム**
- AIは既存のデザインシステム（トークンとコンポーネント）の中で組ませるときに有用であり、トークンを無視してVibe-codeしたページは後片付けの負債になる（[@TheKristenSam](https://x.com/TheKristenSam/status/2135482257645207634)、Brad Frostの指摘を引用）／参考収集・トークン・好み基準（taste.md）を先に揃えることでテンプレート出力から抜ける（[@bnistordev](https://x.com/bnistordev/status/2135343315759378771)）→ Step 4・Step 5の裏付け
- 制作側とは別のAIにデザインシステム基準でUIを監査させ、ブロッカー（フォント未読込等）と具体的な修正案を出させる（[@ciertasskyn](https://x.com/ciertasskyn/status/2135402482448703561)）→ Step 5・Step 6（監査を別工程として行う）の裏付け
- AIでサイトを作れる時代でも安売りの理由にならず、価値は作業時間ではなく「失敗しない順番」と経験に基づく手順書にある（[@METANA_flow](https://x.com/METANA_flow/status/2135165204505796632)）→ 背骨4・Step 5の裏付け

**情報設計・ヒアリング・LP/CVR・EFO**
- ヒアリングで質問して返ってくるのは相手が言語化できた範囲まで。観察することで言葉にできていない違和感まで見える（[@NakatA__](https://x.com/NakatA__/status/2135208974865600751)）→ Step 1の裏付け
- LPに増やすべきはセクション数ではなく、FVでの明確な約束（誰向けか・何が変わるか・次に何をするか）（[@Ayush_Gomber01](https://x.com/Ayush_Gomber01/status/2135450754563633270)）／売上規模のある企業でも「曖昧な見出し」「価格目安の前に11項目の予約フォーム」「FVに実在の顧客証明なし」「タップできない電話番号」で購買意欲の高い客を取りこぼす（[@kuronovaX](https://x.com/kuronovaX/status/2135337558582136886)）→ Step 7の裏付け（タップできない電話番号は1件、記録のみ）
- リンクでないスクショのクリック、押されないデモボタン、電話番号欄での集中離脱など、ヒートマップとセッション録画で見えた摩擦をABテスト仮説に変える（[@OptibaseIO](https://x.com/OptibaseIO/status/2135339370693496973)）→ Step 8（ヒートマップ等で仮説を立てて改善）の裏付け

**BtoBのリード獲得**
- 海外B2B支援会社のChatGPT広告で739クリック集まったが有望リードは0件（[@gptads_ikigai](https://x.com/gptads_ikigai/status/2135208723706482937)、公開事例紹介・数値は自己申告）。比較・相談の途中の人にいきなり「お問い合わせ」を求めず、料金目安・他社との違い・FAQなど「相談の続き」になるページを着地にする → Step 3（手前の一歩・比較検討中の質問に答える）の裏付け
- 実際の顧客サポート質問だけで作った1枚のFAQページがAI回答で最も引用されるページになった事例（[@joshuasethklein](https://x.com/joshuasethklein/status/2135359317478175136)）→ Step 1・Step 2・Step 7（生の質問からFAQを作る）の裏付け
- B2Bの料金ページで「コメントするだけの関係者に同額を払うのか」という稟議の反論を役割別シート料金で解消した例（[@kapozybeze](https://x.com/kapozybeze/status/2135192434674114605)）→ 1件、記録のみ
- B2Bではリード獲得から初回接触までの時間が重要（[@anan_e](https://x.com/anan_e/status/2135482020050710626)）／年末は問い合わせが減り年明け第1週に増えるためすぐ返せる体制づくりが要る（[@AI_BtoB_marke](https://x.com/AI_BtoB_marke/status/2135260984814211440)）→ Step 7（返信体制・連絡目安の明記）の裏付け

**アクセシビリティ**
- 静的スキャンで拾えないキーボード操作の不具合6種：開いたモーダルからTabが背後のページへ抜ける、日付ピッカー内のEscで親ダイアログごと閉じる、×で閉じるとフォーカスがbodyに落ちる、Tab移動後も日付ピッカーが次の欄を覆う、コンボボックスの↓キー無反応、マウス専用のカード全体クリック（[@keyprobedev](https://x.com/keyprobedev/status/2135374808112378363)、自社ツール誘導あり割り引き）／UIキットでダイアログを重ねるとフォーカスが扱えずキー操作不能になる例（[@kobagen](https://x.com/kobagen/status/2135318692221337824)）→ 既存の @senthilk979・@agentgid と合わせて複数根拠が揃ったため **Step 6のモーダル確認に「開いている間はTabが背後に抜けず」を追記**
- 地図・ギャラリー・スライダーなどでピンチや複数指スワイプを強いていないか、ボタンで代替操作できるか確認する（[@nickshiftlives](https://x.com/nickshiftlives/status/2135503426528084072)、WCAG 2.5.1）→ 1件、記録のみ

- 不採用：AIツール・スキルまとめやテンプレート販売の宣伝投稿（多数）、講座告知・案件募集、ゲーム・ホビー・イベント告知などの無関係な投稿

### 2026-12-24 追加収集（前回 12-23 以降の公開検索、約260件を確認し18件を記録）

**AIっぽさ・デザインシステム・制作手順**
- AI生成UIが均質になるのはモデルが余白とレイアウトを毎回推測するため。Apple・Google・IBM等の公開デザインシステムの具体的な余白表・グリッド仕様を参照として渡すほうが「clean modern UI」と指示するより効く（[@Jocker_zero](https://x.com/Jocker_zero/status/2135585671544766749)）／デザインシステムなしでAIに作らせても弱い判断が速く増えるだけ（[@Vincentrate](https://x.com/Vincentrate/status/2135636645621993572)、[@SyberG3](https://x.com/SyberG3/status/2135623186129559616)）→ Step 4・Step 5（デザインシステム先定義・具体的制約）の裏付け
- 現役UIデザイナーの進め方：仕様書→ワイヤーフレーム3案→配色見本を渡してHTML3案→最後は手作業で詰める（[@mina_builds](https://x.com/mina_builds/status/2135721644912156720)）→ Step 3・Step 5（ワイヤー先決・最後は人の手で詰める）の裏付け
- 既存デザインシステム（GitHub Primer）上で同じUIタスクを10回実行したところ、専用ツールなしでは5回中4回が既存ボタンを使わず手書きした。色や余白よりコンポーネント再利用に差が出た（[@tokenrailsAI](https://x.com/tokenrailsAI/status/2135745309821059389)、OSSツール紹介あり割り引き）→ 1件、記録のみ
- 5つのAIコーディングエージェントで250件のダッシュボードを生成した結果、見た目が完全にきれいなまま誤った数値を出したものが66件（例：$536,446を$53.6Mと表示）（[@achxvi](https://x.com/achxvi/status/2135722239383293956)）→ Step 6（偽ダッシュボード・実データ確認）の裏付け

**LP・CVR・ヒアリング・ペルソナ**
- 競合の★1〜3の低評価レビューを50件集めて繰り返される不満を3つに束ね、LPの上部やCTA直下で先回りして答える（[@the_ecom_g](https://x.com/the_ecom_g/status/2135817466488197385)）→ Step 2・Step 7（生の声から不安を拾いページ内で答える）の裏付け
- 「AI-powered productivity for modern teams」のような常套句では5秒で伝わらない。見出しは「誰向け＋結果」、実プロダクト画面をFVに置き、主CTAは1種類を3回繰り返す（[@yeonwoo_cutie](https://x.com/yeonwoo_cutie/status/2135578895122366905)、[@debaray500](https://x.com/debaray500/status/2135705709472096483)）／広告の約束とLP見出しの一致（[@zynable](https://x.com/zynable/status/2135620096492228869)）→ Step 6・Step 7の裏付け
- 公開前チェック：3秒で伝わる見出し、主ボタン1つ、実画面、料金の見つけやすさ、実名・顔写真つきレビュー、スマホ確認、OGPリンクプレビュー、計測、自分のカードでの実決済確認（[@pmitu](https://x.com/pmitu/status/2135646845603061920)）→ Step 7の裏付け
- 冷たい広告流入（特にスマホ）に動画（VSL）だけのLPを当てると離脱する。FVで要点を文章でも伝え、動画の下に流し読みできる説明・証拠・CTAを置く（[@roshanp](https://x.com/roshanp/status/2135552723257115086)）→ 1件、記録のみ
- 使ってみる前にメール登録ゲートを置くと離脱が大きいため、直接試せる導線へ外した事例（[@BraveLu159](https://x.com/BraveLu159/status/2135537094915440955)）／試してから登録させる設計（[@richardreis](https://x.com/richardreis/status/2135665776942072052)）→ SaaS・ツール向けのため記録のみ

**EFO・フォーム・公開後の動作**
- AIで作ったLPは見た目で安心しやすいが、公開後に困るのはフォーム送信や確認メール不達など「動き」の不具合（[@_chiaki_design](https://x.com/_chiaki_design/status/2135843424599507163)）／連休前にもテスト送信とGA4リアルタイム計測を確かめる（[@Huin0417](https://x.com/Huin0417/status/2135872076217278782)）／実際に制作依頼をしようとした相手がHPのフォーム送信エラーで送れずXから連絡した事例（[@ks121134](https://x.com/ks121134/status/2135590886826561839)）→ Step 7（実送信テスト・計測確認）の裏付け
- スマホで必須欄を空のまま送信したとき、エラー表示が画面に見えるか、ソフトキーボードの下に隠れていないか確かめる（[@WPJanitorHQ](https://x.com/WPJanitorHQ/status/2135782500295389357)）→ Step 7（空送信エラー確認）の裏付け、キーボード被りの観点は1件のため記録のみ
- 問い合わせフォームは折り返しに本当に使う項目（名前・電話・メール・質問1つ）だけに絞る（[@deblasiomedia](https://x.com/deblasiomedia/status/2135722101126447546)）→ Step 7（項目削減）の裏付け
- 外部Webサイト作成サービスへの不正アクセスでキャンプ場2施設の問い合わせフォーム入力情報855件が漏えい懸念（[@choco_hill](https://x.com/choco_hill/status/2135561004990038364)）→ Step 7（フォーム入力情報の最小化・機微情報リスク）の補強

**BtoBのリード獲得**
- 中小BtoBでは広告や記事を増やす前に、受け皿のサービスページと似た会社の導入事例を先に整える。「うちに合いそうか」がそこで決まり、社内説明の材料にもなる（[@megumiya_ooura](https://x.com/megumiya_ooura/status/2135571556549919147)）／B2Bの買い手はLPに来る前にRedditやLLMで比較候補を絞っている（[@oleghid](https://x.com/oleghid/status/2135693151700398500)）→ Step 3（BtoBの事例・社内共有材料）の裏付け
- LPに料金を出すとリード数は減りCPLは上がるが、予算が合わない層が落ちた結果であり受注額で返ってくる。公開前にどの指標で判断するか決めておく（[@JoseMorenoPPC](https://x.com/JoseMorenoPPC/status/2135835334097207730)）／同じ予算でも獲得数100件・商談5件より獲得数30件・商談10件のほうが商談単価は半分（[@tomouru_jp](https://x.com/tomouru_jp/status/2135623274977436076)）→ Step 3（料金開示）・Step 7（商談化まで追う）の裏付け
- 冒頭で「誰向けでないか」を明示すると、合う買い手の信頼が速くなる（[@qiannsuomi](https://x.com/qiannsuomi/status/2135825203532026246)）→ Step 7（「おすすめしない人」）の裏付け
- B2B SaaSのデモ依頼1,000社のうち635社が無視、残りも平均返信29時間（RevenueHero 2024引用）。集客前に自分でフォームから送って返信時間を測るべき（[@curioustiwari](https://x.com/curioustiwari/status/2135851850456805790)）→ Step 7（実送信と返信体制確認）の裏付け
- 資料DLが2件でも同一人物の重複DLなら新規リードは1人。CRMで照合して新規獲得と既存リードの再行動を分ける（[@x324628323220](https://x.com/x324628323220/status/2135689372829986983)）→ 1件、記録のみ

**アクセシビリティ**
- AIで作ったWeb UIはマウスを置いてTab / Shift+Tabだけで通し、フォーカスが見えるか・各操作に届き抜けられるかを確認する（[@samsaturn007](https://x.com/samsaturn007/status/2135668746505384255)）／アイコンだけのボタンのaria-label欠落とplaceholder代用の2点がスクリーンリーダーを壊す定番（[@AccessScannerAI](https://x.com/AccessScannerAI/status/2135774936409252237)）／デザインシステム約95パーツをWCAG 2.2 AAで評価した連載公開（[@legalontech_dev](https://x.com/legalontech_dev/status/2135578010376094099)）→ Step 6（キーボード操作・aria-label・label）の裏付け

- 不採用：AIデザインスキル・UIライブラリまとめやテンプレート販売の宣伝投稿（多数）、生成AIイラスト賛否の一般議論、求人・案件募集・挨拶・ゲーム関連の無関係な投稿

### 2026-12-25 追加収集（前回 12-24 以降の公開検索、約245件を確認し22件を記録）

**AIっぽさ・デザインシステム・制作手順**
- ガイドライン整備→要約版→テンプレート化でAIのルール遵守率を80〜100%へ引き上げたプロセスを紹介しつつ、「ルールに沿っていることと、ユーザーにとって優れたUIであることは別の話」と指摘（[@seikei_kin](https://x.com/seikei_kin/status/2135902329513857110)）→ 背骨・Step 4・Step 5の裏付け
- AI生成LPがAIっぽく見える要因として、均等に並んだ角丸カード・規則正しすぎる余白・どこかで見た構図・とりあえずのフェードインを挙げる（[@revolvtech](https://x.com/revolvtech/status/2136098651202330920)）→ Step 6の裏付け
- AIデザインスキルを10個まとめて入れるとルール同士が衝突するため、用途に合う1つを選び別工程で自己レビューを足す（[@Anranxinxin](https://x.com/Anranxinxin/status/2135926113268617504)）→ Step 5（別工程での監査）の裏付け
- パッと見はきれいでも設計・目的がない出力が量産される時代ほど、クライアント理解・課題発見・情報設計の価値が残る（[@kazm_n18](https://x.com/kazm_n18/status/2136067377590866426)）→ 背骨2・Step 1〜3の裏付け

**LP・CVR・情報設計**
- LP変更後に訪問数に対する申込率（CVR）は約25％下がった一方、申込から契約への移行率が9.36％→16.51％（約1.76倍）に上がった事例（[@hidek1_m](https://x.com/hidek1_m/status/2135997619088609434)、数値は自己申告）→ Step 1（CVの質）・Step 7（商談化・契約まで追う）の裏付け
- 1画面目で売り手側の都合（ノウハウ体系や特典）を話しすぎると離脱しやすく、読み手が「自分のことだ」と感じる原因特定から入ると反応が変わる（[@t_i327](https://x.com/t_i327/status/2136056558262125047)、クリック率2倍近くは自己申告）／「Revolutionize your workflow」などの常套句を禁じ、見出しは読み手が得る結果を短く書く（[@Galo2027](https://x.com/Galo2027/status/2135888195153727664)）→ Step 3・Step 6・Step 7の裏付け
- 全面リニューアルの前にまずスマホの1画面目（3秒で伝わるか）、ボタン直前の不安解消（料金・納期・断り方）、フォームの余計な項目の3か所を見て離脱箇所を特定する（[@Ryu1524358](https://x.com/Ryu1524358/status/2136206141713469944)）→ Step 1（全面刷新前の確認）・Step 7の裏付け
- 公開前にDevToolsだけでなく実機の375pxスマホで確認し、ヒーロー画像の圧縮・CLS修正・フォーム／WebhookがDBに届くかを確認する（[@debmalyasen37](https://x.com/debmalyasen37/status/2135948589209977073)）→ Step 7（375px確認・実送信確認）の裏付け
- ローカルサービス向けLPの改善点として上部のタップ発信（Tap-to-call）、ボタン付近のレビュー、料金目安、3項目以内のフォーム、電話計測を挙げる（[@brandsurge23](https://x.com/brandsurge23/status/2136114677990003172)）→ 12-23の @kuronovaX に続くタップ発信の言及だが短文リストのため記録のみ

**EFO・フォーム・公開後の動作**
- 送信完了表示が出てもリードが消える原因として、裏側のエラー、SPF/DKIM不備による迷惑メール入り、控え未保存、完了画面の破損、スマホのキーボードで送信ボタンが隠れる問題を挙げる（[@MilivojJov79998](https://x.com/MilivojJov79998/status/2136244124265386395)、チェック集リンクあり割り引き）→ 12-24の @WPJanitorHQ と合わせて複数根拠が揃ったため **Step 7に「スマホでソフトキーボードにエラーや送信ボタンが隠れないかも確認」を追記**
- BtoB製造業などの問い合わせフォームで「お問い合わせ内容」が大きな自由欄1つだけだと発注者が何を書くか迷い「見積もりをお願いします」だけになりやすい。サイト上で得意と見せている条件と揃えた選択項目を自由欄の上に置く（[@fuun_press](https://x.com/fuun_press/status/2135927795817812369)）→ 1件、記録のみ
- 最初に本当に必要な項目だけ必須にし、部署名・役職・ふりがな・住所などは外すか任意にして返信で聞く。自分で一度送って面倒な箇所を削る（[@webgenba_note](https://x.com/webgenba_note/status/2136026185369063675)、[@winter_inc_jp](https://x.com/winter_inc_jp/status/2136049495347450325)）／リードの質を絞る質問を1つ足すトレードオフはテストする価値がある（[@BlessedMaketer](https://x.com/BlessedMaketer/status/2136200238566433143)）→ Step 7（項目削減・質を絞る質問は1問まで・実送信確認）の裏付け

**BtoBのリード獲得**
- 自社BtoBサイト5つの直近90日検証で、AI検索流入は通常検索よりCVRが4.39倍高く、記事着地後の遷移先87.5％が問い合わせ・製品・トップ・料金ページだった（[@_fukuda_sol](https://x.com/_fukuda_sol/status/2136024092885016848)、数値は自己申告）／ClutchのBtoB買い手576名調査（2026年12月公開）で38％がAIツールから検索を開始（[@louiejancevski](https://x.com/louiejancevski/status/2136131166700785768)）→ Step 3（料金・製品・事例ページの整備）の裏付け
- 比較ページ整備に加え、問い合わせフォームの認知経路に「ChatGPTなどのAI」を足してアクセス解析に出ない流入を把握する提案（[@t_mao_probel](https://x.com/t_mao_probel/status/2135888686260858987)、Tally事例の紹介）→ 1件、記録のみ
- AIエージェントが料金を引用するため、料金表はJSのみのウィジェットではなくプレーンHTMLで描画する（[@Codivion](https://x.com/Codivion/status/2136174436260671543)、自社計測ツール宣伝あり割り引き）→ Step 3（料金条件）・Step 7（ソース表示に見出し・本文が入っているか）の裏付け

**アクセシビリティ**
- ユーザー自身の情報を聞く入力欄は `label` と `type="email"` だけではWCAG 1.3.5を満たさず、適切な `autocomplete` 属性が必要（[@EqualizeA11y](https://x.com/EqualizeA11y/status/2136197754829381684)）→ 11-22の @emim・12-22の @marimamiac と合わせて複数根拠が揃ったため **Step 7の自動入力の記述に「autocomplete属性の指定」を明記**
- UIパーツ評価連載 #2でリサイザーのWCAG 2.5.7（ドラッグ動作）判定とドラッグ不要の代替操作・境界線の見つけにくさを解説（[@legalontech_dev](https://x.com/legalontech_dev/status/2136002686952866204)）→ 12-23の @nickshiftlives（ピンチ・複数指スワイプの代替）と関連するがアプリ固有パーツ寄りのため記録のみ
- AIに管理画面を作らせると見た目は100点でも、ドラッグ無反応・検索メニューがマウス専用・カレンダー崩れなど触ると壊れる（[@qiuqiuqiu245](https://x.com/qiuqiuqiu245/status/2136056290531279166)）／アクセシビリティは最後のチェックではなく最初のワイヤー段階から組み込む（[@helloaksarkar](https://x.com/helloaksarkar/status/2136039185857630235)）→ Step 3〜6（設計段階からの組み込み・キーボード操作確認）の裏付け
- FAQアコーディオンにJSライブラリを入れずネイティブの `<details>` / `<summary>` を使えば軽量でキーボード操作も標準対応する（[@VikenLakkad9123](https://x.com/VikenLakkad9123/status/2136080558912590176)）→ 1件、記録のみ

- 不採用：AIデザインスキル・プロンプト集・テンプレート販売の宣伝やDM誘導投稿（多数）、暗号資産・求人・イベント告知・無関係な投稿

### 2026-12-26 定期見直し（日本語・英語の公開検索 約183件から19件を記録）

**AIっぽさ・デザインシステム・制作手順**
- AI生成UIの修正セッション4,000件超を振り返った分析で、繰り返し出るミスとして「行動に不要な説明文・サブ説明」「開発内部の用語・同一概念の表記ゆれ」を挙げている（[@otikoatx](https://x.com/otikoatx/status/2136292592497074418)）／AIっぽい画面の典型として「多すぎるカード・不要なバッジ・ランダムなグラデ・誰も求めていない説明文（Explanations nobody asked for）・アイコン乱用」を挙げ、良いUIの基準を定義せずに「プロっぽくして」と頼むのが失敗の原因と指摘（[@Sujay__Raj](https://x.com/Sujay__Raj/status/2136447337807429837)、プロンプト紹介あり）→ 複数根拠が揃ったため **Step 6の文言行に「行動に不要な説明文」と「行動に不要な説明を消す」を追記**
- 「かっこよくして」「プレミアム感を出して」の曖昧な形容詞をやめ、Apple・Google・IBM等の公式デザインシステム（トークン・余白スケール・文字スケール・階層・アクセシビリティ基準）をAIに渡すと一貫性が上がる（[@blackright0](https://x.com/blackright0/status/2136452638153589164)）／数百案件のLP設計をAIに掛け合わせる際、最初に「この段階では構成案やコピー案を作らないで」と止めて情報設計から入る（[@etsuhiko_kondo](https://x.com/etsuhiko_kondo/status/2136265166480355445)）→ Step 3〜5の裏付け
- AIの出力は平均値に寄るが、一般ユーザーが求めるのは必ずしも洗練されたプロっぽいUIではなく見慣れた形の場合もあり、常にunslopが最適とは限らない（[@gonsun177](https://x.com/gonsun177/status/2136302665865052376)）→ Step 6の注意書き（ターゲットが見慣れた型を好むなら従う）の裏付け

**ヒアリング・LP/CVR改善・EFO**
- 初回ヒアリングで聞き忘れると後で効いてくる質問として「最後に決めるのは、どなたですか？」を挙げている（[@iikanji_honyaku](https://x.com/iikanji_honyaku/status/2136299697614561511)）→ 1件、記録のみ
- LPの摩擦は機能不足ではなく、何をしているか・なぜ今気にするべきかを理解するのに10秒も考えさせることから起きる（[@PageLensCRO](https://x.com/PageLensCRO/status/2136369540963733820)）→ Step 7（FVの5〜7秒テスト）の裏付け
- サイト内の全フォームを実際に送信し、サンクスページに遷移せずその場に「ありがとう」と出すだけのフォームはページ遷移CVが計測されないと注意喚起（[@vakninliorcom](https://x.com/vakninliorcom/status/2136280821241634950)）→ Step 7（実送信と計測イベント発火の確認）の裏付け

**BtoBのリード獲得・料金ページ**
- SaaS料金ページは機能一覧ではなく「意思決定の画面」。30項目の機能比較から上限を推測させるべきではない（[@Rusafy](https://x.com/Rusafy/status/2136479215440875707)）／BtoB料金ページに載せる優先順位は「1. 実際の価格 2. 各プランが誰向けか 3. 上限を超えたときどうなるか 4. 顧客の声 5. 40行の機能比較表（最後）」（[@growthwithabhi](https://x.com/growthwithabhi/status/2136479278342586452)）→ 12-12の @danilmub（隠れた上限・解約条件への不安）と合わせ3件の根拠が揃ったため **Step 3の料金の記述を「長い機能比較表より先に『各プランが誰向けか・価格の目安や決まり方・上限を超えたときの扱い』を示す」へ具体化**
- 1,346社のBtoBサイト監査で69.2%が料金を隠し、46%は料金ページに価格表記がゼロ。AIエージェントも価格を確認できないと候補に入れられない（[@jasonlk](https://x.com/jasonlk/status/2136575271763329236)、[@saastr](https://x.com/saastr/status/2136530004880048291)、自己申告調査）／料金が「要問い合わせ」だとAI検索の予算フィルタで候補から外れる（[@YU_SUKESHIMIZU](https://x.com/YU_SUKESHIMIZU/status/2136368906860470605)）／料金を隠すと買い手の警戒が興味より先に立つ（[@Ryu1524358](https://x.com/Ryu1524358/status/2136433109977460859)）→ Step 3の料金開示ルールの裏付け
- お客様が次に進めるのは決心がついたときではなく「社内で次に話す相手に見せられるもの」が手元にできたとき（[@webcompany_jp](https://x.com/webcompany_jp/status/2136364343549935867)）／導入事例はリード獲得数だけでなく、商談中の活用イメージや社内説明の材料として機能する（[@kuni92lp](https://x.com/kuni92lp/status/2136277755805462966)）／BtoBの発注先選びは営業と初めて話す時点で58.5%が1〜3社に絞っている（[@tomita_tatap](https://x.com/tomita_tatap/status/2136293930815930427)、自己申告数値）→ Step 3（社内共有できる材料・商談前の検討プロセス設計）の裏付け
- BtoB商談予約ファネルの比較で、申込完了率が高いフォーム（16.6%）より完了率は低い（10.9%）が商談予約率・予約単価が良いフォームのほうが成果が高かった。完了数ではなく商談予約数で判断すべき（[@roshanp](https://x.com/roshanp/status/2136590337217007789)、自己申告データ）→ Step 7（手前のCV数ではなく商談化まで追う）の裏付け

**アクセシビリティ**
- AI生成アプリでは名前のないボタンが通常の2倍（29.8% vs 14.9%）、見つかった635件の70.4%がアイコンのみのボタン。ラベル必須の共通アイコンボタン部品で防ぐ（[@desaraev](https://x.com/desaraev/status/2136535821125886452)、自己申告調査）／スクリーンリーダー視点で読ませると「Button, button, image」になるため全コントロールへの命名・画像説明・フォーカス順を確認する（[@imdhirajchouhan](https://x.com/imdhirajchouhan/status/2136469512828641621)）→ Step 6（アイコンだけのボタンにaria-label・フォーカス順確認）の裏付け
- 自動検査はalt抜けとコントラスト不足は拾えてもスクリーンリーダーで意味が通るかは見られないため、実キーボード・読み上げ確認が必要（[@rajnunna_a11y](https://x.com/rajnunna_a11y/status/2136284454381310260)）／予約フォームはマウスを置いて正常送信と未入力エラーの2パターンを試し、現在位置・修正・送信完了が分かるか確認する（[@pawelskurski](https://x.com/pawelskurski/status/2136278797469028655)）／薄いグレー文字は良いモニターで見えても屋外のスマホで消えるため目視せず4.5:1の数値で測る（[@larohndale](https://x.com/larohndale/status/2136363802442531271)）／EC上位500社の訴訟の半分はフォーカス枠・読み上げ非対応の選択UI・赤色だけのエラー表示など基本の抜け（[@r4j35h_](https://x.com/r4j35h_/status/2136350645070471651)、自己申告引用）→ Step 4・6・7の裏付け
- UIパーツ評価連載 #3でボタンやリスト項目のホバー時の見た目変化のWCAG判定を解説（[@legalontech_dev](https://x.com/legalontech_dev/status/2136344708368785817)）→ 記録のみ

- 不採用：AIデザインスキル・プロンプト集・テンプレート販売の宣伝やDM誘導投稿（多数）、求人・イベント・ウェビナー告知・暗号資産・無関係な投稿

### 2026-12-27 定期見直し（日本語・英語の公開検索 約168件から27件を記録）

**AIっぽさ・AIでの制作**
- AIに作らせたUIの直しは8ステップのプロンプトより「装飾で高級感を出すな／見た目のために機能を消すな／実際に画面を見ずに確認したと言うな」という禁止と、同じデータ・同じ画面幅でのビフォーアフターのスクショ確認が効いている（[@Codex_Base](https://x.com/Codex_Base/status/2136643185283879032)、プロンプト紹介）／価格表の「$250」を「$250 / 12 months」に変えただけで601件のテストは通ったまま本番の価格処理が壊れた。以後、マージごとにデスクトップとモバイルのスクショ確認を回し、初回で古い文言も見つかった（[@Stoneham_SD](https://x.com/Stoneham_SD/status/2136824829286482410)、自己申告）→ 12-20の @my_ai_butler（完了条件にスマホ幅・PC幅の実画面スクショ）と合わせ3件の根拠が揃ったため **Step 5の4に「完了はAIの自己申告ではなく、375px幅とPC幅の実画面スクショ（before/after）で判断する」を追記**
- 「premium」「modern」「expensive」と頼み直しても同じ中央寄せヒーロー・グラデ見出し・カード3枚になる。より良いプロンプトでも同じテンプレの山から引く（[@startupfoundr_](https://x.com/startupfoundr_/status/2136870895553532046)）／色やボタンを変えてもAIっぽいままなので、修正を繰り返すより最初から見本を渡す（[@hiro44_pino](https://x.com/hiro44_pino/status/2136693233224966201)、ツール紹介）／深掘りしないままの初回出力はAIっぽい。欲しい結果を先に置き、経験を言葉にして渡したら出力が変わった（[@dambo150](https://x.com/dambo150/status/2136779063918555545)）→ Step 5の2（形容詞ではなく見本と制約）の裏付け
- AIは盛るのは得意だが引き算は不得意。AIっぽさを消すには徹底的な引き算（[@nmdev_v](https://x.com/nmdev_v/status/2136751922124366090)）→ Step 6（説明できない装飾を削る）の裏付け
- 広告代理店の実務では「AIっぽくてもクリック・CVされるデザイン」もあり、消費者目線でAIっぽさは必ずしもマイナスではない（[@SHINOWEB1](https://x.com/SHINOWEB1/status/2136715234614403169)）／フォントなどの見た目より情報設計の問題（[@takiyuco](https://x.com/takiyuco/status/2136789595790655834)）／無駄な動きと広すぎる項目間隔、統一感のない文字サイズで何を伝えたいか分からない。演出以前に情報設計がだめ（[@MaltAlvis_14](https://x.com/MaltAlvis_14/status/2136836300993163735)）→ 背骨の考え方2・3と、Step 6の注意書き（読み手が見慣れた型を好むなら従う）の裏付け
- AIで書いたLPの文言は見出しに謎の句読点、どこもかしこも鉤括弧になりやすいので、ライティングは自分でやる（[@yume_amehure](https://x.com/yume_amehure/status/2136766505945804955)）→ 1件、記録のみ

**LP/CVR・メッセージマッチ**
- AIで広告の切り口を量産しても、クリックを汎用のトップページに流すと3秒で離脱される。広告の前にLPとのメッセージマッチを点検する（[@MedfordPL](https://x.com/MedfordPL/status/2136903137193590819)）／「HSA/FSAで買える」「30%オフ」と訴求した広告の先のチェックアウトでその条件が使えない例。実際の買い手として自分のチェックアウトを試していないことによる漏れ（[@kennyhkim_](https://x.com/kennyhkim_/status/2136869651833557448)）→ Step 7（メッセージマッチ・実送信の確認）の裏付け
- LPのファーストビューで「何の商品か・どんなメリットか・次に何をしてほしいか」を初めての人に伝える（[@design_0to1](https://x.com/design_0to1/status/2136782463313813749)）→ Step 7（FVの5〜7秒テスト）の裏付け

**EFO・フォーム**
- 問い合わせフォームは名前・電話・内容の3つで十分。会社名や予算まで最初に聞くと閉じられる。聞きたいことは返信で聞く（[@craftweb_sendai](https://x.com/craftweb_sendai/status/2136781871631769633)）／モバイルのチェックアウトは任意項目を削り、請求先を配送先と同期、パスワード要件の強制をやめ、アカウント作成はサンクスページへ（[@Evertherstudio](https://x.com/Evertherstudio/status/2136740483871465815)、数値は出典不明）→ 既存のフォーム項目削減ルールの裏付け
- フォーム改善は「入力を完了できる人を増やす」を目標に、「必要な情報が取れること」を条件として残すと施策を選びやすい（[@Rachel_hkz](https://x.com/Rachel_hkz/status/2136752850906779880)）→ Step 7（CVの質を守る）の裏付け
- 入力欄の記入例（プレースホルダー）が今の項目と合っているか見直す（[@tokitori_x](https://x.com/tokitori_x/status/2136749605496692984)）→ 1件、記録のみ

**BtoBのリード獲得・料金ページ**
- 新しい料金ページは、顧客に自分の実際の使用量で来月の請求額を見積もってもらって試す。営業に聞かないと分からないなら申込前の摩擦（[@SparshGaur369](https://x.com/SparshGaur369/status/2136733878391865416)）→ Step 3（価格の目安や決まり方を示す）の裏付け
- 自社サイトでデモ依頼をテスト送信し、予約せずに閉じてみる。5分以内に担当者の名前つきフォローがCRMに入らなければ、リード獲得を増やす前の問題（[@DhruvJain08](https://x.com/DhruvJain08/status/2136701602232762867)）→ Step 7（受信箱・自動返信までのテスト送信）の裏付け
- 英国の公共部門向けソフトウェア事業者378社でトップページから料金ページへリンクしているのは24%、他のBtoB SaaSでは48%。入札経由の販売ではトップページの役割が変わる（[@ahughesstudio](https://x.com/ahughesstudio/status/2136807590256423103)、自己申告調査）→ 記録のみ
- BtoB SaaSのCVが伸びないとき、料金ページやデモ台本を書き直す前に、どの顧客が残って払っているかに基づかない想定顧客像を疑う（[@prosperityaiai](https://x.com/prosperityaiai/status/2136726423276552320)）→ Step 1・2（実在の上位顧客から読み手を描く）の裏付け

**アクセシビリティ**
- Claudeは見えにくい薄いグレーの入力欄を好むので、入力欄の枠とアイコンにもコントラストを（[@lakedeworld1](https://x.com/lakedeworld1/status/2136740004244406275)）／ブランドカラーに白文字はWCAGに落ちやすい（[@Sanjibsah20](https://x.com/Sanjibsah20/status/2136840098381771090)）／WordPressテーマSWELLのボタン初期色は白文字との比が赤3.48:1・青3.36:1・緑1.84:1で4.5:1に届かない（[@motoki_design](https://x.com/motoki_design/status/2136779265039310973)）→ Step 4・Step 6（主ボタン・入力欄の枠を数値で確認）の裏付け
- ロゴはWCAG 1.4.3のコントラスト要件の例外だが、同じ色のメニューリンクは4.5:1が要る（[@colorsinspo](https://x.com/colorsinspo/status/2136786608871350278)）→ 記録のみ
- 申込フォームをマウスを使わず最後まで送れるか。キーボード操作・読み上げ・文字拡大で確認し、直しきれなかった点は一覧にして運用担当へ渡す（[@ren_it_career](https://x.com/ren_it_career/status/2136688595909988575)）→ Step 6・7の裏付け
- 装飾アイコンのalt：誰にとって意味があるかで判断が変わる（[@kippou_i](https://x.com/kippou_i/status/2136706471656309203)）→ 記録のみ

- 不採用：AIデザインスキル・GitHubリポジトリ集・プロンプト集・テンプレート販売の宣伝（多数）、ココナラ出品・LP診断・比較サイト等の宣伝、情報漏洩ニュース・政治・無関係な投稿

### 2026-12-28 定期見直し（日本語・英語の公開検索 約227件から18件を記録）

**AIっぽさ・AIでの制作**
- AIで作ったLPの見出しがAIっぽい原因は、改行位置を作るためだけに入った意味上不要な読点だった。外すと人が書いた見出しに近づいた（[@kuji_hisashi](https://x.com/kuji_hisashi/status/2137292446081880092)）→ 12-27の @yume_amehure（見出しの謎の句読点・鉤括弧の多用）、既存の「〜を、もっと〜に。」型コピーの記録と合わせ3件。Step 6のAIっぽさ表（文言）に反映
- AIっぽい資料の原因は装飾より「全ページが主役」なこと。受け手が覚えて帰る1枚を先に決め、ほかは引く（[@vagabond_hawk17](https://x.com/vagabond_hawk17/status/2137133391065776617)）→ Step 3「主役を1つ」の裏付け
- 「AIっぽいダサいUIを直す10の原則」を同じ請求書画面に当てた比較（偽物の写真・きらきらアイコンを避ける等）（[@proxyhikaru](https://x.com/proxyhikaru/status/2137119788887646241)）／引き算は色や枠線だけでなく日付の書き方やページ幅まで揃える（[@nmdev_v](https://x.com/nmdev_v/status/2137141944937521563)）→ 既存ルールの裏付け
- 「おしゃれで高級感のある」と形容詞で頼まず、数値のルールを先に縛りとして渡す（[@lvhlis](https://x.com/lvhlis/status/2137203654209818649)、プロンプト配布あり割り引き）／「clean, modern, premium」をやめ、余白スケール・文字の階層などのトークンを渡す（[@Gasperagency](https://x.com/Gasperagency/status/2137308910297973149)）／部位の名前を知らないと狙いと違う所が変わるので、AIに用語を教えてもらう（[@andrewallday](https://x.com/andrewallday/status/2137213404855091301)）→ Step 4・5（形容詞ではなく素材の言葉・見本・トークン）の裏付け
- 1つ目のモデルに実装させながら選んだ判断を記録させ、2つ目のモデルに却下された案を擁護させる2段構え（[@netkreatives](https://x.com/netkreatives/status/2137090009933005214)）→ Step 5「監査を別工程に」の裏付け
- LPの架空の数字（「12,481人の満足ユーザー」）は誰も報告しないバグ（[@TheRealQAGuy](https://x.com/TheRealQAGuy/status/2137209443175502228)）→ Step 6（架空っぽい素材・数字を使わない）の裏付け

**情報設計・LP/CVR**
- LPは見た目より先に、構成・原稿がテキストの段階で足りないブロックを探す（[@CMOAI_icra](https://x.com/CMOAI_icra/status/2137029914113315035)、プロンプト配布あり割り引き）→ Step 3の裏付け
- 訪問者が尋ねる順に答える（何？→自分にも効く？→どう役立つ？→比較→…）（[@xmuhammadtalha](https://x.com/xmuhammadtalha/status/2137136408741748996)）／広告で売った鋭い一点（診断・計算機など）とLPの広い訴求がずれると活性化が落ちる。広告の見出し・ビジュアル・最初の行動をFVで合わせる（[@DM5upermarket](https://x.com/DM5upermarket/status/2137205161986818085)）→ Step 3・Step 7（メッセージマッチ）の裏付け
- 検証は訴求→デザイン→サイズ→LPの順で、全部を同時に変えない（[@kinryu_ec755](https://x.com/kinryu_ec755/status/2137151565094076902)）／いちばん落ちている場所を1つだけ直す（[@shabu_ad](https://x.com/shabu_ad/status/2137127348327649406)）→ Step 8の裏付け

**フォーム・EFO**
- 問い合わせフォームは最初に必要な情報だけ、選べるものは選択肢、自由記述は1つ。聞く側の都合より答える側の負担で決める（[@T_DESIGN_WORK](https://x.com/T_DESIGN_WORK/status/2137028385779986937)）／入口は名前と連絡先と一言で十分、詳細は話してから聞く（[@koi_chan88](https://x.com/koi_chan88/status/2137332708187476376)）→ Step 7の裏付け

**BtoBリード獲得**
- デモ依頼に5分以内に返信しても、買い手が入力した質問を無視すれば失敗（1,000社へのデモ依頼調査の引用、[@RevGap](https://x.com/RevGap/status/2137243825747738643)、自己申告・宣伝あり）→ 記録のみ
- 少額の広告予算を5媒体に分けると各媒体のCVが月数件にとどまり、商談化・受注まで判断できない（[@anan_e](https://x.com/anan_e/status/2137293963136770510)）→ 記録のみ（Step 3「計測が商談化まで追えていなければ」に近い）

**アクセシビリティ**
- 赤い注意書きは背景を白から薄いグレーに変えただけで4.60→4.11と基準を下回った。「背景は変えず本文のコントラスト比を4.5以上にして、数値も教えて」と頼む（[@ai_wakaru_use](https://x.com/ai_wakaru_use/status/2137050863462220159)）→ Step 4・Step 6（数値で確認）と再レビューの退行チェックの裏付け
- コントラスト5.34:1〜、操作部品の枠3.21:1以上、375pxまで横あふれゼロを公開条件にした例（[@paulopierrondi](https://x.com/paulopierrondi/status/2137254696528273444)、自社製品の告知）→ 既存ルールの裏付け
- コントラスト比やスマホ320px幅での崩れを自動検出する診断の紹介（[@KoichiroNakamur](https://x.com/KoichiroNakamur/status/2137188892956922157)）→ 記録のみ（自動検査だけで合格にしない既存ルールは維持）

- 不採用：AIデザインスキル・GitHubリポジトリ集・プラグイン・テンプレート販売の宣伝（多数）、制作代行の営業、感想だけの投稿、ゲーム・資料など対象外の話題

### 2026-12-29 定期見直し（日本語・英語の公開検索 約176件から14件を記録）

**AIっぽさの見え方と直し方**
- 「実装しながら、プロンプトになかった見た目・設計の判断を一覧にして、それぞれほかに考えた案と一緒に最後に出して」という指示でスロップを避ける（[@trq212](https://x.com/trq212/status/2136923689232855137)）／同じ指示の日本語紹介。AIが黙って決めた部分が「決めたこと・ほかの案・理由」の表で見える（[@claud_fukugyo](https://x.com/claud_fukugyo/status/2137593351457120553)、[@short_momai](https://x.com/short_momai/status/2137497045653127382)）→ Step 5 に追記
- AIスロップのダッシュボードを、構造→面→データ→タイポグラフィの層ごとに詰めて2時間で直した。スロップは誰も決めなかったときに出るもの（[@brenoguerraw](https://x.com/brenoguerraw/status/2137642146807103565)）／AIスロップはモデルではなく既定値の問題。実際のデザインシステムを渡せば紫グラデは消える（[@panxi69606793](https://x.com/panxi69606793/status/2137642549112381807)）→ 背骨の考え方1・Step 5 の裏付け
- うまくできた1枚をAIに見せ、色・文字の大きさ・余白を書き出させ、なぜ見やすいかを1行ずつ付けて次の依頼に貼れる形にする（[@piske_cc](https://x.com/piske_cc/status/2137683517781999647)）→ Step 5（見本を見せる）の裏付け
- 画面間で見出し・ボタン位置・余白・時刻表記を揃える、見れば分かる操作に完了通知を出さない、エラーは何が起きて次に何をするかを伝える（[@nmdev_v](https://x.com/nmdev_v/status/2137486171165032651)）→ 既存ルールの裏付け

**LP/CVR改善**
- コピーを書き直す前に、スマホでCTAまで届いているか、離脱前に何を見ているか、押せそうで押せない要素がないかを確かめ、1つ変えて測り直す（[@cortalityhq](https://x.com/cortalityhq/status/2137560445426774239)）／離脱位置はCVRよりリプレイのスクロール停止位置で分かる（[@joshuasethklein](https://x.com/joshuasethklein/status/2137551838706839579)）→ Step 8 の裏付け
- CROツールの注文数がShopifyと合っているか。壊れたスマホ用スクリプトがセッションを落としCVRを高く見せることがある。ABテストの前に計測を監査する（[@benschreiber_](https://x.com/benschreiber_/status/2137662548837106116)）→ Step 7（計測イベントの発火確認）の裏付け
- 発送の締め切り時刻をカートボタンの横に置く。「早く届く」は主張、締め切り時刻は事実（[@oliverkenyon](https://x.com/oliverkenyon/status/2137566122689937474)、EC向け）→ 記録のみ

**フォーム・EFO**
- 問い合わせフォームは最初は名前・連絡先・内容の3つで足りることが多く、会社名や予算は返信のやりとりで聞く（[@amble_tokyo](https://x.com/amble_tokyo/status/2137383262016475541)、[@roombydev_jp](https://x.com/roombydev_jp/status/2137518529624813683)）→ Step 7 の裏付け

**アクセシビリティ**
- AIで作った申込フォームはキーボードだけで入力→次へ・戻る・訂正→送信→完了まで一続きで確認すると詰まりが見える（[@saj_aibusiness](https://x.com/saj_aibusiness/status/2137530691961122833)）→ 既存ルールの裏付け
- 黄色背景に濃いグレー文字はコントラスト比6.17:1で基準を超えても読みにくかった。黄色を使う面積から見直す（[@tedekku0323](https://x.com/tedekku0323/status/2137645899249832306)）→ 1件、記録のみ（数値の合格だけで済ませない既存方針に近い）

- 不採用：AIデザインスキル・GitHubリポジトリ集・プロンプト集の紹介（多数）、LP改善・サイト監査の営業、感想だけの投稿、パッケージ・カラオケ・スマホ設定など対象外の話題

## 2026-12-30 追加（定期見直し。2026-12-29 09:00〜12-30 09:00 JSTの投稿、X 約167件を確認）

**LP/CVR改善・BtoBのリード獲得**
- SaaSのGoogle広告でLPを比べると、フォーム送信が最も多いページが勝ちとは限らない。入力が楽なフォームはスパムや買わない人も通す。テストのリードを着地ページつきでCRMに入れ、営業が受け入れた件数で比べる（[@jurefuzul](https://x.com/jurefuzul/status/2137722774139670805)）／BtoBのリード獲得では、営業が実際に有望と判断したリードを渡してから録画やデータを見させないと「フォームを埋める人」を探すのがうまくなるだけ。広告とページの不一致を最初に見る（[@quentincomevaa](https://x.com/quentincomevaa/status/2137856439053877353)）／広告の良し悪しで揉めるのは、何件たまったら判断するかを決めていないから。問い合わせ3件で結論を出すと翌月に逆になる（[@AI_BtoB_marke](https://x.com/AI_BtoB_marke/status/2138044327884644747)）→ Step 8 に追記
- 摩擦ゼロの3項目の自動入力フォームでリードがCSVに放置されると「質が低い」と言われがち。意図の高いフォーム形式と即時の連携に変える（[@quentincomevaa](https://x.com/quentincomevaa/status/2137935348822880445)、運用者の経験談）→ 既存の「リードの質を絞る質問は1問まで」の裏付け
- 曖昧なヒーローの標語をやめ、何をする誰向けかを10語以内で。ファーストビューに装飾ではなく実際の製品画面、主ボタンの横に具体的な一言の証拠（[@Jacksunosk4](https://x.com/Jacksunosk4/status/2137813832638886383)）→ 既存の「実物のないヒーロー」「主役1つ」の裏付け
- 紹介前にスマホで開き、投稿の訴求とLPの1画面目が一致しているかを見る（[@fujiko_afiil](https://x.com/fujiko_afiil/status/2137750201083609244)）→ 既存のメッセージマッチの裏付け
- 広告→LP→ボタン→LINE→アンケート→予約の各段階の人数を全部数字で取る（[@ichiaimarketer](https://x.com/ichiaimarketer/status/2137858712836722836)）→ 既存の Step 7（段階ごとの特定）の裏付け
- AIエージェントの訪問が人として数えられ、セッション増・CVR低下をヒーローのせいにして汚れたサンプルでABテストしてしまう（[@pravincreates](https://x.com/pravincreates/status/2137915981171146834)、調査レポートの数字は引用）→ 1件、記録のみ

**ヒアリング・情報設計**
- LPを作ることが目的にならないよう、ターゲットと既存のお客様を深くヒアリングし、どんなお客様を集めればクライアントの利益になるかを考える（[@hakobu_design](https://x.com/hakobu_design/status/2138060002896269588)）→ Step 1 の裏付け
- AIっぽいUIを抜け出すには引き算に加え、何を先に見せるか・どこに置けば迷わないかを考える。画面の主役を1つに（[@nmdev_v](https://x.com/nmdev_v/status/2137889284053164085)）→ 既存ルールの裏付け

**AIっぽいデザインの見え方と直し方**
- AIが黙って決めたこと（色・文章・並び順）を聞く頼み方の紹介（[@ClaudeCode_UT](https://x.com/ClaudeCode_UT/status/2137854894942142469)、[@akirak_films](https://x.com/akirak_films/status/2137722840090914956)は前回の原投稿の紹介）→ 12-29 の Step 5 追記の裏付け（同じ1件として数える）
- 「人間らしく」するプロンプト集で直した出力がみな同じ特徴を持つようになった。見た目の最適化ではなく価値を生むかが問題（[@nitrydat](https://x.com/nitrydat/status/2138007503707447569)）→ 冒頭の「新しいAIっぽさ」の裏付け
- 紫と青のグラデ、カードの中のカード、絵文字アイコンはデザインの基準を持っていないから出る（[@okapi_fukugyo](https://x.com/okapi_fukugyo/status/2137799749780824308)、ツール紹介つき）→ 既存ルールの裏付け
- AIエージェントはARIAをあちこちに付けたがるが、たいてい素のHTMLの方がよい（[@elvismei627](https://x.com/elvismei627/status/2137957629976875310)）→ 1件、記録のみ

**フォーム・EFO・アクセシビリティ**
- 問い合わせフォームの最初は名前・連絡先・困りごとの3つで十分なことが多い（[@ai_jimusho](https://x.com/ai_jimusho/status/2137889966671982635)、[@chum_8x](https://x.com/chum_8x/status/2137744970996183158)）→ Step 7 の裏付け
- ブラウザに保存した名前・住所の候補が出ないのは、欄の用途をautocompleteで伝えていないため（[@yuinodesign](https://x.com/yuinodesign/status/2138032318854172855)）→ Step 7 の autocomplete 指定の裏付け
- 会員登録フォームをキーボードだけで最後まで通す（[@controlloops](https://x.com/controlloops/status/2137945755554058543)、制作会社の宣伝つき）→ 既存ルールの裏付け

- 不採用：AIデザインスキル・GitHubリポジトリ集の紹介（多数）、LP制作・Web集客の営業、ゲーム「ペルソナ」など対象外の話題、感想だけの投稿


## 2027-01-01 追加（定期見直し。2026-12-30 09:00〜2027-01-01 09:00 JSTの投稿、X 約250件を確認し23件を記録）

**AIっぽいデザインの見え方と直し方**
- 色・文字・余白の決まりを DESIGN.md に書いてAIに毎回読ませる方が、プロンプトの工夫より実用的（[@michielinksee](https://x.com/michielinksee/status/2138659377469157499)、リンク集の紹介）→ Step 5 の裏付け
- 直す前に「誰が撮ったか・何を失敗させるか・どこを空けるか」を決める。「AIっぽくしないで」と頼むだけでは直らない（[@tenohirame](https://x.com/tenohirame/status/2138440210203725824)、自分の記事の紹介）→ Step 5 の裏付け
- 「かわいさ」をハート・星・水玉・蛍光ペン下線などの図形の飾りで出すとAIっぽい。写真・余白・淡い色・書体・動きで出す（[@ai_jitsumulabo](https://x.com/ai_jitsumulabo/status/2138477993433428163)）→ 1件、記録のみ
- 意図をべらべら説明している画面ほどAIっぽい。「意図があればデザイン」ではない（[@imo_dekai](https://x.com/imo_dekai/status/2138434527173468668)）→ Step 6 の「行動に不要な説明文」の裏付け
- 嫌なのはAIっぽさではなく使いにくさ。操作ボタンはまとめ、パネルに情報を散らかさない（[@nemhiyo](https://x.com/nemhiyo/status/2138423802258464905)）→ Step 6 注意書き（基準は読みやすさとCV）の裏付け
- 書体がAIっぽさのいちばん早い見分け方。全部同じ書体・同じ太さ（[@shashankUX](https://x.com/shashankUX/status/2138720819480231988)）→ 既存ルールの裏付け

**LP/CVR改善・情報設計**
- 5秒だけ見せて閉じ、何をしていて誰向けかを言い返せなければ見出しの問題（[@daniyallranaa](https://x.com/daniyallranaa/status/2138657436060004482)）→ Step 7 の5〜7秒テストの裏付け
- 見出しは製品ではなく使う人の「月曜日」を書く（「AIによる業務自動化」→「毎週月曜の同じレポートのコピペをやめる」）（[@DistroDigitalAi](https://x.com/DistroDigitalAi/status/2138645264097489297)）→ Step 6・7 の裏付け
- 広告で特定のペルソナの痛みを突いたのに、全員向けの汎用ページに着地させている（[@aaramokhtaryy](https://x.com/aaramokhtaryy/status/2138666527901556852)）→ メッセージマッチの裏付け
- 顧客の言葉と比べて、見出しが顧客の言う問題を名指ししているか、いちばんの反論に答えているかを書き直す前に確かめる（[@DM5upermarket](https://x.com/DM5upermarket/status/2138657052323098924)）→ Step 1・7 の裏付け
- 着地後にまず国を選ばせていた商品ページを、頼みごと1つ（定期購入）に絞り、見出しの直下にオファー、ボタン周りに送料・保証・推薦ロゴを置いた（[@alex_momeni](https://x.com/alex_momeni/status/2138658950551843125)、CRO支援の宣伝つき。数値は自己申告）→ 既存ルールの裏付け
- 見出しより先に画像に反応される。汎用のストック写真は考えていない印象を与える（[@thedayclerk](https://x.com/thedayclerk/status/2138725303220683137)）→ 既存ルールの裏付け
- AIに「LPをレビューして」と頼むと「お客様の声を足して」が返るだけ。流入元・訪問者・望む行動1つを先に渡し、見出しを引用させてクリック元と照合させる（[@modelduels](https://x.com/modelduels/status/2138660513823572308)）→ Step 8 のAI監査の扱いに近い。1件、記録のみ
- 過度な期限・割引でCVRを上げると解約が増える。試しやすいオファーと価値の説明に（[@daisuke_hiraoka](https://x.com/daisuke_hiraoka/status/2138243773624934605)）→ 1件、記録のみ

**フォーム・EFO**
- 問い合わせフォームの必須は名前・連絡先・相談内容の3つで十分。ふりがなは後から聞ける、電話番号は任意に、ボタンは「送信」より「相談してみる」（[@haniwa_ai89](https://x.com/haniwa_ai89/status/2138470203029643387)、[@winter_inc_jp](https://x.com/winter_inc_jp/status/2138483047888740399)、[@kurakurata0112](https://x.com/kurakurata0112/status/2138655432378118633)、いずれも制作の宣伝つき）→ Step 7 の裏付け
- 試す前に9項目（会社規模・役職・予算・時期…）を聞かれると、買い手は尋問されていると感じて帰る（[@slaymargins](https://x.com/slaymargins/status/2138456073736433847)）→ Step 7 の裏付け
- autofill を使ったゲスト購入は転換が高い。欄の用途はブラウザに推測させず autocomplete で伝える（[@_junaidkhalid1](https://x.com/_junaidkhalid1/status/2138252826883051988)、数値は自己申告）→ Step 7 の裏付け
- :user-invalid / :user-valid で、触った後の欄だけに検証の見た目を出す（[@jh3yy](https://x.com/jh3yy/status/2138758752061042750)）→ 1件、記録のみ

**BtoBのリード獲得**
- 企業サイトに足りない情報の1位は料金の目安、2位は自社に合わない会社の条件（[@AI_BtoB_marke](https://x.com/AI_BtoB_marke/status/2138160087130902538)、調査の紹介）→ Step 3 の料金・Step 7 の「おすすめしない人」の裏付け
- 比較するのがAIになると、料金ページ・条件・導入手順が機械でも読み取れるほど明確でないと失注する（[@abhishek_abby](https://x.com/abhishek_abby/status/2138509757665161286)）、返金・解約条件つきの公開料金ページは決済審査でも見られる（[@DamonPooleHQ](https://x.com/DamonPooleHQ/status/2138593776864055552)）→ Step 3 の「条件は価格の隣に」の裏付け

**アクセシビリティ**
- 自動アクセシビリティ監査が緑でも、デザインシステムを出す前にキーボードのフォーカス順を手で1回通す（[@JassimAlYal2pu](https://x.com/JassimAlYal2pu/status/2138702201463750709)）、上書きウィジェットは欠けたalt・ラベルのない欄・キーボードの罠を直さない（[@sitecheckscore](https://x.com/sitecheckscore/status/2138297214707392532)）、AIで作ったページをTab/Shift+Tabだけで通す（[@liveagoodlif](https://x.com/liveagoodlif/status/2138283995284529594)）→ Step 6 の裏付け
- AIが作るフォーム部品のベンチマーク（PACE）で、プロンプトのアクセシビリティ指示を変えても結果は一貫して良くならなかった（[@enochan](https://x.com/enochan/status/2138205958254043501)）→ Step 5 の「生成後の監査を別工程で」の裏付け
- 公開前は実機で：文字16px以上、横スクロールなし、タップ領域とその間隔、欄に合うキーボード（[@SignalReadyDev](https://x.com/SignalReadyDev/status/2138366751825862999)）→ Step 7 の裏付け
- 検出されるホームページの不具合の大半は、低コントラスト・alt なし・ラベルのない欄・空のリンク・空のボタン・ページ言語の指定なし（[@auditaccess](https://x.com/auditaccess/status/2138569126805168607)、WebAIM Million の紹介）→ ページ言語の指定だけ未収録。1件、記録のみ
- 同じ16進の色だからとトークンを統合すると、リンクとフォーカスリングのように役割の違う色が一緒に動いてしまう（[@akhilllkrishnan](https://x.com/akhilllkrishnan/status/2138583923470823638)）→ Step 4 の「色に役割」の裏付け

- 不採用：AIデザインスキル・リンク集の紹介（多数）、ゲームのUIの感想、広告運用・営業代行の宣伝、年末の振り返り、対象外の話題
