# `image_search.py` CLI

在本 skill 目录运行：

```bash
python scripts/image_search.py "offshore wind farm" \
  --filename cover_bg.jpg --slide 01_cover \
  --orientation landscape -o images
```

多张图用 `--batch images/image_queries.json` 并发搜索。清单字段和状态见 [image-searcher.md](image-searcher.md) §5。

## Providers

| Provider | Config | Strength |
|---|---|---|
| `pexels` | recommended: `PEXELS_API_KEY` | modern stock photography, people, workplace, lifestyle |
| `pixabay` | recommended: `PIXABAY_API_KEY` | broad type coverage including photos and illustrations |
| `openverse` | zero-config | fallback aggregator: Wikimedia + Flickr + museums + rawpixel |
| `wikimedia` | zero-config | educational, scientific, geographic, historical |

未指定 `--provider` 时的默认顺序：已配置的 Pexels、已配置的 Pixabay、Openverse、Wikimedia。缺密钥的图库会跳过。

`.env` 查找顺序：当前目录 `.env`、本 skill 目录 `.env`、`~/.ppt-master/.env`。

## 许可

- 默认同时接受 `cc0,pdm,pexels,pixabay,cc by,cc by-sa`。选中的图可能是 `no-attribution` 或 `attribution-required`。
- `--strict-no-attribution` 只接受 `cc0,pdm,pexels,pixabay`。

## 选图与替换

- 默认只下载 metadata 最优的一张，并另存缩小预览到 `.review/<stem>.jpg`。
- 精确主体用 `--require-terms` 或 batch 的 `required_terms`。
- 能看图时加 `--save-candidates`：只保存当前页最多 8 张预览和 `review_sheet.jpg`，不改目标图和 `image_sources.json`。看过后再 `--promote candidate_03.jpg --filename <name>.jpg`。
- 当前页都不合适且 `has_more_candidates` 为真时，用同一搜索词加 `--candidate-page 2`。
- 不能看图时不要加 `--save-candidates`。只接受严格 metadata 命中，并记 `selection_method: metadata-ranked`。
- `--from-url <url> --filename <name>.jpg` 下载用户指定 URL，记为 `license_tier: manual`。

## 输出

- `--save-candidates`：`candidates/<stem>/candidates.json`、最多 8 张预览、`review_sheet.jpg`。
- 最优下载或 `--promote`：原图，以及 `image_sources.json`。
- 清单按 `filename` 幂等写入。已有清单损坏时拒绝覆盖。

## 参数

| Parameter | Default | Description |
|---|---|---|
| `query` (positional, required) | — | Simplified internally |
| `--query-variant` | — | Repeatable alias/translation; batch rows use `query_variants` |
| `--filename` (required) | — | Output filename |
| `-o / --output` | `.` | Output directory; manifest defaults to `<output>/image_sources.json` |
| `--slide`, `--purpose`, `--orientation` | `""`, `""`, `any` | Recorded slide id; `background` / `hero` / `side` / `accent`; `landscape` / `portrait` / `square` |
| `--min-width / --min-height` | `1200 / 800` | Downloaded-pixel floors; `--from-url` honors explicit lower overrides |
| `--provider` | chain | Pin one provider |
| `--strict-no-attribution` | off | Refuse CC BY / CC BY-SA |
| `--require-terms` | — | Repeatable identity gate; comma separates groups, `A\|B` aliases |
| `--save-candidates` | off | Thumbnail mode: one ranked page of previews plus `review_sheet.jpg`, no original |
| `--max-candidates` | `8` | Page size; `0` = complete pool, debugging only |
| `--candidate-page` | `1` | Ranked page; page 2 starts at rank 9 |
| `--promote <candidate>` | — | Download exactly one selected original, enforce gates, write provenance |
| `--from-url <url>` | — | Manual replacement recorded as `license_tier: manual` |
| `--batch` | — | Search every `Pending` / `Failed` row in the query manifest |
| `--manifest <path>` | `<output>/image_sources.json` | Override the provenance manifest path. The batch query file is `--batch`, not `--manifest`. |
| `--concurrency` | `3` | Batch concurrency; also `IMAGE_SEARCH_CONCURRENCY` |

## Batch 与排序

每条必填：`filename`、`query`、`status`。可选：`query_variants`、`candidate_page`、`slide`、`purpose`、`orientation`、`provider`、`strict_no_attribution`、`min_width`、`min_height`、`required_terms`。

排序只看图库 metadata，不看像素。无效许可和零相关直接丢掉。最优下载模式丢掉缺 `required_terms` 的候选。缩略图模式里，只缺一组且搜索词仍强相关的近匹配可以留下，但标 `identity_evidence: visual-verification-required`，不能自动提升。

## 失败

- 所有图库都没有候选：`Needs-Manual`。
- 当前页没有合适图且还有下一页：取 `next_candidate_page`。
- 图库或网络失败：`Failed`，可重试。
- 提升后的原图未通过下载、可读性或尺寸检查：保持 `Needs-Selection`。
- 缺密钥的图库：跳过。
- 退出码：准备好的 `Needs-Selection` 返回 `0`；`Failed` 或 `Needs-Manual` 返回 `1`。
