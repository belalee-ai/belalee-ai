# 维护李贝拉 Bela 的 GitHub 首页

本仓库的 `README.md` 会直接显示在 [belalee-ai 个人主页](https://github.com/belalee-ai)。页面由 GitHub 渲染 Markdown，修改首页内容无需部署。图片生成命令和手动维护步骤见 [MAINTENANCE.md](MAINTENANCE.md)。

## 项目和封面

- 保留个人封面、自媒体账号和「最近在做」。项目展示从「知识库」开始，后接 Skills。「知识库」整张横幅和文字入口都指向[飞书知识库首页](https://belalee-ai.feishu.cn/wiki/R21swZia3imfOGkLSU3cmGRKnVg)。
- 新栏目沿用现有写法：二级标题、包在链接内的图片、第一人称中文简介和文字入口。说明读者点进去能看到或做什么。区分在线体验、项目源码、上游平台和课程。
- 新项目横幅参考 `assets/bela-skills.webp` 和 `assets/knowledge-base.webp`，沿用浅粉网格、深莓红标题和复古数码物件。导出约 1600 × 534 的 WebP，存入 `assets/`。实际界面截图保留原比例。图片附上描述项目与点击目标的 `alt`。
- 用项目当前的公开仓库、README 或演示页核对名称、功能、数量和入口。仓库迁移后更新图链和文字链。飞书链接同时核对分享设置，登录状态下能读不等于访客能读。

## 自媒体账号

- 账号卡片的数据源是 `assets/accounts/banner.json`。主页展示 `assets/follow-y2k-v3.svg`，点击打开同版高清 PNG。账号变更也要同步 README 的 `ACCOUNTS-START` 与 `ACCOUNTS-END` 之间的文字。
- 标准二维码从原图解码，将原始目标保存为 `qr_payload`。视频号、抖音等平台专用码使用 `qr_image` 指向原图裁片，保留完整图案和留白。核对平台、昵称和主副账号后再替换。
- 运行 `scripts/build_follow_banner.py` 生成 SVG，再按维护指南导出 PNG。检查首页显示宽度和高清图，标准码逐个解码比对，专用码在对应 App 扫描。若只核对了原图或裁片，交付时说明验证范围。
- 如需同步飞书账号表，先读取目标行的现有附件，按账号匹配原件并保留有效旧图。写入后回读对应单元格。公开仓库只包含主页展示用的账号资料。

## 提交与发布

1. 用 `git status -sb`、`git remote -v` 和 `git fetch origin` 确认工作区与远端。个人主页的发布目标是 `belalee-ai/belalee-ai` 的 `main`。统计工作流可能已更新远端 README，合并时保留最新徽章。
2. 保留 README 的 `STATS-START` 和 `STATS-END` 标记。徽章由 `.github/workflows/update-stats.yml` 调用 `scripts/update_stats.py` 刷新。
3. 提交前运行 `git diff --check`，核对图片实际存在、中文清晰、整图和文字入口正确，检查暂存文件列表。仓库结构或重新出图的步骤有变化时，同步维护指南。
4. 发布后核对远端提交，再打开公开个人主页检查新横幅、账号高清图和项目入口。README 更新本身无需 GitHub Pages 构建。
