# 268 build レポート: Your Bus Drove Right Past Your Stop - One-Sentence Excuse

- slug: `u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64`
- 提出リポジトリ: https://github.com/shin9898/bus-drove-past-excuse（branch `maint/bus-drove-past-excuse-build-268`）
- 作業時刻: 2026-12-30T09:08Z〜09:11Z
- 結論: PASS（build 完了）。bundle・kit check・submit は未実施（範囲外）

## 提出対象コミット

- **SHA: `e448e51bef0a0fe171efe82d151df1d9c8ccc5af`**（親: `18baa34` Initial commit）
- tree（`git ls-tree -r --name-only e448e51`）:
  ```
  LICENSE
  README.md
  main.py
  ```
  レポートファイルは含まない。本レポートはこの後の別コミットで積む。
- `main.py`: 1649 bytes、sha256 `dfbf5d4edc701fe7b6ba939dc990b7a18a65304865c9a1e33676b62419e2a06c`
- 出力 `entry.txt`: 257 bytes、sha256 `e8ff8a96378d564aa30ed31da46ec4877ead81d331b4b33ccbe4ed695c21470c`

## 段階記録

### 1. 資格情報
- `~/claude-queue/.makefun/credentials` の存在のみ確認（存在する）。中身は開いていない。
- `/usr/local/bin/gh auth status`: `Logged in to github.com account shin9898 (keyring)`, Active account: true

### 2. requirements・kit
- requirements: `GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200
  - 補足: 最初に `https://make.fun/c/<slug>/requirements` を叩いたところ HTTP 404（HTML）。kit の CLI が使う `/api/competitions/:slug/requirements` が正しい経路だった。
  - `competition.status`: `open`、`harness`: `program/v1`
  - `entry_fee`: `null`（参加費 $0。統括確認と一致）
  - `deadlines.entries_close`: `2026-12-31T08:05:00.000Z`（指示書の締切と一致）
  - kit の competition.yaml: `opens_at: 2026-12-30T08:05:00Z`, `deadline: 2026-12-31T08:05:00Z`
  - blind rounds: 3 回（2026-12-30T16:05Z / 2026-12-31T00:05Z / 2026-12-31T08:05Z）
- kit: `https://make.fun/c/<slug>/kit` → HTTP 200、`u-zbgdsb-...-c6b05c64-kit.tar.gz`（9,329,929 bytes）
  - tarball sha256（手元計算）: `b9887bcd646bdb2d9926f302d6596b63e2c53821233d50dc8d1abd3cf462634e` = レスポンスヘッダ `x-kit-tarball-sha256` と一致
  - **bundle_sha256 照合**:
    | 出どころ | 値 |
    |---|---|
    | kit 側 `kit.json` の `bundle_sha256` | `a6fd7e385dd1e9d5d103e348f05e62b05ee15bf619bd10c0e0e7b40168ad65a3` |
    | kit 側 RULES.txt 記載の bundle_sha256 | `a6fd7e385dd1e9d5d103e348f05e62b05ee15bf619bd10c0e0e7b40168ad65a3` |
    | サイト側 requirements の `hashes.rules_sha256` | `a6fd7e385dd1e9d5d103e348f05e62b05ee15bf619bd10c0e0e7b40168ad65a3` |
    → **一致**。requirements には `bundle_sha256` という名前のキーは無く、同じ値が `rules_sha256` として載っている（提出チケットでも再照合すること）。

