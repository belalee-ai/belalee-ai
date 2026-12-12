# 维护李贝拉 Bela 的 GitHub 主页

根目录的 [README.md](README.md) 直接显示在 [个人主页](https://github.com/belalee-ai)。发布步骤和新增作品的模板见 [MAINTENANCE.md](MAINTENANCE.md)。

## 内容顺序

- 页首是个人网站预告。`belalee.com` 按设想保留为画面上的文字，等站点上线并核实归属后再加链接。它和现有作品使用的域名不同。
- 封面下方的导航、知识库横幅和介绍都要指向同一个[飞书知识库首页](https://belalee-ai.feishu.cn/wiki/R21swZia3imfOGkLSU3cmGRKnVg)。飞书提供内容和素材，GitHub 保持独立的版式。
- 「自媒体账号」放可独立点击的卡片、微信号、合作邮件和高清码。保留 `ACCOUNTS-START` 与 `ACCOUNTS-END`。链接清单与卡片同步，清单里每行一个平台。
- 「创作工具与直播课件」分别指向公开的 Bela Skills 仓库和飞书课件目录。不要把访客带到无权访问的仓库。检查公开链接时使用无登录状态。
- 「最近在做」只放选定的作品。每件作品一张横幅，一段简短的第一人称介绍和明确的文字入口。整张图优先直达在线体验，源码、演示、幕后记录分别标明。用当前的公开页面核对名称、功能和数字。
- 新作放在 `WORKS-START` 和 `WORKS-END` 之间。除非明确需要，不自动列出所有仓库。

## 素材与账号

- 保持玫红主色、粗黑体、简短易读的中文标题和真实作品画面。使用 `<picture>` 的位置同步检查桌面 `src` 和手机 `srcset`，手机卡片要方便点按。项目可以有各自的配色。不要拉伸截图或重新生成肖像、二维码。
- 压缩后的展示图、二维码大图都从 `https://cdn.belaleeai.com/github-profile/` 引用。文件名包含内容摘要，先上传新文件并验证，再改 README。保留旧地址以便回退。`assets/` 中的旧版物料只作存档。
- 仅使用已确认属于主账号的公开资料。标准二维码逐个解码比对，视频号专用码保留完整图案与留白。未用 App 实扫时明确说明。没有确认的网址不要猜测。
- 不提交飞书原表、绑定资料、未公开链接、密钥、浏览器状态或未压缩的设计源文件。若受托更新飞书账号表，先核对账号和现有附件，再写入并回读。

## 检查和发布

1. 在 `belalee-ai/belalee-ai` 检查 `git status -sb`、`git remote -v` 和 `git fetch origin`。保留其他人的改动。发布分支为 `main`。
2. 保留 `STATS-START` 和 `STATS-END`，由既有的 `.github/workflows/update-stats.yml` 调用 `scripts/update_stats.py` 更新。统计提交可能比本地新。
3. 运行 `python3 scripts/check_profile.py --online` 和 `git diff --check`。核对暂存清单、链接目标和二维码。发布方法变化时同步更新指南。
4. 发布后比对远端提交，在 Chrome 的个人主页核对桌面、窄屏、图片、折叠链接和项目跳转。GitHub 会代理外部图片。
