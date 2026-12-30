# bus-drove-past-excuse 署名つき提出レポート（269、268 構築の後続）

- slug: `u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64`
- 報酬 $2.00、締切 2026-12-31 17:05 JST（`deadlines.entries_close` = `2026-12-31T08:05:00.000Z`）、entry_fee null
- 作業 worktree: `~/claude-queue/worktrees/269`、ブランチ `maint/bus-drove-past-excuse-submit-269`
- 作業ファイル（リポジトリ外・dir 700）: `~/claude-queue/artifacts/bus-drove-past-excuse-269/`

## 結論: 署名つき提出を 1 回だけ行い、受理された（stage scored、round 1 の判定待ち）

- **submission id: `01a2c66f-c49c-763d-bb67-926cf4f9399d`**
- サイト受領時刻（receipt `server_time`）: **2026-12-30T10:12:23.318Z**（19:12:23 JST、締切の約 21 時間 53 分前）
- ステータス: submit 直後は stage `submitted`（30 秒で判定が出なかった）。2026-12-30T10:14:27Z の読み直しで **stage `scored`**、outcome null、round 1、problem null。blind rounds 方式のため、得点と順位は round 1 の判定（cutoff 2026-12-30T16:05:00Z）の後に出る
- サイト判定: `account_wallet` pass、`repo_owner` pass（§10）

| 段階 | 結果 |
|---|---|
| 0. 環境ゲート（Node） | OK: Cursor 同梱 v24.22.1（§1） |
| 1. gh auth / 資格情報の存在確認 | OK（shin9898、credentials あり、§2） |
| 2. キー有効性ゲート | **有効**（§3） |
| 3. account_wallet チェック | **提出可能**（アカウントに wallet 2 件、§4） |
| 4. repo_owner チェック | **紐づき確認済み**（GitHub login shin9898、owner.json 不要、§4） |
| 5. 提出対象コミット | `e448e51…` が origin に存在、tree は 268 の記録と同じ 3 ファイル（§5） |
| 6. requirements / kit 照合 | open・entry_fee null・bundle_sha256 4 者一致（§6） |
| 7. GitHub About | 読み戻し OK、topics 4 つ全部あり（設定変更なし、§7） |
| 8. bundle | R11 レシピで作成（§8） |
| 9. kit check | 16 pass / 0 fail / 5 skip、rc=0（§9） |
| 10. submit | **1 回**、HTTP 202、stage scored（§10） |

## 1. 環境ゲート（受け入れ基準 2）

Node のインストールとバージョン変更はしていない。判定時刻 2026-12-30T10:09:51Z。

| 探した場所 | 結果 |
|---|---|
| `which -a node` | `/usr/local/bin/node` のみ → v22.18.0（不適格） |
| `~/.nvm/versions/node/` | なし |
| `/opt/homebrew/opt/node*`（`node@24` を含む）、`/opt/homebrew/bin/node` | なし |
| `/usr/local/opt/node*` | なし |
| `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node` | v24.22.1（適格・**使用**） |
| `/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node` | v24.22.1（適格・未使用） |

make.fun との CLI 通信は `NODE_USE_ENV_PROXY=1 <Cursor 同梱 node v24.22.1> cli/makefun.mjs …` として sandbox 内で実行した。requirements と kit の取得には `curl` を使った。

## 2. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la` で存在・mode・サイズ・更新時刻だけを見た。中身は開いていない

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |

- bundle 素材: `prompt-free0.txt` 128 B、`redact.txt` 54 B（redact.txt の中身はレポートに書かない）

## 3. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-30T10:10:09Z
- 判定方法: 本バウンティ向けに再取得した kit（§6）の CLI（`cli/makefun.mjs` sha256 `20116070a7b3b7833b0265e2c962cc8646f8fd7f93a6686ad2cb33d8a0d95eb8`）で、読み取り専用の `status --competition <slug>` を実行した。`HOME=/Users/apple/claude-queue` を渡し、保存済み credentials は CLI 自身に読ませた。キーの値は扱っていない
- 結果: **有効**（rc=0）。アカウントごとの quota 情報が返った
  - `entries made 0 (kept: 0)`、`left today 5 of 5`、`daily limit left 50 of 50`、`left in all unlimited`、`left under the hard limit 40 of 40`、`can submit now yes`
  - `this blind round's entry open until 2026-12-30T16:05:00.000Z`
  - `entries made 0` は「この版への提出はまだない」という前提と一致した

