# Bela 的主页维护指南

[个人主页](https://github.com/belalee-ai) 展示同名公开仓库 `belalee-ai/belalee-ai` 的 [README.md](README.md)。日常改文案、跳转目标或内容顺序，直接编辑这个文件即可。提交到 `main` 后刷新主页查看。

## 从哪里改

| 想做的事 | 操作 |
| --- | --- |
| 个人网站上线 | 核对最终域名，换掉写着「个人站筹备中」的封面，给整图加链接。预告文字为 `belalee.com`，目前的作品和 CDN 用 `belaleeai.com` 的子域名 |
| 更新飞书入口 | 一起改导航、横幅和介绍中的[知识库链接](https://belalee-ai.feishu.cn/wiki/R21swZia3imfOGkLSU3cmGRKnVg)，从未登录的浏览器验证 |
| 更新账号 | 找 `ACCOUNTS-START`，改桌面和手机卡片、折叠清单和相关高清码 |
| 上架 Skill 或课件 | [Skills](https://github.com/belalee-ai/bela-skills) 和[直播课件目录](https://belalee-ai.feishu.cn/wiki/QOIRwwIRViC3OvkzdVJcEqWBnlh) 会各自更新。新增内容一般不必改首页 |
| 加作品 | 在 `WORKS-START` 后插入新横幅、介绍和体验链接。每个项目单独一组 |
| 更新简历的幕后记录 | 编辑 [三次改版和实机截图](projects/y2k-resume/README.md)，原有实拍资源在 `y2k-resume/preview/` |
| 更新 GitHub 原生置顶 | 在个人主页的 Pinned 区点 Customize your pins，选择想展示的公开项目 |

## 加一件作品

先做一张 **2000 × 584** 的画稿，导出约 **1600 × 467** 的 WebP。左侧放标题和一句话，右侧放真实场景。用小屏查看标题，保留项目本身的视觉特点。矢量动画只用自包含的 SVG，默认画面要完整，动画放在 `prefers-reduced-motion: no-preference` 条件下。

复制下方结构，将示例地址、文件名和文字换成真实值。线上体验和源码分别给入口。如果源码未公开，可只保留体验链接。

```markdown
<a href="https://example.com/"><img src="https://cdn.belaleeai.com/github-profile/project-0123456789.webp" alt="作品名 · 点图打开在线体验" width="100%"></a>

介绍一个你想解决的问题，告诉读者点进去可以先试哪一步。

[✨ **在线体验**](https://example.com/) · [源码](https://github.com/OWNER/REPO)
```

## 上传和替换图片

新图都放在 Cloudflare R2 公开桶 `belaleeai-public` 的 `github-profile/` 目录。这个目录只放适合公开展示的成品。上传前压缩图片，保留二维码的清晰边缘。用文件内容的 SHA-256 前 10 位命名，可避免浏览器或 GitHub 的旧缓存。

```bash
# 在素材目录中运行。把 project.webp 换成实际文件。
digest=$(shasum -a 256 project.webp | cut -c1-10)
cp project.webp "project-$digest.webp"
```

1. 在 R2 对象列表进入 `github-profile/`，上传带摘要的文件，保留旧图供历史版本使用。
2. 打开 `https://cdn.belaleeai.com/github-profile/文件名`，检查图片内容。README 的 `src` 填这个公开地址，`href` 填访客点击后应到达的位置。
3. 在仓库根目录运行 `python3 scripts/check_profile.py --online`。它检查栏目标记、页内导航、图片说明、卡片与文字入口是否一致、公开响应、文件类型和摘要。省略 `--online` 可以只在本地检查结构。外部平台上的账号归属仍需人工核对。

## 更新社交账号和二维码

- 封面、知识库、Skills、直播课件和九个社交入口使用 `<picture>`。窗口宽度不超过 620 像素时，浏览器选用 `source` 里的窄屏图。768 至 959 像素时，GitHub 的个人资料侧栏占去部分宽度，也使用窄屏图。其余情况取 `img` 的 `src`。替换时同时检查两套图。不需要额外小图的新作品，使用上面的普通模板即可。
- 桌面保留能直接扫描的首排二维码，手机卡片放大平台图标，点击可直接跳转或看高清大图。卡片下的「扫码」打开六张码的合图。
- 主页每行三张独立卡片，桌面和手机都可点。小红书、视频号、微信号在第一排。视频号、微信号和公众号点击打开各自大图。普通浏览器打开公众号二维码里的地址会跳到微信客户端下载页，卡片要指向大图。第二排是即刻、公众号、抖音，第三排是哔哩哔哩、X 和 YouTube。箭头表示直达，取景框表示扫码，放大镜表示搜索。
- 在确认 YouTube 主页前保留明确标注的同名搜索。拿到频道地址后同时更换搜索卡片和文字链接。
- 标准码从原件解码后重建，四周至少保留四个模块的白边。视频号保留微信专用码原图和头像，按比例缩放。更新时检查单独卡片、高清图与合图的扫码结果，使用平台 App 实测。
- 调整布局时，单张卡片的 `width` 和同一行的空白合计不要超过可用宽度。文字清单放在 `<details>` 里，保留一行一个入口，方便复制和无图访问。
- `assets/` 和 `scripts/build_follow_banner.py` 保留旧版素材与生成逻辑。当前主页不读取旧长图及 `assets/accounts/banner.json`。替换新图请按上节操作。

## 发布前后

```bash
git status -sb
git fetch origin
git diff --check
python3 scripts/check_profile.py --online
```

确认当前分支和远端没有未合并的提交，再只暂存本次修改。编辑后在 Chrome 打开 [GitHub 主页](https://github.com/belalee-ai)，检查首屏、窄屏换行、图片代理和项目入口。撤回图片改动时把 README 改回历史文件名即可。

### 自动统计

既有工作流 [Update profile stats](.github/workflows/update-stats.yml) 按北京时间每天 08:17 的计划运行，也可在 Actions 手动触发。只更新 `STATS-START` 和 `STATS-END` 之间的三个徽章。统计范围为本人公开且非 Fork 的仓库、它们的 Star 总和及账号关注人数。徽章配色由 [统计脚本](scripts/update_stats.py) 管理。
