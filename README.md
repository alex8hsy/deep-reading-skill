# Deep Reading Skill (大模型读书四步法)

一套系统化的深度阅读方法论，将任意格式的文档转化为结构化知识体系。

## 核心流程

```
上传文档 → Step 0: 格式转换 → Step 1: 大纲笔记 → Step 2: 九位一体分析 → Step 3: 作者传记 → Step 4: 知识索引 → 完整笔记
```

## 四步法说明

| 步骤 | 名称 | 说明 |
|------|------|------|
| Step 0 | 文件格式转换 | 使用 Microsoft MarkItDown 将 PDF/EPUB/DOCX/PPTX/XLSX/HTML 等转换为 Markdown |
| Step 1 | 大纲笔记 | 分章节整理核心要点、关键概念、逻辑关系、原理流程、案例事件、实操步骤、理论出处 |
| Step 2 | 九位一体分析 | 师承背景、队友继承者、核心论点、关键证据与资源、反对观点、跨领域同构、平行观点、适用边界、作者其他作品 |
| Step 3 | 作者人物传记 | 网络搜索作者成长时间线、标志性事件、趣闻故事、困难遭遇及影响 |
| Step 4 | 知识索引 | 整理书中知名作者、文献、理论出处、思维模型、典型事例、比喻、金句 |

## 项目结构

```
deep-reading-skill/
├── SKILL.md                              # 技能主定义文件（触发规则 + 完整工作流）
├── scripts/
│   └── convert_to_md.py                  # MarkItDown 文件格式转换脚本
├── references/
│   ├── step1_outline_notes.md            # 第一步：大纲笔记 提示词模板
│   ├── step2_nine_dimensions.md          # 第二步：九位一体分析 提示词模板
│   ├── step3_author_biography.md         # 第三步：作者人物传记 提示词模板
│   └── step4_knowledge_index.md          # 第四步：知识索引 提示词模板
├── README.md                             # 本文件
├── LICENSE                               # MIT 许可证
└── .gitignore                            # Git 忽略规则
```

## 依赖

- **Python** >= 3.10
- **MarkItDown**: `pip install 'markitdown[all]'`（支持 PDF/EPUB/DOCX/PPTX/XLSX/HTML 等全格式转换）
- **OpenCC** (可选): `pip install opencc`（繁简转换）

## 使用方式

### 作为 SOLO Skill 使用

将 `deep-reading-skill/` 目录放置到 SOLO 的 skills 目录下，上传任意文档并说"帮我深度阅读这本书"即可自动触发。

### 独立使用转换脚本

```bash
# 安装依赖
pip install 'markitdown[all]'

# 转换文件
python scripts/convert_to_md.py --input book.epub --output book.md
```

### 手动执行四步法

1. 用 `convert_to_md.py` 将文档转为 Markdown
2. 读取 `references/` 目录下的四个提示词模板
3. 将转换后的 Markdown 内容分别代入四个模板执行分析
4. 整合四步输出为完整的深度阅读笔记

## 支持的文件格式

PDF、EPUB、DOCX、PPTX、XLSX、HTML、CSV、JSON、XML、ZIP 等（由 MarkItDown 支持）

## 许可证

[MIT License](LICENSE)
