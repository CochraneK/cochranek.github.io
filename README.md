# CochraneK · 项目集

[![各国近现代史、药枢、CRIS、微信读书、Book-Meal、SecondMe、Yi-Hot、声控头像和滴球](covers/projects.jpg)](https://cochranek.github.io/)

[打开项目集](https://cochranek.github.io/)。点封面进入作品，点「预览」先看界面或文档。用左右方向键或在手机上横滑切换截图。

## 各国近现代史

《越南近现代史》收录 11 章、468 条原文。可以从 [1954 年的奠边府](https://cochranek.github.io/history-country/#view=map&place=奠边府)读起，也可以[返回序章](https://cochranek.github.io/history-country/#view=read&id=e6819097dbe3e4)。

[国家目录](https://cochranek.github.io/history-country/countries/) · [连续年表](https://cochranek.github.io/history-country/#view=timeline) · [地图探索](https://cochranek.github.io/history-country/#view=map) · [离线阅读器](https://cochranek.github.io/history-country/downloads/vietnam.html) · [年表 PDF](https://cochranek.github.io/history-country/downloads/timeline.pdf)

## 更多作品

| 作品 | 从这里开始 |
| --- | --- |
| [药枢 · NeuroPharm](https://cochranek.github.io/neuropharm/) | 用闪卡复习精神药理，再做几道情境题。可下载 [Android 调试版 APK](https://cochranek.github.io/neuropharm/downloads/app-debug.apk)，仅供学习。 |
| [性别角色探索 · CRIS](https://cochranek.github.io/cris/) | 回答 50 道题，看看自己的果断与共情落在四象限图的哪里。 |
| [微信读书档案](https://cochranek.github.io/we-read/) | 翻翻我的书架、阅读日历和阅读时钟。 |
| [拆书知识库 · Book-Meal](https://cochranek.github.io/book-meal/) | 选一本书，查人物、地点和事件。可以先看[《明朝那些事儿》的人物图谱](https://cochranek.github.io/book-meal/ming/index.html#view=visuals)。 |
| [SecondMe Framework](https://github.com/CochraneK/Secondme-Framework#60-秒开始) | 阅读入门指南，带着一件近期小事试试[自然对话提示词](https://github.com/CochraneK/Secondme-Framework/blob/main/prompts/secondme-lite.md)。 |
| [Yi-Hot · 公益动态](https://49.233.72.222/yihot/) | 按主题或地区筛选公益资讯，也可以直接阅读[儿童公益周报](https://49.233.72.222/yihot/weekly)。 |
| [声控头像 · Voicemod Portrait](https://cochranek.github.io/Voicemod_Portrait/) | 换上自己的头像，开启麦克风后让头像随音量变化。项目集里的静态预览无需麦克风权限。 |
| [滴球 · DIQIU](https://cochranek.github.io/drop-universe/) | 从极光、森林到珊瑚海和星云，在浏览器里探索 42 个地点。[邀请海报](https://cochranek.github.io/drop-universe/share.html) · [四境对照](https://cochranek.github.io/drop-universe/realms.html) |

## 作品怎样更新

《滴球》从源仓库的 `main` 构建，本站只接收通过[文件检查](.github/stage_drop.py)的[玩家成品](drop-universe/)。跨仓库写入需由源仓库授权。两次成品相同会跳过提交。[管理邀请卡](https://cochranek.github.io/diqiu-admin/)单独发布。这里只存放管理页面与加密文件，请勿提交管理码、个人链接、原始邀请图或名册。

下表列出已接入跨仓库自动同步的作品。

**在作品的源仓库完成修改。** 已接入自动发布的项目，在修改推送或合并到指定分支并通过检查后，会把可公开的成品同步到本仓库的专属目录。本站收到更新后由 [GitHub Actions](https://github.com/CochraneK/cochranek.github.io/actions/workflows/pages.yml) 从 `main` 构建并发布。

| 已接入作品 | 源仓库的发布分支 | 本仓库的同步目录 | 对外分享 |
| --- | --- | --- | --- |
| 各国近现代史 · 越南卷 | `master` | [`history-country/vn/`](history-country/vn/) | [越南卷](https://cochranek.github.io/history-country/vn/) · [国家目录](https://cochranek.github.io/history-country/countries/) |
| 药枢 | `main` | [`neuropharm/`](neuropharm/) | [学习网页版](https://cochranek.github.io/neuropharm/) |
| CRIS | `main` | [`cris/`](cris/) | [性别角色探索测验](https://cochranek.github.io/cris/) |

成品没有变化时，工作流会跳过提交。请在源仓库修正内容，直接编辑同步目录的改动可能在下次发布时被覆盖。

项目集单独维护首页、导航和封面。微信读书、Book-Meal、SecondMe、Yi-Hot 和 Voicemod Portrait 通过链接进入原站或公开文档。内容更新由各项目自行发布，只有网址、说明或预览变化时才需要修改本仓库。

滴球封面采用游戏实拍，其余封面由 AI 生成。[网页与文档预览](covers/screens/)以及[滴球四境预览](drop-universe/guide/)都来自公开页面，内容以原站为准。声控头像使用本次为封面生成的角色演示自定义上传。更新预览时请使用未登录的浏览器，避开个人令牌、真实答卷和未经许可的人像。[分享图](covers/projects.jpg)同时用于本页和社交平台。

## 分享和引用

其他仓库的 README、二维码和书签都可以继续使用原有的公开网址。分享作品时链接到具体网页，查看发布文件时再使用上表中的仓库目录。

各国近现代史按两位小写国家代码分卷。本站根据每卷的首页标题生成国家目录。[原有阅读入口](https://cochranek.github.io/history-country/)继续打开越南卷，章节、年表、地图和下载链接保持可用。更早的 `/history-country-pages/` 也保留跳转。

新增作品时，请参阅[接入步骤和源仓库 README 模板](PUBLISHING.md)。
