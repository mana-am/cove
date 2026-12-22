# AIアシスタントで使う

ChatGPT、Claude、Codex、Cursor、GitHub CopilotなどのAIアシスタントは、Cove SDKを学習させればCoveスクリプトを書いてくれます。Coveではそのために必要なもの（スキル、プロジェクト用の短いノート、全ドキュメントをまとめた1つのファイル）を公開しています。

## 一番手軽な方法：リンクを1つ渡す

チャットアシスタントで、最初に全ドキュメントへのリンクを貼って依頼します。

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

アシスタントがリンクを開けない場合は、ファイルをダウンロードしてチャットに添付してください。

## Cove内から：コマンド1つで追加

Coveでプロジェクトを開き、ヘルプメニューまたはコマンドパレット（Coveの全コマンドを検索できるリスト、キーボードでは⇧⌘P）から **Cove SDK: Add Instructions for AI to This Project** を実行します。これにより、プロジェクトの `AGENTS.md` にCove SDKセクションが追加され、`.agents/skills/` と `.claude/skills/` に `cove-sdk` スキルがコピーとして配置されます（リンクではありません）。

これらのファイルはiCloud DriveやGitを通じてプロジェクトと一緒に同期されるため、パソコン上のAIツールがファイルを認識し、生成されたスクリプトをそのままCoveで実行できます。

自分のAPIキーで使えるCove内蔵チャットのCove AIは、すでにSDKを把握しており、必要に応じて正確なメソッドのパラメーターや例を参照できます。設定は不要です。

また、Coveのサイドバーには、自分のAPIキーを持ち込んで使えるオープンソースの **Cline** エージェントも搭載されています。プロジェクトで上記のコマンドを実行すれば、Clineも `AGENTS.md` と `cove-sdk` スキルを読み込むようになります。

## 手動で導入：スキルを使う

スキルとは、タスクに必要なときにAIツールが読み込む手順書のフォルダーです。Cove SDKスキルには、短いガイド（`SKILL.md`）、全メソッドの一覧（`INDEX.md`）、詳細なリファレンス（`references/`）が含まれています。

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) をダウンロードして解凍すると、`cove-sdk` というフォルダーができます。
2. お使いのツールがスキルを探す場所にそのフォルダーを置きます。Claude Codeの場合はプロジェクト内の `.claude/skills/cove-sdk` または全プロジェクト共通の `~/.claude/skills/cove-sdk`、Codexの場合はプロジェクト内の `.agents/skills/cove-sdk` または `~/.agents/skills/cove-sdk` です。
3. 「写真の中の文字を読み取るCoveスクリプトを作って」のように頼んでみてください。Coveに関するタスクであれば、ツールが自動的にスキルを開きます。

CursorやGitHub Copilotなど、スキルに対応していないツールでは次のノートを使います。

## どのツールでも使える：AGENTS.md用ノート

多くのAIツールは、プロジェクトのトップにある `AGENTS.md` というファイルを読み込みます。[Cove SDK用ノート](https://coveide.app/docs/skill/AGENTS.md) をコピーして貼り付けてください。Python、Node、ターミナルのルール、エラー、権限、ファイル、各メソッドの参照先などが簡潔にまとまっています。

同じ内容を `CLAUDE.md`（Claude Code）や `.github/copilot-instructions.md`（GitHub Copilot）でも使えます。

## うまく生成させるコツ

- スクリプトを動かす場所と環境を伝えます（「iPhoneのCoveで動かすスクリプト」として、Python、Node、ターミナルのいずれかを指定）。
- キャンセル時（Pythonでは `None`、Nodeでは `null`）や、`permission-denied` のような対処可能なエラーを処理するよう依頼します。
- 新しいスクリプトは、Coveのアプリを開いた状態で一度実行し、iOSが権限を求められるようにします。
- 存在しない名前が使われると、スクリプトはエラーで停止します。その場合は `INDEX.md` で正しい名前を確認するようアシスタントに指示してください。

## ファイル一覧

| ファイル | 内容 |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AIツール向けの、CoveのWebページとドキュメントの一覧。 |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | ドキュメントページのみの一覧。 |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | 全ドキュメントをまとめた1つのMarkdownファイル。 |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | 解凍して使うスキルフォルダー。 |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | スキルのガイド（[INDEX.md](https://coveide.app/docs/skill/INDEX.md) と `references/<namespace>.md` を含む）。 |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | プロジェクトの `AGENTS.md` 用のノート。 |

このドキュメントの各ページは、アドレス末尾のスラッシュを `.md` に置き換えたプレーンなMarkdown（例：[docs/getting-started.md](https://coveide.app/docs/getting-started.md)）としても提供されています。トップページは [docs/index.md](https://coveide.app/docs/index.md) です。
