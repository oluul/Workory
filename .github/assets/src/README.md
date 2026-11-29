# 图示源文件

`.github/assets/` 下的 SVG 由 [`diagrams.py`](diagrams.py) 生成：GitHub Primer 配色，每张图有浅色、深色两个版本（`*-dark.svg`），文档中用 `<picture>` 按读者的 GitHub 主题自动切换。用到的字会被抽成子集内嵌进 SVG，在任何设备上显示一致。

图中文字统一用英文；图的标题写在文档的 Markdown 里，SVG 中不再重复。

修改后重新生成：

```bash
pip install fonttools brotli
```

```bash
npm i @fontsource/noto-sans@5 @fontsource/jetbrains-mono@5
```

```bash
mkdir -p fonts && cp node_modules/@fontsource/noto-sans/files/noto-sans-latin-{400,700}-normal.woff2 node_modules/@fontsource/jetbrains-mono/files/jetbrains-mono-latin-400-normal.woff2 fonts/
```

```bash
python3 .github/assets/src/diagrams.py fonts .github/assets
```

这些文件只在上游，`bb-setup` 初始化时会删除整个 `.github/assets/`。
