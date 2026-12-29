# CochraneK · 项目集

[打开项目集](https://cochranek.github.io/) · [各国近现代史目录](https://cochranek.github.io/history-country/countries/) · [越南卷](https://cochranek.github.io/history-country/vn/) · [连续年表](https://cochranek.github.io/history-country/#view=timeline) · [地图探索](https://cochranek.github.io/history-country/#view=map)

[![越南近现代史 · 奠边府运粮途中，AI 插画](covers/vietnam.webp)](https://cochranek.github.io/history-country/)

《越南近现代史》收录 11 章、468 条原文。可以从 1954 年的奠边府读起，也可以[返回序章](https://cochranek.github.io/history-country/#view=read&id=e6819097dbe3e4)。

[离线阅读器](https://cochranek.github.io/history-country/downloads/vietnam.html) · [连续年表 PDF](https://cochranek.github.io/history-country/downloads/timeline.pdf)

## 发布约定

首页、封面和站点图标由本仓库维护。每个项目使用独立目录。GitHub Actions 从 `main` 生成静态站点并交给 GitHub Pages。

各国近现代史使用 `history-country/<国家代码>/` 存放各卷成品。每个两位小写国家代码目录提供自己的 `index.html`、素材和下载件。网站根据各卷的页面标题生成国家目录。请在相应的源项目更新内容，发布越南卷只会替换 `history-country/vn/`。

读者原有的 `/history-country/` 地址继续打开越南卷。构建时生成兼容入口，保留章节、地图、年表和下载链接。更早的 `/history-country-pages/` 会自动跳转。
