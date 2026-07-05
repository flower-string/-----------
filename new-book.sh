#!/usr/bin/env bash
# ============================================================
# 新书一键部署脚本 —— 从现有项目提取可复用资产到新书
# 用法: ./new-book.sh <新书目录名>
# 示例: ./new-book.sh "修仙之我有一间工厂"
# ============================================================

set -euo pipefail

# ---------- 颜色 ----------
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# ---------- 检查参数 ----------
if [ $# -lt 1 ]; then
  echo -e "${RED}用法: $0 <新书目录名>${NC}"
  echo -e "示例: $0 \"修仙之我有一间工厂\""
  exit 1
fi

NEW_BOOK_DIR="$1"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo -e "${CYAN}========================================${NC}"
echo -e "${CYAN}   新书一键部署                        ${NC}"
echo -e "${CYAN}========================================${NC}"
echo ""
echo -e "模板块本: ${YELLOW}$SCRIPT_DIR${NC}"
echo -e "新书目录: ${YELLOW}$NEW_BOOK_DIR${NC}"
echo ""

# ---------- 确认 ----------
read -rp "确认部署到「$NEW_BOOK_DIR」? (y/n): " confirm
if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
  echo -e "${YELLOW}已取消${NC}"
  exit 0
fi

# ---------- 收集新书信息 ----------
echo ""
echo -e "${CYAN}--- 新书基本信息 ---${NC}"
read -rp "书名: " BOOK_TITLE
read -rp "作者笔名: " AUTHOR_NAME
read -rp "题材/类型 (如: 修仙/穿越/系统/科技/搞笑): " GENRE
echo ""

# ---------- 1. 创建目录 ----------
echo -e "${YELLOW}[1/9] 创建目录结构...${NC}"
mkdir -p "$NEW_BOOK_DIR"
cd "$NEW_BOOK_DIR"
mkdir -p 正文 人物 设定 大纲 情节 追踪 素材库 对标 拆文库 资料素材
echo -e "  ${GREEN}✓${NC} 目录已创建"

# ---------- 2. 复制 .reasonix/ ----------
echo -e "${YELLOW}[2/9] 复制 Skill 系统...${NC}"
if [ -d "$SCRIPT_DIR/.reasonix" ]; then
  cp -r "$SCRIPT_DIR/.reasonix" .
  echo -e "  ${GREEN}✓${NC} .reasonix/ (${GREEN}$(ls .reasonix/skills/ 2>/dev/null | wc -l)${NC} skills)"
else
  echo -e "  ${YELLOW}⚠ 未找到 .reasonix/，跳过${NC}"
fi

# ---------- 3. 复制 .claude/ ----------
echo -e "${YELLOW}[3/9] 复制 Agent/Hook/Rule 系统...${NC}"
if [ -d "$SCRIPT_DIR/.claude" ]; then
  cp -r "$SCRIPT_DIR/.claude" .
  AGENTS=$(ls .claude/agents/ 2>/dev/null | wc -l)
  HOOKS=$(ls .claude/hooks/*.sh 2>/dev/null | wc -l)
  RULES=$(ls .claude/rules/ 2>/dev/null | wc -l)
  echo -e "  ${GREEN}✓${NC} .claude/ ($AGENTS agents, $HOOKS hooks, $RULES rules)"
else
  echo -e "  ${YELLOW}⚠ 未找到 .claude/，跳过${NC}"
fi

# ---------- 4. 复制 infrastructure 文件 ----------
echo -e "${YELLOW}[4/9] 复制基础设施文件...${NC}"
[ -f "$SCRIPT_DIR/.story-deployed" ] && cp "$SCRIPT_DIR/.story-deployed" . && echo -e "  ${GREEN}✓${NC} .story-deployed"
[ -f "$SCRIPT_DIR/reasonix.toml" ] && cp "$SCRIPT_DIR/reasonix.toml" . && echo -e "  ${GREEN}✓${NC} reasonix.toml"

# ---------- 5. 复制并修改 CLAUDE.md ----------
echo -e "${YELLOW}[5/9] 配置 CLAUDE.md...${NC}"
if [ -f "$SCRIPT_DIR/CLAUDE.md" ]; then
  # CLAUDE.md 中的路由表和协作规则是通用的，只需改项目路径引用
  # 使用 Python 做替换，避免跨平台 sed 差异
python << PYEOF
import re
script_dir = "$SCRIPT_DIR".replace('\\', '/')
new_pwd = "$(pwd)".replace('\\', '/')
book_title = "$BOOK_TITLE"
with open(script_dir + '/CLAUDE.md', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace(script_dir, new_pwd)
c = c.replace('道友你听我解释这是科技', book_title)
with open('CLAUDE.md', 'w', encoding='utf-8') as f:
    f.write(c)
PYEOF
  echo -e "  ${GREEN}✓${NC} CLAUDE.md 已配置"
else
  echo -e "  ${YELLOW}⚠ 未找到 CLAUDE.md，跳过${NC}"
fi

# ---------- 6. 复制并修改写作规范 ----------
echo -e "${YELLOW}[6/9] 配置写作规范...${NC}"

if [ -f "$SCRIPT_DIR/设定/写作规范.md" ]; then
  cp "$SCRIPT_DIR/设定/写作规范.md" 设定/
  echo -e "  ${GREEN}✓${NC} 写作规范.md"
fi

if [ -f "$SCRIPT_DIR/设定/语言风格规范.md" ]; then
  cp "$SCRIPT_DIR/设定/语言风格规范.md" 设定/
  echo -e "  ${GREEN}✓${NC} 语言风格规范.md"
fi

# 提示用户手动修改写作规范中的角色描述
echo -e "  ${YELLOW}📝 记得修改设定/写作规范.md 和 设定/语言风格规范.md 中的角色描述为新书角色${NC}"

# ---------- 7. 创建小说元数据模板 ----------
echo -e "${YELLOW}[7/9] 创建小说元数据模板...${NC}"

cat > "小说元数据.md" << METAEOF
# 小说元数据

## 基本信息

- **书名：** $BOOK_TITLE
- **作者：** $AUTHOR_NAME
- **类型/题材：** $GENRE
- **预计字数：**
- **状态：** 筹划中
- **主角：** （待定）
- **重要配角：** （待定）

## 完整简介

（待写）

## 一句话梗概

> （待写）

## 核心卖点

- 
- 
- 

## 目标读者

- 
- 

## 目录结构

\`\`\`
.
├── 正文/          # 小说正文章节
├── 人物/          # 角色档案
├── 设定/          # 世界观、规则、背景
├── 情节/          # 大纲、分卷、章节规划
├── 追踪/          # 写作上下文、伏笔
├── 素材库/        # 情节模块
├── 对标/          # 对标书分析
├── 拆文库/        # 拆文分析
├── 资料素材/      # 参考资料
└── 小说元数据.md  # 本文件
\`\`\`
METAEOF
echo -e "  ${GREEN}✓${NC} 小说元数据.md 已创建"

# ---------- 8. 创建 .gitkeep ----------
echo -e "${YELLOW}[8/9] 初始化空目录...${NC}"
for dir in 正文 人物 设定 大纲 情节 追踪 素材库 对标 拆文库 资料素材; do
  touch "$dir/.gitkeep"
done
echo -e "  ${GREEN}✓${NC} 空目录已初始化"

# ---------- 10. 复制辅助工具 ----------
echo -e "${YELLOW}[10/10] 复制辅助工具...${NC}"
if [ -f "$SCRIPT_DIR/count_hanzi.py" ]; then
  cp "$SCRIPT_DIR/count_hanzi.py" .
  echo -e "  ${GREEN}✓${NC} count_hanzi.py (字数统计)"
fi
echo -e "  ${GREEN}✓${NC} 辅助工具已复制"

# ---------- 完成 ----------
echo -e "${YELLOW}[9/9] 创建项目说明...${NC}"

cat > "README.md" << READMEEOF
# $BOOK_TITLE

**作者:** $AUTHOR_NAME
**题材:** $GENRE

## 项目结构

\`\`\`
├── 正文/          # 小说正文章节
├── 人物/          # 角色档案
├── 设定/          # 世界观、规则、背景
├── 大纲/          # 卷纲、细纲
├── 情节/          # 情节灵感
├── 追踪/          # 上下文、伏笔、时间线
├── 素材库/        # 情节模块、素材
├── 对标/          # 对标书分析
├── 拆文库/        # 拆文分析
├── 资料素材/      # 参考资料
├── .reasonix/     # Reasonix Skill 系统
├── .claude/       # Claude Agent/Hook/Rule 配置
├── CLAUDE.md      # 协作规则
├── 小说元数据.md  # 项目元数据
└── README.md      # 本文件
\`\`\`

## 可用命令

| 命令 | 功能 |
|------|------|
| /story | 工具箱主入口 |
| /写长篇 | 长篇网文写作 |
| /写短篇 | 短篇网文写作 |
| /审查 | 多视角审查 |
| /去AI味 | 去除 AI 痕迹 |
| /封面 | 生成封面 |
| /world-building | 世界观构建 |
| /pace-planner | 爽点节奏规划 |

## 部署时间

$(date '+%Y-%m-%d %H:%M')
READMEEOF
echo -e "  ${GREEN}✓${NC} README.md 已创建"

# ---------- 完成 ----------
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  部署完成!                            ${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "新书目录: ${CYAN}$(pwd)${NC}"
echo -e "书名:     ${YELLOW}$BOOK_TITLE${NC}"
echo -e "作者:     ${YELLOW}$AUTHOR_NAME${NC}"
echo ""
echo -e "${YELLOW}接下来:${NC}"
echo -e "  1. cd $NEW_BOOK_DIR"
echo -e "  2. 修改 设定/写作规范.md 中的角色描述"
echo -e "  3. 修改 设定/语言风格规范.md 中的角色范例"
echo -e "  4. 打开 CLAUDE.md 开始写作"
echo -e "  5. 或运行 /story-setup 重新部署 hooks (可选)"
echo ""
echo -e "${CYAN}祝写作顺利!${NC}"
