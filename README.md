# youth-campus-fiction-skill

一个用于创作原创青春校园小说的 AI 写作技能（Agent Skill）。风格主轴参考《中学生博览》“我的青春我的梦”丛书所代表的四季校园气质，覆盖春、夏、秋、冬四种情绪模式。

技能本身只有规则，不绑定任何特定平台：凡是能载入 `SKILL.md` 约定的 AI 写作/编程助手，或能接受一段系统提示的对话模型，都可以直接使用。

## 当前版本

`v0.2`：单文件合并版（推荐）。

已将 README、SKILL.md 和六个 references 合并为可直接上传的 [单文件 SKILL.md](single-file/youth-campus-fiction/SKILL.md)，保留四季模式、故事结构、章节标题信号、安全边界和示例，删除安装、发布等对人类才有用的重复说明。上传包见 [youth-campus-fiction-v0.2-single.zip](dist/youth-campus-fiction-v0.2-single.zip)。

原 `v0.1` 多文件包保留在 `skills/youth-campus-fiction/`，作为后续正文校准和开发使用。两个版本都基于 94 册主丛书、3518 个有效章节标题和 15 项辅助书目，不包含杂志正文，也不声称完成了全文风格统计。

## 功能

- 写青春校园短篇、开篇、章节和故事梗概。
- 切换春、夏、秋、冬四种季节气质。
- 控制第一/第三人称、长度、情绪和结局。
- 支持友情、学业、家庭、成长和年龄适宜的初恋题材。
- 提供修改模式，修复空泛抒情、对话演讲化、动机不清和说教结尾。
- 内置反套路与校园真实感检查。

## 目录结构

```text
youth-campus-fiction-skill/
├── README.md
├── LICENSE
├── .gitignore
├── .gitattributes
├── skills/
│   └── youth-campus-fiction/
│       ├── SKILL.md
│       ├── LICENSE
│       └── references/
│           ├── style-profile.md
│           ├── seasonal-modes.md
│           ├── story-engine.md
│           ├── corpus-index.md
│           ├── chapter-title-signals.md
│           └── calibration-protocol.md
├── single-file/
│   └── youth-campus-fiction/
│       └── SKILL.md
├── examples/
│   ├── prompts.md
│   ├── sample-story.md
│   └── test-cases.md
├── dist/
│   └── *.zip
└── scripts/
    ├── validate_skill.py
    └── analyze_chapter_titles.py
```

## 安装

技能只依赖一个 `SKILL.md`，三种方式任选。

### 方式一：放进 skills 目录（推荐）

把 `single-file/youth-campus-fiction/` 整个目录复制到你所用工具的 skills 目录。用户级目录一般是 `~/.<tool>/skills/`，项目级目录一般是 `./.skills/`，具体以工具文档为准：

```powershell
$skills = "SKILLS_DIR"   # 替换为你的 skills 目录
Copy-Item -Recurse "single-file\youth-campus-fiction" "$skills\youth-campus-fiction"
```

```text
用户级：SKILLS_DIR\youth-campus-fiction\SKILL.md
项目级：你的项目/.skills/youth-campus-fiction/SKILL.md
```

### 方式二：当作提示词载入

工具没有 skills 机制时，直接把 `single-file/youth-campus-fiction/SKILL.md` 的正文作为系统提示、项目规则文件或对话首条消息载入，效果一致。

### 方式三：用分发包

仓库已带两个包，直接下载即可：

- `dist/youth-campus-fiction-v0.2-single.zip`：只有一个 `SKILL.md`，可直接导入支持“技能包”的工具；
- `dist/youth-campus-fiction-skill-v0.2.zip`：完整仓库快照，供二次开发参考。

ZIP 内不含杂志正文。改过内容后可重新打包：

```powershell
New-Item -ItemType Directory -Force dist | Out-Null
Compress-Archive -Path "single-file\youth-campus-fiction" -DestinationPath "dist\youth-campus-fiction-v0.2-single.zip" -Force
```

在 macOS/Linux 上分发时，用 `python -m zipfile -c` 或 `zip -r` 打包，避免 Windows 生成的条目分隔符在部分解压工具里变成反斜杠文件名。

### 触发示例

技能名或斜杠命令可用时：

```text
/youth-campus-fiction 写一个 2000 字的夏主题校园短篇，主角是高三男生，故事发生在毕业前最后一次晚自习。
```

自然语言触发：

```text
用青春校园小说技能写一个秋天关于友情的故事。
```

## 校验

无需安装第三方依赖。校验单文件版和多文件开发包：

```powershell
python scripts/validate_skill.py --skill-dir "single-file/youth-campus-fiction" --single-file
python scripts/validate_skill.py
```

校验内容包括：

- `SKILL.md` 是否存在；
- YAML frontmatter 是否完整；
- `name` 是否符合命名规则并与目录一致；
- `description` 是否为单行且不超过 1024 字符；
- 正文是否少于 500 行；
- 是否残留未完成标记；
- 多文件版的六个参考文件是否齐全。

## 示例

更多提示词见 [examples/prompts.md](examples/prompts.md)，原创样例见 [examples/sample-story.md](examples/sample-story.md)，正向与边界测试见 [examples/test-cases.md](examples/test-cases.md)。

## 后续校准

如果获得合法可用的正文，按 [语料校准协议](skills/youth-campus-fiction/references/calibration-protocol.md) 抽样、统计和盲测，再升级为 `v0.3`。不要在仓库中发布正文或长段落摘录。

## 发布到 GitHub

仓库已按 `main` 分支初始化，`.gitignore` 排除了缓存和语料目录，但保留 `dist/*.zip` 以便读者直接下载。在仓库目录执行：

```bash
git add .
git commit -m "Add youth campus fiction writing skill"
gh auth login
gh repo create youth-campus-fiction-skill --public --source=. --remote=origin --push
```

没有 GitHub CLI 时，先在 GitHub 网站创建空仓库，再：

```bash
git remote add origin https://github.com/<你的用户名>/youth-campus-fiction-skill.git
git branch -M main
git push -u origin main
```

仓库简介可写：`原创青春校园小说写作技能：四季情绪模式、三场景故事结构、3518 个章节标题信号、修改模式与边界规则。`

本 Skill 与《中学生博览》、各参考书作者或出版社无隶属关系。书名和书目信息仅用于说明灵感来源，Skill 内容为原创写作规则。

## 许可

代码与原创写作规则采用 MIT License，见 [LICENSE](LICENSE)。
