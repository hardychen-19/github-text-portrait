---
name: github-text-portrait
description: >-
  为 GitHub 主页生成黑白文字肖像卡片。人像由一句英文拼出，带侧光、发光、斜向扫光和终端打字行，
  并填入真实仓库统计。用户要做 GitHub 主页、profile README、neofetch 卡片、文字肖像或 ASCII 头像时使用。
---

# GitHub 文字肖像

把一张人像和一句英文做成 GitHub 个人主页顶部的卡片。脚本在 `scripts/`，不要手写 SVG。

卡片右侧只能用英文和数字。中文在等宽字体里占两格，点线会对不齐；配置里出现非 ASCII 时脚本会警告，这时要改成英文。

## 放到用户的主页仓库

主页仓库必须和 GitHub 用户名同名。把下面这些放进那个仓库，不要放进本技能仓库：

- `scripts/neofetch.py`
- `scripts/prepare_portrait.py`
- `neofetch.json`（从 `templates/neofetch.json` 复制后改）
- `.github/workflows/neofetch.yml`（从 `templates/workflow.yml` 复制）
- `assets/neofetch-portrait.png`

`neofetch.json` 里要改的是 `username`、`motto`、`typed`、`signature` 和 `sections`。`{name}`、`{user}`、`{created}`、`{uptime}`、`{languages}` 会在生成时替换。仓库数、星标、提交、粉丝由 GitHub 统计，不要写死。

人像：

1. 纯色深背景照片先跑 `python scripts/prepare_portrait.py <照片> assets/neofetch-portrait.png`。它只抠掉和上边、左右上半部连通的近黑背景，黑头发和黑衣服会留下。
2. 已经是透明背景的 PNG 直接另存为 `assets/neofetch-portrait.png`。
3. `crop` 是 `[左, 上, 右, 下]`。先用默认值生成，预览后只裁头和肩，再改 `crop` 重跑。

生成：

```bash
GITHUB_TOKEN=$(gh auth token) python scripts/neofetch.py
```

令牌需要能读该用户的贡献统计。把 README 最上面换成：

```html
<p align="center">
  <img src="assets/neofetch.svg" alt="文字肖像" width="100%" />
</p>
```

如果主页上还有旧横幅，删掉那一行。用户要求提交时再提交。

## 预览和发布前检查

用浏览器打开 `assets/neofetch.svg`，确认：

- 不播放动画时人像也是完整的。
- 放大能读出 `motto`，缩小仍能认出五官和眼镜。
- 右侧每一行都在同一列结束，没有被长句子挤出去。
- 信息来自这个用户，不是模板里的示例。

斜向扫光约 7 秒一轮，底行 `$` 后面的句子约 9 秒打完。截图工具往往只拍到第 0 帧，动效以浏览器为准。

每天的 GitHub Action 会用仓库里的 `GITHUB_TOKEN` 重新生成统计并提交 `assets/neofetch.svg`。改文案只改 `neofetch.json` 后重新运行脚本。