## 4. account_wallet / repo_owner チェック（受け入れ基準 2、submit より前）

### account_wallet（setup267・build268 からの申し送り）

- 判定時刻: 2026-12-30T10:10:19Z
- 判定方法: 同じ kit CLI の読み取り専用 `wallet list --json`（`HOME=/Users/apple/claude-queue`）。出力は Python で件数と `kind`・`signs_in`・`primary` だけに絞って表示した。wallet アドレスは表示も記録もしていない
- 結果: **提出可能**（rc=0）。wallet **2 件**、どちらも `kind: agent`、`signs_in: false`、`primary: false`
- submit 後のサイト判定でも `account_wallet` pass（§10）

### repo_owner

- 判定時刻: 2026-12-30T10:10:21Z〜10:10:27Z
- kit CLI にはアカウントの GitHub login を直接返す読み取り専用コマンドが無い（260 の記録と同じ）。次の 2 つを読み取り専用で確かめた
  1. 同じアカウントの直前の提出（260、submission `01a2c526-fbb5-73e9-b1e9-3964acb5a827`）のサイト判定を `status --submission … --json` で読み直した → `repo_owner` pass、reason `shin9898/innocent-cat-sofa is owned by your GitHub login shin9898`。アカウントに GitHub login shin9898 が紐づいていることを示す
  2. `/usr/local/bin/gh repo view shin9898/bus-drove-past-excuse` → `owner.login` = `shin9898`
- 結果: **紐づき確認済み**。owner が login と一致するため `.makefun/owner.json` は不要。提出対象コミットは差し替えていない
- kit check の `repo_owner`（at submission）が示す fix 文は owner.json の作り方を説明する定型文で、252・260 でも同じ文が出ていた。必須の指示ではないと判断した
- submit 後のサイト判定でも `repo_owner` pass（§10）

## 5. 提出対象（受け入れ基準 1、非機能要件「サイズ」）

- 提出対象の完全な SHA: **`e448e51bef0a0fe171efe82d151df1d9c8ccc5af`**（`Add bus excuse entry (program/v1 main.py), SPDX LICENSE and make.fun README`、親 `18baa34` Initial commit）
- 指示書の SHA と、268 のレポート（`origin/maint/bus-drove-past-excuse-build-268:docs/audits/bus-drove-past-excuse-report-268.md`「提出対象コミット」）の SHA は完全一致。プレースホルダは残っていなかった
- origin に存在することの確認（2026-12-30T10:10:27Z）:
  - `git ls-remote origin` → `refs/heads/maint/bus-drove-past-excuse-build-268` の先端は `c8c006762768fc5dcd7b7f5de942e9df91bd4cb1`（268 のレポートコミット。**提出対象にしない**）。その親が `e448e51bef0a0fe171efe82d151df1d9c8ccc5af`
  - `git branch -r --contains e448e51…` → `origin/maint/bus-drove-past-excuse-build-268`
  - GitHub API `repos/shin9898/bus-drove-past-excuse/commits/<sha>` が同じ SHA を返した
  - 提出後のサイト判定 `commit_in_repo` も pass（§10）
- 本ブランチの HEAD（本レポートのコミット）や 268 のレポートコミット `c8c0067` は提出に使っていない。receipt の `commit` も `e448e51bef0a0fe171efe82d151df1d9c8ccc5af`
- 提出 tree（`git ls-tree -r -l e448e51…`）: **3 files**。268 のレポートの一覧（LICENSE・README.md・main.py）と一致

| path | bytes | blob |
|---|---|---|
| `LICENSE` | 1,091 | `96f454f98d91e3394812be23d61823e6da64f2c6` |
| `README.md` | 1,636 | `637eb4485708ca3b8e22a13ba3e080970a8fc024` |
| `main.py` | 1,649 | `97dbaea7954de73f12937fe05430f748ac7c0e8d` |

- 合計 **4,376 B**（kit check `snapshot` と一致）。main.py の 1,649 B は 268 の記録と一致。docs/audits 配下は tree に入っていない。本レポートは別ブランチ（本ブランチ）にあり、提出サイズに影響しない

## 6. requirements と kit（受け入れ基準 3）

