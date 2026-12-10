# Hisaya Sugita / きのやま (kinoyama)

**iOS とWebの両方を、企画からリリース・運用まで一人で持てるエンジニアです。**
Swift / SwiftUI のネイティブアプリと、Next.js / TypeScript / AWS のWebサービスを開発しています。

**お仕事のご相談** → [somedea.com](https://somedea.com/#contact)（Somedea LLC）

---

## 頼めること

- **少人数でのプロダクト開発** — 企画・設計・実装・リリース・運用を一人で通す。手数はAIエージェントで補う
- **既存のアプリや業務へのAI機能の組み込み** — LLM API を使った生成・要約・審査の仕組みを、事実確認と人の確認を挟んで本番に載せる
- **AIに書かせても壊れない開発フロー** — テスト、CI、AIレビューと人のレビュー、セキュリティ検査をマージ前の関門として組む
- **チームへのAI開発環境の導入** — エージェント向けの指示書（CLAUDE.md / AGENTS.md）、共有コマンド・スキル

## AIとの働き方

- **動いた証拠を付けて渡す** — 「AIが書いた、たぶん動く」では渡さない。テスト結果、CI、シミュレーターや実機での確認結果を Pull Request に添える
- **見た目は人が判定する** — 機械で確かめられない画面の確認は、スマホで判定できるカードにして人に回す（[visual-review-deck](https://github.com/hisaya-sugita/visual-review-deck)）
- **文脈を渡す** — リポジトリごとに設計方針・禁止事項・確認手順を書いた指示書を置き、誰のエージェントでも同じ前提で動くようにする
- **権限を絞る** — 本番データベースや秘密情報に触れる操作は、エージェントの許可設定で止めておく
- **一つのモデルに任せきらない** — Claude Code と Codex に相談・相互レビューをさせ、生成と審査を別のモデルに分ける（[claude-codex-bridge](https://github.com/hisaya-sugita/claude-codex-bridge)）

## 業務委託の実績

社名は守秘義務のため伏せています。

| 期間 | 領域 | 担当 |
| --- | --- | --- |
| 2026 – 現在 | 鉄道会社の公式アプリ | iOS 開発 |
| 2025 – 現在 | 歯科医院向け SaaS | Web・AWS インフラ・AIエージェント前提の開発フロー整備 |
| 2024 – 2026 | 料理動画アプリ・ポイ活（リワード）アプリ | iOS 開発 |
| 2022 – 2023 | 商業施設の公式アプリ | iOS 開発 |

## 自社プロダクト（合同会社Somedea）

企画・デザイン・開発・ストア運用まで自分で行っています。

- **[真戦メモ](https://shinsen-recorder.somedea.com/)** — ゲーム「三國志 真戦」の編成・戦闘シミュレーション・戦報記録アプリ。iPhone / iPad / Android、**累計1万ダウンロード突破**（[App Store](https://apps.apple.com/jp/app/id6446957475) / [Google Play](https://play.google.com/store/apps/details?id=com.somedea.shinsenrecorder)）
- **[マイ株価](https://my-kabuka.somedea.com/)** — 世界の株価指数・為替を自分の並びで一覧できる Web サービス
- **AIで運用している仕組み** — 公式資料で裏付けを取り、生成と審査を別のモデルに分けたSNS自動配信システム（毎日定時に本番稼働）、調査・台本・音声・映像・予約投稿までの動画制作ツール

## Skills

iOS: Swift, SwiftUI, UIKit, Swift Concurrency, SwiftData, StoreKit, XCTest, fastlane ／ Web: TypeScript, Next.js, React, PostgreSQL, Drizzle ORM, Firebase ／ Infra: AWS (ECS, RDS, S3, CloudFront), Terraform, Docker, Cloudflare, GitHub Actions ／ AI: Agentic engineering, Claude Code, Codex, MCP, Agent Skills, LLM API integration
