# 主页维护指南

这个公开仓库名为 `belalee-ai`，与 GitHub 用户名一致。GitHub 会把根目录的 `README.md` 显示到 [个人主页](https://github.com/belalee-ai)。本地目录为 `/Users/zhoumenglin/github/belalee-ai`。

## 日常只需要维护这些文件

| 文件或目录 | 用途 |
| --- | --- |
| `README.md` | 主页文案、项目顺序、图片引用和所有可点击链接 |
| `assets/hero-y2k.webp` | 顶部 Y2K 撕纸封面 |
| `assets/latest.webp` | Y2K 简历初版桌面横幅，图片和文字都链接到 [互动简历](https://y2k-resume.belaleeai.com/) |
| [`projects/y2k-resume/README.md`](projects/y2k-resume/README.md) | 公开作品介绍，只放线上可见的内容。四张实机截图来自 `cdn.belaleeai.com/y2k-resume/preview/`，改版时同步图文 |
| `assets/bela-skills.webp` | Skills 封面，点击进入 Bela Skills 仓库 |
| `assets/knowledge-base.webp` | 知识库入口，排在 Skills 前面，整张图跳转飞书知识库首页 |
| `assets/dsh.webp`、`assets/motion.webp`、`assets/editing.webp` | DSH 插件、动效库和自动剪辑工作流的项目横幅 |
| `assets/git-classroom.webp` | 「边做边学」中 Git 与 GitHub 互动课的真实界面 |
| `assets/follow-y2k-v3.svg` | Y2K 粉色网格二维码长图，主页显示此矢量图 |
| `assets/follow-y2k-v3.png` | 3200 × 2450 高清长图，供下载与分享 |
| `assets/y2k/` | 二维码横幅使用的软盘和光盘贴纸 |
| `assets/accounts/` | 横幅配置、视频号和抖音的专用码原图裁切 |
| `scripts/build_follow_banner.py` | 从配置重新生成矢量长图 |
| `.github/workflows/update-stats.yml` | 自动刷新主页统计 |
| `scripts/update_stats.py` | 统计脚本，日常不用修改 |

动效库的横幅和体验入口都指向 [Bela Motion](https://motion-demo.belaleeai.com/)，源码链接指向 [bela-motion](https://github.com/belalee-ai/bela-motion)。

新增项目时，沿用现有栏目样式，配上实际可访问的项目或教程入口。项目维护约定见 [AGENTS.md](AGENTS.md)。

## 换成自己的封面

当前个人封面使用 `proc-2-paper.jpg` 的 800 × 450 WebP 版本。近期项目封面使用 `proc-1-desktop.jpg` 的实景截图。上传前将照片与项目封面压缩为 WebP，保持原始构图。

1. 将图片上传到 `assets/`。新项目横幅沿用 Skills 的 1600 × 534 WebP，课程实拍保留原比例。
2. 在 `README.md` 中把对应 `src` 改成实际文件名，例如 `assets/hero-y2k.webp`。不要把 JPG 文件直接改名为 `.svg`。
3. 把 `alt` 改成图片的简短说明。
4. 把占位介绍改成自己的内容，并添加项目链接。

图片也可以直接点击：

```html
<a href="https://github.com/belalee-ai/你的仓库名">
  <img src="assets/你的封面.webp" alt="项目名称与一句话介绍" width="100%" />
</a>
```

文字链接写法：

```markdown
[查看项目 →](https://github.com/belalee-ai/你的仓库名)
```

## 更新全平台账号

主页使用三列账号卡片。第一行是小红书、视频号和微信号，第二行是即刻、公众号和抖音。Slogan 为「你能在这些平台找到我」，主题玫红为 `#B64F78`。X 和 GitHub 的入口在长图下方。

`assets/accounts/banner.json` 管理平台名称、说明和二维码。小红书、个人微信、即刻名片和公众号使用原图解码得到的 `qr_payload`。视频号和抖音使用平台专用码，通过 `qr_image` 指向同目录下从原图裁出的 PNG。更换专用码时，请保留完整图案和四周留白。

主页 SVG 内嵌贴纸和专用码，文字转为路径，标准二维码用矢量方块绘制。更新配置后重新生成 SVG，再按比例导出 3200 像素宽的 PNG。

重新生成（macOS，需 Python 3 和 Homebrew）：

```bash
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements-design.txt
.venv/bin/python scripts/build_follow_banner.py --font /path/to/fusion-pixel-12px-proportional-zh_hans.ttf
# 如果尚未安装：brew install librsvg
rsvg-convert -w 3200 assets/follow-y2k-v3.svg -o assets/follow-y2k-v3.png
```

横幅统一使用缝合像素 12px 比例版简体中文字体。下载 TTF 压缩包并解压，将对应字体路径传给 `--font`。[字体发布页](https://github.com/TakWolf/fusion-pixel-font/releases/tag/2026.10.25)

修改后应解码成品中的四个标准二维码，逐一核对目标链接。视频号和抖音专用码分别用微信和抖音核对。更新账号时同步核对 README 中的链接与文字。

主页只展示公开账号信息，不包含表格中的绑定手机号、运营商、登录邮箱等管理信息。

## 自动统计

工作流每天北京时间 08:17 更新，也可以到仓库的 **Actions → Update profile stats → Run workflow** 手动运行。只改写 `STATS-START` 与 `STATS-END` 之间的徽章，请保留这两个标记。

统计采用 GitHub 公开 API：所有公开非 Fork 仓库的 Star 总和、关注者数量、公开非 Fork 仓库数量。它们不会复制参考作者的数据，也不包含私有项目。工作流只使用 GitHub 自动提供的 `GITHUB_TOKEN`，无需填写个人访问令牌。

如果 GitHub 因长时间没有仓库活动而暂停定时任务，可到 Actions 重新启用。Fork 仓库首次需要启用工作流。

## 通过 GitHub 网页维护

打开仓库 → 点开 `README.md` → 铅笔编辑 → Preview 预览 → Commit changes。上传图片用 **Add file → Upload files**。修改默认分支后刷新个人主页即可看到结果。

## 在本地维护

```bash
cd /Users/zhoumenglin/github/belalee-ai

git pull --rebase origin main
# 修改 README.md，放入自己的图片

git add README.md assets
git commit -m "Update profile content"
git push origin main
```

提交前先拉取，因为自动统计也可能更新 README。需要开分支时，推送目标始终是自己的 `origin`。本地已关闭 Fork 向上游仓库推送的地址。

## 哪些展示不由 README 控制

左侧头像、显示名、Bio、位置和社交链接在 GitHub **Settings → Public profile** 中设置。下方仓库卡片可以通过个人主页的 **Customize your pins** 选择，最多六项。主页仓库本身不需要启用 GitHub Pages。

## 结构来源

本仓库 Fork 自 [alchaincyf/alchaincyf](https://github.com/alchaincyf/alchaincyf)，参考其「个人横幅、统计、近期项目、精选项目、工具、学习内容、社交账号」排版。当前版本已移除原作者的文案、图片、账号、推广内容与一次性广告清理任务，并独立重写统计逻辑。Fork 的历史提交仍保留上游记录。