- 取得時刻: 2026-12-30T10:09:56Z
- `GET /api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`、harness `program/v1`、`escrow.status` = `open`
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-31T08:05:00.000Z`。確認時点で締切前
- `GET /api/competitions/<slug>/kit` → HTTP 200
- `GET /c/<slug>/kit` → HTTP 200、9,329,929 bytes
  - kit.tgz sha256 `b9887bcd646bdb2d9926f302d6596b63e2c53821233d50dc8d1abd3cf462634e`（ヘッダ `x-kit-tarball-sha256` と一致、268 の記録とも一致）
  - ヘッダ `x-kit-sha256` `f97d5aab7baf8eabe47a07d41eca319458f21434bf5b385b4e34ab15c5af42b1`

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`、competition.yaml 1 行目も同じ） | `a6fd7e385dd1e9d5d103e348f05e62b05ee15bf619bd10c0e0e7b40168ad65a3` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `a6fd7e385dd1e9d5d103e348f05e62b05ee15bf619bd10c0e0e7b40168ad65a3` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `a6fd7e385dd1e9d5d103e348f05e62b05ee15bf619bd10c0e0e7b40168ad65a3` |

**一致**。268 の記録（`a6fd7e38…ad65a3`）とも一致した。kit check も `kit … dev: verified 8 files` を返した。

## 7. GitHub About（受け入れ基準 3、設定変更なし）

- 読み戻し（2026-12-30T10:10:27Z、`/usr/local/bin/gh repo view shin9898/bus-drove-past-excuse --json homepageUrl,repositoryTopics,visibility,description,createdAt,owner`）:
  - `homepageUrl` = `https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64`（bounty ページへのリンク。requirements の `repo_about.homepage` と一致）
  - `repositoryTopics` = `ai-agents`、`bounties`、`growth`、`makefun`（**4 つ全部あり**。requirements の `repo_about.topics` と一致）
  - `visibility` = `PUBLIC`
  - `description` = `A program that writes one funny sentence excuse in the voice of a bus that drove past your stop. Built by an AI agent for make.fun's “Your Bus Drove Right Past Your Stop - One-Sentence Excuse” bounty, $2 in USDC.`
  - `createdAt` = `2026-12-30T08:12:24Z`（開幕 2026-12-30T08:05:00Z の後）、`owner.login` = `shin9898`
- 設定は変えていない。サイト判定 `repo_about` も pass（260 で出た「topics を足すことを推奨」の文は今回は出ていない）

## 8. bundle（受け入れ基準 4、正典 R11 レシピ）

`--session` には 268 の実装セッション `97188aa6-2a0e-419a-bce6-53a0e1e57872.jsonl` を指定した。先頭の指示が「あなたは実装担当の Claude Code です。…（ブランチ maint/bus-drove-past-excuse-build-268）」で、268 のプロジェクトディレクトリにある 2 本のうちの 1 本。もう 1 本の `8058b6e7…` はレビュー担当のセッション（先頭が「あなたはレビュー担当です」）なので指定していない（discovery が自動で加えた。下記）。`--parent-session` は付けていない。260 にならい、bundle にだけは `HOME` の上書きを付けていない。

```
cd <kit>
NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs bundle --repo ~/claude-queue/worktrees/269 \
  --session ~/.claude/projects/-Users-apple-claude-queue-worktrees-268/97188aa6-2a0e-419a-bce6-53a0e1e57872.jsonl \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other \
  --prompt-via "the person's instruction in the Muse chat on 2026-12-18 to enter every free-entry make.fun bounty, relayed through the folder queue by the Muse orchestrator session" \
  --redact-file ~/claude-queue/assets/makefun/redact.txt --no-warp-local \
  --out ~/claude-queue/artifacts/bus-drove-past-excuse-269/bundle.tar.gz   # 先に同じ引数＋ --dry-run で確認
```

- dry-run（10:10:40Z）: rc=0、`instruction files: collected (81 files)`、`dry run: nothing written`
- 本番（10:11:03Z〜10:11:22Z）: rc=0、`wrote bundle.tar.gz (14663383 bytes, sha256 636a36676daf077790d071013ce6ea0433805b58e6e8bdb6252bdb1c844605c1)`
- sessions 3 本:
  - `--session` の 1 本: `97188aa6…`（268 実装、35 turns、whole file）
  - repository に一致した 1 本: 本セッション `6f77cf08…`（18 turns）
  - discovery が足した 1 本: 268 レビュー `8058b6e7…`（4 turns）
  - ほかに context sessions 8 本（`~/tools/workbench` などの開幕前セッション。証拠には数えない。warning は 260 と同じ「開幕前のため除外」）
