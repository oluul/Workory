# 图示源文件

`.github/assets/` 下的 PNG 由这里的 HTML 生成（GitHub 深色风格，Noto Sans SC + Inter 字体）。修改后重新生成：

```bash
cd .github/assets && npm init -y && npm i @fontsource/noto-sans-sc@5 playwright pngquant-bin
```

```bash
cd src && node render.js how-it-works journey sync files && for f in *.png; do ../node_modules/pngquant-bin/vendor/pngquant --quality=85-98 --speed 1 --force --output ../$f $f && rm $f; done
```

这些文件只在上游，`bb-setup` 初始化时会删除整个 `.github/assets/`。