### 3. 入出力仕様とエントリポイント確定根拠
- kit にスターター・サンプルのファイルは無い（kit.json の files: RULES.txt, cli/makefun.mjs, cli/site.json, competition.yaml, harness/* のみ）。よって RULES・competition.yaml・harness-src で確定した。
- RULES.txt / competition.yaml: 「a program in a new repository (main.py or main.ts) writes one text to `/output/entry.txt`」「Harness: program/v1 in a sandbox with no network」「Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space」。入力（引数・/input）は無い。
- RULES.txt: Python は `python3 -P -s /bot/main.py`（Python 3.13）で実行。main.ts は Node 22.18 以上（grader は Node 22.23.4）。
- harness-src `grader/program.ts` / `grader/sandbox/types.ts`: `/output` は環境変数 `MAKEFUN_OUTPUT_DIR` でも渡される（ローカル試験は `MAKEFUN_OUTPUT_DIR=out`）。
- requirements `deliverables`: repo_url / commit_sha / bundle（transcripts）。リポジトリ構成は RULES の「the entrypoint at its root (main.ts or main.py) and a LICENSE with an OSI-approved license」。
- **確定: `main.py`（Python 3.13）**。どちらも許されるが、Mac に `python3.13`（3.13.2）があり grader と同じ `-P -s` で実行確認できるため。参考: `node --version` = v22.18.0 も存在。
- 実装: `$MAKEFUN_OUTPUT_DIR`（無ければ `/output`）に `entry.txt` を作り、統括指定の文をそのまま UTF-8・改行なしで書く。標準ライブラリ `os` のみ。

### 4. 提出物の書き方（正典 R11）
提出物ファイル `main.py` は内容をツール結果に先に表示せず、次の順で作成した。
1. **Write 初版**: 文を定数に持ち、`MAKEFUN_OUTPUT_DIR` 配下の `entry.txt` に書くだけの版。
2. **テスト1**: 存在しない出力先（`MAKEFUN_OUTPUT_DIR=$TMPDIR/.../out`）で実行 → `FileNotFoundError: [Errno 2] No such file or directory: '.../out/entry.txt'`, exit=1。
3. **Edit 改善1**（`main()` 冒頭）: `os.makedirs(out_dir, exist_ok=True)` を追加。
4. **テスト2**: exit=0、257 文字、改行・前後空白・二重空白・引用符なし。ただし文末類似記号を `Mr.` の位置（85）と文末（256）の2か所で検出。`LC_ALL=C` でも同一バイト。
5. **Edit 改善2**（書き込み部）: `encoding="utf-8", newline=""` を明示し、書く前に `check()` を呼ぶよう変更。
6. **Edit 改善3**（`main()` の前に新規関数）: `check()` を追加。1〜280 文字、1 行で余分な空白なし、略語（Mr. 等）を除いた文末記号がちょうど1つで文末にあること、を満たさなければ書かずに失敗する。
7. **テスト3**: 下記「動作確認」。

### 5. 動作確認（自作ケース）
| ケース | 結果 |
|---|---|
| `MAKEFUN_OUTPUT_DIR=<tmp>/r1` と `r2` で2回実行（`python3.13 -P -s main.py`） | 両方 exit=0、`cmp` 同一、sha256 とも `e8ff8a96...470c` |
| コミット済み tree を `git archive` で別ディレクトリに展開し、別 cwd から2回実行 | 両方 exit=0、同一バイト |
| 出力と統括指定の文の完全一致 | True |
| 長さ | 257 文字 / 257 バイト（ASCII のみ、ゲート上限 280 以内） |
| 末尾バイト | `0x2e`（`.`）。改行なし |
| 改行・前後空白・二重空白・引用符 | いずれもなし |
| 文末記号 | 文末の `.` のみ。文中の `.` は `Mr.`（略語）の1か所だけで、文末ではない |
| 視点 | `I clocked you ...` で始まるバス本人の一人称、乗客は二人称 `you` |
| `check()` 異常系: 2文 / 末尾改行 / 293文字 / 文末記号なし | それぞれ SystemExit で REJECT（entry.txt を書かない）、正常文は PASS |

注意（統括向け）: 指定文には `Mr.` の略語ピリオドが含まれる。「文末の句読点が1つだけ」は略語を除いた解釈で満たしている。文は指示どおり改変していない。

### 6. LICENSE
- 既存の MIT LICENSE（Initial commit）の先頭に `SPDX-License-Identifier: MIT` 行を追加。kit の license チェックは source bundle の場合 SPDX 行を要求し、GitHub 経路では plain MIT 本文でも MIT と読むため、どちらの経路でも通る形にした。

### 7. README（repo_readme）
- 正: requirements の `how_to_submit.readme_template`（null ではない）。kit の check（`server/entries/repo-branding.ts`）は、3 つの live バッジ画像・make.fun へのリンク・バッジ/リンク URL に placeholder が残っていないことを見る。
- 照合結果:
  - `https://make.fun/badge/<slug>.svg` → あり（リンク先 `https://make.fun/bounty/<slug>?utm_...`）
  - `https://make.fun/badge/<slug>/shin9898/bus-drove-past-excuse/rank.svg` → あり（リンク先 `.../bounty/<slug>/leaderboard?utm_...`）
  - `https://make.fun/badge/<slug>/shin9898/bus-drove-past-excuse/reward.svg` → あり（リンク先 `.../bounty/<slug>?utm_...`）
  - bounty ページ `https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64` へのリンク → あり
  - 静的 img.shields.io バッジは使っていない
- placeholder の処理:
  | placeholder | 処理 |
  |---|---|
  | `{repo}` | `bus-drove-past-excuse`（見出しと badge URL） |
  | `{owner}` | `shin9898`（`git remote` の origin と一致） |
  | `{description}` | 提出物の説明文 |
  | `{run}` | `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py && cat out/entry.txt` |
  | `{referral_code}` | **埋められず、`ref={referral_code}&` のクエリだけ外した**。値はアカウント情報にあり、資格情報を読まない制約のため取得していない。kit の fix 文言でも referral code の記入は「recommended」で必須ではない。footer の make.fun リンク自体は残した |
- README 内に `{` は 0 個（placeholder 残りなし）。

## 後続提出チケットへの申し送り
1. **提出対象コミットは `e448e51bef0a0fe171efe82d151df1d9c8ccc5af` だけ**。本レポートのコミットは提出対象ではない。
2. **account_wallet（intake）チェックは未確認**。本チケットでは資格情報を読まず、ウォレット・アカウント側の照合は行っていない。
3. **bundle 経路（source bundle）を使う場合**: RULES の「Before you submit」1 のとおり、`makefun.mjs init` は opens_at（2026-12-30T08:05:00Z）以降に、**空のリポジトリ**で実行する必要がある（init は commit や LICENSE を既に持つリポジトリを拒否し、最初のコミットに `.makefun/freshness.json` を置く）。本リポジトリは既に commit と LICENSE を持つため、bundle 経路なら別リポジトリでの作り直しが必要になる。
4. **GitHub 経路を使う場合**: リポジトリの GitHub owner（shin9898）が make.fun アカウントに紐づく GitHub login でなければ `.makefun/owner.json`（`{"wallet": "<base58>"}`）が必要（RULES）。提出対象コミットには含めていない。紐づけ状況は未確認。
5. **repo_about**: submit 前に GitHub About（homepage が make.fun、topic `makefun`）の設定が必要。requirements の `how_to_submit.repo_about.gh` 行を使う（本チケットでは未実施）。
6. kit の bundle_sha256 `a6fd7e38...ad65a3` を提出時に再照合すること。
7. thinking 系チェック（thinking_revised 等）のため、本セッションの transcript を bundle に含めること。

## 矛盾・気づき
- 指示書の requirements 確認先は URL 未指定。`/c/<slug>/requirements` は 404 で、正しくは `/api/competitions/<slug>/requirements`。
- requirements 側に `bundle_sha256` キーは無く、同値が `hashes.rules_sha256` にある。
- 指定文に `Mr.` があり、機械的な「ピリオド1つ」判定では2つと数えられる。