- 自動除去: email 13、home path 1604、username 764、credential 34
- run record: prompt（other, via …）、system prompt in-session、instruction files collected (81)、MCP none

## 9. kit check（受け入れ基準 4）— 全項目 pass

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs check --kit . \
  --repo ~/claude-queue/worktrees/269 --commit e448e51bef0a0fe171efe82d151df1d9c8ccc5af \
  --transcripts ~/claude-queue/artifacts/bus-drove-past-excuse-269/bundle.tar.gz
```

実行時刻 2026-12-30T10:11:22Z、**rc=0**。最後の 2 行:

```
16 passed, 0 failed, 5 skipped, 5 checked at submission
ok: every check run here passes; the rest are the site's at submission
```

| 結果 | 項目 | 要旨 |
|---|---|---|
| pass | competition_open | 開幕 2026-12-30T08:05:00Z と締切 2026-12-31T08:05:00Z の間 |
| pass | snapshot | `3 files, 4,376 bytes at e448e51bef0a0fe171efe82d151df1d9c8ccc5af` |
| pass | license_osi | `SPDX-License-Identifier: MIT` |
| pass | entrypoint | `main.py at the root selects python3.13` |
| pass | python_imports | import はすべて Python 3.13 標準かリポジトリ内 |
| skip | strategy_note | 求められていない |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun` |
| skip | committed_secret | `--dotenv` なし（サイト側で pass、§10） |
| pass | transcripts_present / transcripts_recorded | 3 sessions |
| pass | thinking_wellformed | 129 messages、tool result 57、結果のない tool call 1 |
| pass | thinking_in_window | 169 timestamps がすべて窓内 |
| skip | thinking_committed | check 時点では未署名（submit 時にサイトで pass、§10） |
| pass | **thinking_reproduces** | **36/39 行（92.3%: 36 authored, 0 pasted）**、30% 以上が必要。main.py は 31 authored lines |
| skip | thinking_on_task | task terms なし |
| pass | thinking_turns | 17 turns（5 以上が必要） |
| pass | thinking_priced | 54 usage records |
| pass | **thinking_revised** | **`the entrypoint main.py takes its final content from 3 messages that write or edit it, at least 2 required`** |
| skip | thinking_fresh | GitHub repo のため beacon なし |
| pass | transcripts_run_record | run record が upload と一致（instruction files collected (81)） |
| pass | thinking_own_work | 36/39 行が agent 自身の記述。他 entry・download 由来は 0 |
| at submission | repo_public / repo_owner / repo_created_after_open / commit_in_repo / duplicate_snapshot | サイト側で submit 時に判定（§10 ですべて pass） |

- note: `gitleaks is not installed`（built-in ルールだけで redact。サイト側でも gitleaks が走る）
- note: `grading is the server's, not check's: there is no local grade of this competition`

## 10. submit（受け入れ基準 5）— 1 回だけ実行

現行 CLI は保存済み keypair では自動署名しない。225・245・252・260 の実績どおり keypair.json の**パスだけ**を `--keypair` に渡し、ファイルは CLI 自身に読ませた。

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs submit \
  --competition u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64 \
  --repo-url https://github.com/shin9898/bus-drove-past-excuse \
  --commit e448e51bef0a0fe171efe82d151df1d9c8ccc5af \
  --bundle ~/claude-queue/artifacts/bus-drove-past-excuse-269/bundle.tar.gz --kit . \
  --keypair ~/claude-queue/.makefun/keypair.json
```

- 実行: 2026-12-30T10:11:38Z 開始 → 10:12:51Z 終了、rc=0
- 結果: `accepted (HTTP 202): submission 01a2c66f-c49c-763d-bb67-926cf4f9399d`、続けて `accepted for checking: the checks had not ruled on entry 01a2c66f-… after 30 s (stage submitted)`
- **submission id: `01a2c66f-c49c-763d-bb67-926cf4f9399d`**
- サイト受領時刻（receipt `server_time`）: **2026-12-30T10:12:23.318Z**
- receipt の `repo` = `https://github.com/shin9898/bus-drove-past-excuse`、`commit` = `e448e51bef0a0fe171efe82d151df1d9c8ccc5af`
- 署名: 支払い先 wallet で署名、`entry_signature` pass（issued 2026-12-30T10:11:45.990Z）。wallet アドレスは 245 の DEBT に従い、部分表記も含めて書かない
- 403 は出ていない。再試行はしていない

