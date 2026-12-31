---
name: ppt-master-image-search
description: >-
  Searches openly licensed web images and downloads them with provenance.
  Use when the user asks to search and download images, 搜图, 下载配图,
  找菜单或价格照片, 为 slides 配真实图片, or mentions ppt-master-image-search.
  Make sure to use this skill whenever a presentation or document needs a
  real photo, menu, price board, landmark, product, or other visual proof
  instead of a bare number or placeholder.
---

# PPT Master Image Search

从 ppt-master 拆出的搜图下载。按搜索词在开放许可图库里找图，下载原图，并记下出处和许可。

本 skill 在 `skills/html-presentation/Auxiliary Skills/ppt-master-image-search/`。脚本路径相对本目录。

## 何时用

- 页面需要真实照片、菜单、价目牌、地标、产品或现场证据。
- 用户要求按搜索词搜索并下载图片。
- 不要用两个大数字或占位图代替能看见的证据。

## 依赖

```bash
pip install -r requirements.txt
```

需要 `requests` 和 `Pillow`。Openverse、Wikimedia 不用密钥。Pexels、Pixabay 有密钥时优先用：把 `PEXELS_API_KEY`、`PIXABAY_API_KEY` 放进当前目录 `.env`、本 skill 目录 `.env`，或 `~/.ppt-master/.env`。没有密钥时自动跳过这两家。

## 工作流

1. 把画面意图写成完整要求：主体、视角、构图、能否裁切。意图留给验收，不要原样丢给搜索接口。
2. 另写一条短搜索词：保留专名和消歧，去掉情绪、画质、构图、颜色和否定词。
3. 精确主体（公司、产品、地标、人物、店名）加上 `--require-terms`。一组一个身份锚点，`|` 表示别名。
4. 能看图时用 `--save-candidates`，先看缩略图，再 `--promote` 选中的一张。不能看图时才走默认的 metadata 最优下载。
5. 下载后打开原图核对主体是否对。不对就换候选页、换搜索词，或请用户给 URL 后用 `--from-url`。
6. 读 `image_sources.json`。`license_tier` 为 `attribution-required` 时，页面上要写出作者、来源和许可。

完整规则见 [references/image-searcher.md](references/image-searcher.md)。参数和清单格式见 [references/cli.md](references/cli.md)。

## 搜索词

| 意图 | 搜索词 |
|---|---|
| 通用场景 | `boardroom meeting` |
| 精确主体 | 官方名称加必要地理信息 |
| 中英别名 | 主搜索词 + `--query-variant` |
| 避免 | `not tourist snapshot` 这类否定词 |

精确主体示例：

```bash
python scripts/image_search.py "Luckin Coffee menu" --filename luckin-menu.jpg --require-terms "Luckin|瑞幸" --save-candidates -o images
```

## 常用命令

在本 skill 目录执行，或把脚本写成绝对路径。

```bash
python scripts/image_search.py "Luckin Coffee menu board" --filename luckin-menu.jpg --orientation landscape --save-candidates -o images
python scripts/image_search.py --promote candidate_03.jpg --filename luckin-menu.jpg -o images
python scripts/image_search.py "Luckin Coffee menu board" --filename luckin-menu.jpg --save-candidates --candidate-page 2 -o images
python scripts/image_search.py --from-url "https://example.com/menu.jpg" --filename luckin-menu.jpg -o images
```

多张图用 batch：

```bash
python scripts/image_search.py --batch images/image_queries.json -o images --save-candidates
```

默认许可：CC0、Public Domain、Pexels、Pixabay、CC BY、CC BY-SA。自动拒绝 NC、ND、All Rights Reserved 和未知许可。页面不能放署名时加 `--strict-no-attribution`。

## 许可与署名

| Tier | 许可 | 页面署名 |
|---|---|---|
| `no-attribution` | CC0、Public Domain、Pexels、Pixabay | 不用 |
| `attribution-required` | CC BY、CC BY-SA | 要写作者、来源；CC 许可还要写 CC 标记 |
| `manual` | 用户给的 URL | 权利由用户负责 |

下游只看 `license_tier`，不要自己解释原始许可字符串。

## 失败时

- 当前页没有合适图且 `has_more_candidates` 为真：先翻下一页，不改搜索词。
- 候选池用尽：再换译名、别名、视角或消歧词。
- 仍找不到：标 `Needs-Manual`，或请用户给 URL。
- 不要为了凑图放宽 `required_terms`，也不要把差不多的错图当成通过。
