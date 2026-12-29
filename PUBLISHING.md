# 将作品接入项目集

[项目集首页](https://cochranek.github.io/) · [已接入作品](README.md) · [部署记录](https://github.com/CochraneK/cochranek.github.io/actions/workflows/pages.yml)

有独立网站的作品可以只在项目集首页添加链接，继续由原站发布。需要由本站托管的作品，按下列步骤接入。修改仓库可见性或 README 本身不会配置跨仓库同步。

## 先确定读者使用的地址

| 用途 | 链接写法 |
| --- | --- |
| 分享作品 | 直接使用线上网址，如 [越南卷](https://cochranek.github.io/history-country/vn/)。原网址仍可用时不用改。 |
| 分享某一页或文件 | 保留子路径、大小写、查询参数和书签，如 [1954 年年表](https://cochranek.github.io/history-country/vn/#view=timeline&year=1954) 和 [打印件](https://cochranek.github.io/history-country/vn/downloads/timeline.pdf)。 |
| 检查同步结果 | 在维护说明中链接[展示仓库的成品目录](https://github.com/CochraneK/cochranek.github.io/tree/main/history-country/vn/)。 |
| 阅读源码或开发文档 | 在源仓库 README 中保留相对链接。公开页面只引用访客可以访问的内容。 |

迁移前检查其他 README、徽章、插图、下载按钮和二维码。指向源仓库文件、原始文件地址或 Releases 的公开链接，需要为访客另备公开文件后再换网址。已对外分享的页面应保留原路径或兼容入口。

## 只收录公开链接

已有独立网站或公开使用指南时，直接指向访客可以使用的页面。可参照 Book-Meal、SecondMe、Yi-Hot 和 Voicemod Portrait。

1. 在[首页](index.html)添加导航、作品卡片和对应的 `gallery` 预览。卡片在禁用 JavaScript 时也要能访问。子页面有稳定网址时，可给截图单独提供 `path` 和 `action`，路径相对于卡片的目标网址解析。
2. 将封面放入 [covers](covers/)，将真实截图放入 [covers/screens](covers/screens/)。设置 `responsive: true` 时，同一个视图需要 `名称.webp` 和 `名称-mobile.webp` 两个版本。同步更新[作品列表](README.md)和[分享图](covers/projects.jpg)。
3. 在手机和电脑上分别测试卡片、预览和直达链接，确认访客不用登录就能查看。保留项目网址的大小写，例如 `/Voicemod_Portrait/`。

外链项目继续在原站发布，无需配置跨仓库同步，也无需将应用、数据或访问凭据放进展示仓库。

## 由本站托管成品

1. **确认公开范围。** 在源仓库把网页、所需资源和允许下载的文件生成到干净的输出目录。检查 HTML、JavaScript、数据文件和下载件中实际包含的内容。访客可以保存这些文件。原稿、内部记录、未公开数据和凭据留在源仓库或受控环境。
2. **登记展示目录。** 每个作品占用独立路径。参照药枢和 CRIS，在[文件清单](.github/project_files.py)中列出成品，随首次部署一起提交，并在[首页](index.html)和 [README](README.md) 添加入口。[构建脚本](.github/assemble.py)会核对每个项目的文件，遇到缺失或多余的文件时停止发布。
3. **配置源仓库工作流。** 指定发布分支、构建命令、检查项目和目标路径。检查通过后，用专用的发布凭据只同步该目录到 `CochraneK/cochranek.github.io` 的 `main`。检查失败或成品无变化时不提交。拉取请求只运行检查。避免把源仓库整个复制过来。
4. **验证再交付。** 核对源仓库运行结果、展示仓库改动范围和本站部署记录。用未登录的浏览器检查旧网址、深层链接、图片和下载。把实际分支、目录、网址和验证方法填进源仓库 README。

各国近现代史共用 `history-country/`。新卷按 `history-country/<两位小写国家代码>/` 发布，每卷有独立的 `index.html`、素材和下载件。配置该卷的源端发布流程后，本站会自动汇总国家目录。越南卷继续保留原有阅读路径。

药枢、CRIS 和滴球共用[成品同步工作流](.github/workflows/sync-project.yml)。在各自的源仓库中先验证并上传名为 `public-site` 的构建产物，再调用此工作流。调用方与目标目录一一对应。新增项目时同步更新允许调用的仓库和目录映射，并在源仓库引用已核对的工作流提交。各源仓库独立保管发布凭据，选用 `SHOWCASE_DEPLOY_KEY` 或仅限本仓库内容读写的 `SHOWCASE_TOKEN`。两者都可写入整个展示仓库，目录约束由工作流执行。

滴球只允许从源仓库 `main` 推送或手动重跑。同步前，[校验程序](.github/stage_drop.py)会同时检查新旧清单，拒绝额外文件、符号链接和邀请凭据。需要增减公开文件时，先在两仓审查清单并更新基准目录。成品变化时会试构建整个项目集并逐个核对玩家文件，成功后才提交 `drop-universe/`。管理员目录 `diqiu-admin/` 不在同步范围内。

## 可复制到源仓库的 README

完成自动发布配置后，用本项目实际值替换以下花括号字段。只有外链的项目只需注明网址和原站的维护方式。

```markdown
## 在线访问与自动发布

[打开作品]({公开网址}) · [项目集](https://cochranek.github.io/) · [已发布文件](https://github.com/CochraneK/cochranek.github.io/tree/main/{目标目录}/)

请在本仓库修改源码和内容。完成修改后，推送或合并到 `{发布分支}`。
[本项目工作流]({源仓库工作流网址}) 通过检查后，将 `{构建输出目录}` 中允许公开的成品自动同步到
`CochraneK/cochranek.github.io` 的 `main` 分支，范围仅限 `{目标目录}/`。
请勿直接修改展示仓库中的成品。成品无变化时跳过提交。

有更新时，查看[项目集部署记录](https://github.com/CochraneK/cochranek.github.io/actions/workflows/pages.yml)，
再用未登录的浏览器打开作品，核对 {关键页面和下载件}。
```

## 更新后没有看到变化

先看源仓库工作流是否运行并通过。若成品没有变化，展示仓库不会收到新的提交。若已有成品提交，核对该提交对应的[本站部署记录](https://github.com/CochraneK/cochranek.github.io/actions/workflows/pages.yml)。内容需要修正或回退时，在源仓库处理后重新发布。