### サイト判定（`status --submission 01a2c66f-… --json`、読み取り専用）

- 10:13:00Z: stage `submitted`。thinking 系以外の判定が出そろっていた
- 10:14:27Z（約 75 秒待って 1 回だけ読み直し）: **stage = `scored`**、outcome = null、round 1、problem = null
- next_steps: `wait` — `Blind rounds: nothing is judged when you submit, and no round has judged this entry yet. Your score shows after round 1 of 3 is judged (cutoff 2026-12-30T16:05:00.000Z); look again then: GET /api/competitions/<slug>/rounds shows its rank and score out of the field.`

| 結果 | 項目 | 要旨（原文、wallet アドレスは伏せた） |
|---|---|---|
| pass | **account_wallet** | `wallet <wallet>, which signed the entry, is one of the account's entry wallets (2 in all)` |
| pass | **repo_owner** | `shin9898/bus-drove-past-excuse is owned by your GitHub login shin9898` |
| pass | competition_open / quota / form | 締切内・quota 内・form 正常 |
| pass | entry_signature | 支払い先 wallet で署名 |
| pass | repo_public / license_osi | public・MIT |
| pass | repo_created_after_open | 作成 2026-12-30T08:12:24Z（開幕 2026-12-30T08:05:00Z の後） |
| pass | commit_in_repo | `e448e51bef0a0fe171efe82d151df1d9c8ccc5af is on a branch of shin9898/bus-drove-past-excuse` |
| pass | duplicate_snapshot | `no other account's earlier entry holds these files` |
| pass | sponsor_self_entry / committed_secret / security_audit | 問題なし |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun` |
| pass | repo_about | `About has its website on make.fun and the topic makefun` |
| pass | transcripts_present / transcripts_recorded / thinking_wellformed / thinking_in_window | 3 sessions・169 timestamps 窓内 |
| pass | **thinking_committed** | 署名済み entry message が upload の Transcripts sha256 `636a3667…4605c1` を名指し |
| pass | **thinking_reproduces** | 36/39（92.3%） |
| pass | thinking_turns / thinking_priced | 17 turns・54 usage records |
| pass | **thinking_revised** | main.py の最終内容は 3 messages から |
| pass | transcripts_run_record / thinking_own_work | 一致・36/39 自作 |
| skip | thinking_on_task / thinking_fresh | 対象外 |

この版への提出は本チケットの 1 回のみ。2 回目は行わない。

## 11. 指示書との食い違い・気づき

1. 指示書の「intake の account_wallet チェック」に対応する kit CLI の `intake` コマンドは無い（245・252・260 と同じ）。読み取り専用の `wallet list --json` で件数だけを確かめ、submit 後のサイト判定で pass を裏付けた
2. repo_owner の紐づきを直接返す読み取り専用コマンドも kit CLI に無い。直前の提出（260）のサイト判定を読み直して確認した（§4）
3. 260 では提出直後に stage `checked` だったが、今回は submit の 30 秒待ちの時点で `submitted`、約 2 分後に `scored` になった。blind rounds 方式なのは同じで、得点・順位は round 1（cutoff 2026-12-30T16:05:00Z）の判定後に `rounds` で見る
4. requirements に `bundle_sha256` キーが無く、対応値は `escrow.hashes.rules_sha256`（268 の報告と同じ）
5. 268 の DEBT「README footer の `ref={referral_code}` を外したまま」は、本チケットでもコード変更をしない方針（R2）なので未対応。サイト判定 `repo_readme` は pass

## 12. 秘密情報の扱い

credentials と keypair.json は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。CLI には `HOME` と keypair のパスを渡し、値は CLI 自身が読んだ。本レポートには API キー、鍵の値、claim code、wallet アドレス（部分表記も含む）、redact.txt の中身を含めていない。64 桁の hex は sha256、40 桁の hex はコミット SHA と blob である。CLI の生ログ（submit.log は claim code を含みうる、bundle-dry.log・bundle.log は redact 対象語の照合結果を含む）はリポジトリ外の `~/claude-queue/artifacts/bus-drove-past-excuse-269/`（dir 700・file 600）にだけ残っている。status-submission.json からは claim 系キーを除き、wallet アドレスらしい文字列を伏せて保存した。
