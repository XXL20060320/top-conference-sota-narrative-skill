# Top-Conference SOTA + Narrative

**English** | [中文說明見下方](#中文說明)

An agent skill for AI-assisted research aimed at top venues, built on one formula:

```text
Top-venue acceptance ≈ Narrative + SOTA (a verifiable, quantified lead)
```

It covers the full route: choosing a topic by benchmark and metric before idea,
compressing experiment iteration time so AI feedback loops actually work,
innovating through four levels of advanced A+B combination, simplifying a
patchwork method by auditing its explanatory burden, shaping a one-sentence
motivation, and auditing the paper in the reviewer's reading order. Two
specialized playbooks (efficiency trade-offs, mathematical assumption mining)
and a five-part literature-reading prompt are included, along with templates
for scorecards, experiment logs, and claim–evidence mapping.

Integrity is a hard constraint, not a style preference: no fabricated or
cherry-picked SOTA, no material limitations hidden in appendices, no decorative
formulas or components, full cost accounting in efficiency claims. The skill
also translates its frame for diagnostic, measurement, and digital-humanities
papers that have no leaderboard.

## Install

Copy the skill folder for your language into your agent's skills directory:

```bash
# English (canonical)
cp -r skills/top-conference-sota-narrative-en ~/.claude/skills/
# or, for agents that read the cross-runtime alias:
cp -r skills/top-conference-sota-narrative-en ~/.agents/skills/

# Traditional Chinese
cp -r skills/top-conference-sota-narrative ~/.claude/skills/
```

Then ask your agent to evaluate a topic, plan an efficiency study, dissect a
paper, or audit a draft — the skill triggers on those requests.

## Layout

```text
skills/
  top-conference-sota-narrative-en/   # English, canonical version
    SKILL.md
    references/                       # literature reading, efficiency,
                                      # math route, first-impression audit,
                                      # templates
  top-conference-sota-narrative/      # Traditional Chinese translation
    SKILL.md
    references/
scripts/check_sync.py                 # verifies the two versions stay in sync
```

## Maintenance

The English version is canonical. Changes land there first and are mirrored in
the Chinese version in the same commit; `python3 scripts/check_sync.py` must
pass before committing. Terminology policy: prefer established terms; the only
working definitions are *explanatory burden* and *first-impression audit*,
defined in each SKILL.md. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Sources and License

This is a compilation and rewrite of research-experience posts shared
publicly on **Xiaohongshu (RED)** by community members, collected in
December 2026; the original post links are no longer available to the
maintainer. It does not claim the underlying ideas as the maintainer's
invention. See [SOURCES.md](SOURCES.md) for provenance and credits; source
authors who recognize their posts are invited to open an issue for named
credit or removal.

The compilation, rewriting, and added material in this repository are
licensed under [CC BY 4.0](LICENSE). The license does not cover the original
Xiaohongshu posts, which remain their authors' work.

---

## 中文說明

一個面向頂會投稿的 AI 輔助科研 skill，核心公式：

```text
頂會 Accept ≈ 敘事（Narrative）＋ SOTA（可核查的量化領先）
```

內容包括：選題先看 benchmark 與指標、壓縮實驗迭代時間讓 AI 反饋迴路成立、
高級 A+B 四級創新、按論證負擔簡化拼湊式方法、一句話動機、按審稿人閱讀順序
做第一印象審計；另含 efficiency 權衡與數學假設挖掘兩條專門路線、讀文獻
五部分 prompt，以及評分卡、實驗日誌、主張—證據對照表等模板。

學術誠信是硬約束：不造假、不挑數據的 SOTA，實質限制不藏附錄，公式與組件
不作裝飾，efficiency 宣稱成本全額入帳。診斷型、測量型、數位人文型論文
有對應的轉譯框架。

安裝：把 `skills/top-conference-sota-narrative/` 複製到你的 agent 的
skills 目錄即可。英文版為正本，中文版為同步翻譯；維護規則見
[CONTRIBUTING.md](CONTRIBUTING.md)。原始材料來自維護者 2026 年 12 月在**小紅書**上收集的社群公開經驗帖，原帖連結已無法找回；來源與致謝見 [SOURCES.md](SOURCES.md)，原作者認出自己的帖子歡迎開 issue 署名或要求移除。本倉庫的彙編、改寫與新增材料以 [CC BY 4.0](LICENSE) 授權，該授權不涵蓋小紅書原帖。
