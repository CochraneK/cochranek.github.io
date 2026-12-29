# CochraneK · 项目集

[打开项目集](https://cochranek.github.io/) · [滴球](https://cochranek.github.io/drop-universe/) · [各国近现代史](https://cochranek.github.io/history-country/countries/) · [药枢](https://cochranek.github.io/neuropharm/) · [CRIS](https://cochranek.github.io/cris/) · [微信读书](https://cochranek.github.io/we-read/)

[![各国近现代史、药枢、性别角色探索和微信读书](covers/projects.jpg)](https://cochranek.github.io/)

在[项目集](https://cochranek.github.io/)点封面进入作品，点右上角的「预览」查看真实界面。可用左右方向键或在手机上横滑切换截图。

## 各国近现代史

《越南近现代史》收录 11 章、468 条原文。可以从 1954 年的奠边府读起，也可以[返回序章](https://cochranek.github.io/history-country/#view=read&id=e6819097dbe3e4)。

[连续年表](https://cochranek.github.io/history-country/#view=timeline) · [地图探索](https://cochranek.github.io/history-country/#view=map) · [离线阅读器](https://cochranek.github.io/history-country/downloads/vietnam.html) · [年表 PDF](https://cochranek.github.io/history-country/downloads/timeline.pdf)

## 更多作品

- [滴球 · DIQIU](https://cochranek.github.io/drop-universe/) 从极光、森林到珊瑚海和星云，在浏览器里探索 42 个地点。[邀请海报](https://cochranek.github.io/drop-universe/share.html) · [四境对照](https://cochranek.github.io/drop-universe/realms.html)
- [药枢 · NeuroPharm](https://cochranek.github.io/neuropharm/)提供精神药理学习卡片与情境练习。也可下载 [Android 调试版 APK](https://cochranek.github.io/neuropharm/downloads/app-debug.apk)。仅供学习。
- [CRIS · 性别角色探索](https://cochranek.github.io/cris/)用 50 道题和四象限图呈现自我描述，供个人探索。
- [微信读书档案](https://cochranek.github.io/we-read/)记录我的阅读节律、书架与兴趣变化，由原站独立发布。

## 作品怎样更新

《滴球》单独维护[玩家成品目录](drop-universe/)，由本站统一发布。更新时核对清单、试玩入口、四境预览及公开海报。开发资料与私人邀请请另行保管。下表列出已接入跨仓库自动同步的作品。

**在作品的源仓库完成修改。** 已接入自动发布的项目，在修改推送或合并到指定分支并通过检查后，会把可公开的成品同步到本仓库的专属目录。本站收到更新后由 [GitHub Actions](https://github.com/CochraneK/cochranek.github.io/actions/workflows/pages.yml) 从 `main` 构建并发布。

| 已接入作品 | 源仓库的发布分支 | 本仓库的同步目录 | 对外分享 |
| --- | --- | --- | --- |
| 各国近现代史 · 越南卷 | `master` | [`history-country/vn/`](history-country/vn/) | [越南卷](https://cochranek.github.io/history-country/vn/) · [国家目录](https://cochranek.github.io/history-country/countries/) |
| 药枢 | `main` | [`neuropharm/`](neuropharm/) | [学习网页版](https://cochranek.github.io/neuropharm/) |
| CRIS | `main` | [`cris/`](cris/) | [性别角色探索测验](https://cochranek.github.io/cris/) |

成品没有变化时，工作流会跳过提交。请在源仓库修正内容，直接编辑同步目录的改动可能在下次发布时被覆盖。项目集首页、封面和公共导航在这里维护。微信读书只收录链接，无需复制网页或数据。

滴球封面采用游戏实拍，另外四幅封面由 AI 生成。界面预览是公开页面的静态截图，数据以各项目当前页面为准。页面大改版时，请更新 [`covers/screens/`](covers/screens/) 中对应的截图。切勿使用登录信息、真实测验答卷或个人令牌。分享图 [`covers/projects.jpg`](covers/projects.jpg) 用于本页和社交平台。

## 分享和引用

其他仓库的 README、二维码和书签都可以继续使用原有的公开网址。分享作品时链接到具体网页，查看发布文件时再使用上表中的仓库目录。

各国近现代史按两位小写国家代码分卷。本站根据每卷的首页标题生成国家目录。[原有阅读入口](https://cochranek.github.io/history-country/)继续打开越南卷，章节、年表、地图和下载链接保持可用。更早的 `/history-country-pages/` 也保留跳转。

新增作品时，请参阅[接入步骤和源仓库 README 模板](PUBLISHING.md)。
