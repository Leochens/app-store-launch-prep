# App Store Launch Prep

[English README](README.md)

[![罐头实验室](https://world.guantou.site/badge.svg?theme=dark&accent=red&lang=zh&size=sm)](https://world.guantou.site/)

![App Store Launch Prep 介绍图](assets/cover.svg)

这是一个用于准备 App Store Connect 上架材料的 Codex skill。它会帮助 agent 先阅读本地项目，再结合 Apple 官方要求，生成中英双语的商店元数据、隐私说明、截图/审核提示和发布前 TODO。

## 它适合做什么

- 准备英文和简体中文 App Store Connect 元数据。
- 生成更适合 ASO 的名称、副标题、宣传文本、描述和关键词。
- 检查隐私、定价、分类、图标、截图和审核准备事项。
- 基于 `references/output-template.md` 生成可复用的上架文档。
- 使用 `scripts/check_metadata_lengths.py` 检查常见字段长度。

## 安装

把仓库克隆到 Codex skills 目录：

```bash
git clone https://github.com/Leochens/skill-app-store-launch-prep.git ~/.codex/skills/app-store-launch-prep
```

然后可以这样告诉 Codex：

```text
Use $app-store-launch-prep to prepare bilingual App Store Connect metadata for this app.
```

## 使用说明

这个 skill 会先从本地项目文件开始，不直接凭空写营销文案。它应该检查 README、应用配置、Bundle ID、图标、隐私/法律文档、支付、分析、网络请求，以及已有截图或设计资料。

如果要生成可直接提交的材料，agent 应该优先查阅 Apple 官方最新规则。如果当前环境不能联网，则需要把输出视为草稿，并在 App Store Connect 提交前再次确认。

运行字段长度检查：

```bash
python3 scripts/check_metadata_lengths.py \
  --name-en "App Name" \
  --subtitle-en "Subtitle" \
  --keywords-en "keyword,keyword" \
  --promo-en "Promotional text"
```

## 仓库结构

```text
SKILL.md                         Skill 指令
agents/openai.yaml               Codex UI 元数据
references/output-template.md    App Store 元数据模板
scripts/check_metadata_lengths.py 字段长度检查脚本
```

## 了解更多罐头实验室项目

这个 skill 是 GuanTou Lab 个人 agent 工作流工具箱的一部分。可以访问 [罐头的世界](https://world.guantou.site/) 查看更多项目和产品。

## 开源协议

MIT License。见 [LICENSE](LICENSE)。
