# GitHub 文字肖像

用一句英文把人像拼出来，生成 GitHub 主页顶部的卡片。深色背景上是黑白文字肖像，背后有竖排签名；右侧是终端风格的个人信息和真实 GitHub 统计。一道斜光会划过肖像，底行会自己打出一句命令。

![Hardy Chen 的主页卡片](assets/preview.png)

## 安装到主页仓库

仓库名要和 GitHub 用户名相同。把这些文件放进去：

| 文件 | 作用 |
| --- | --- |
| `scripts/neofetch.py` | 生成 `assets/neofetch.svg` |
| `scripts/prepare_portrait.py` | 去掉近黑背景，保留深色头发和衣服 |
| `neofetch.json` | 从 `templates/neofetch.json` 复制后填写 |
| `.github/workflows/neofetch.yml` | 从 `templates/workflow.yml` 复制，每天更新统计 |

```bash
python scripts/prepare_portrait.py photo.jpg assets/neofetch-portrait.png
GITHUB_TOKEN=$(gh auth token) python scripts/neofetch.py
```

需要 Python 3 和 Pillow（`pip install pillow`）。令牌用 `gh auth token` 即可，Action 里用自带的 `GITHUB_TOKEN`。

在主页 `README.md` 顶部加入：

```html
<p align="center">
  <img src="assets/neofetch.svg" alt="文字肖像" width="100%" />
</p>
```

## 配置

`motto` 会按亮度一个字母一个字母铺满人像。`typed` 是底行打出来的命令。`signature` 是人像背后的竖排大字。`crop` 是人像上的 `[左, 上, 右, 下]`。

右侧字段支持 `{name}`、`{user}`、`{created}`、`{uptime}`、`{languages}`。统计区固定为仓库、星标、关注、粉丝、提交、复刻、issue 和 pull request。

卡片用等宽字体对齐，字段请用英文。中文会占两格，点线会对不齐，脚本会给出警告。

`{languages}` 按公开仓库的代码量取前三名。提交数用 GitHub 的贡献统计，不是把每次提交记录加总后的估算。

## 给 AI 助手

安装这个目录为技能后，助手按 [SKILL.md](SKILL.md) 操作：写配置、处理人像、生成卡片、放进主页 README，并在浏览器里核对。不要手写 SVG。

## 许可

[MIT](LICENSE)
