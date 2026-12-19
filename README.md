# 呱叽的小池塘 · Guaji

[下载互动版 ZIP](https://github.com/Jay1023CN/guaji/raw/refs/heads/main/downloads/guaji-offline.zip) · [下载桌宠包](https://github.com/Jay1023CN/guaji/raw/refs/heads/main/dist/guaji-pet.zip) · [社区投稿](https://github.com/legeling/awesome-codex-pet/pull/412)

下载互动版并解压后，用浏览器打开 guaji.html 就能和呱叽玩。想把它装进支持 V2 格式的桌宠客户端，请下载桌宠包。

## 从源码运行

打开 dist/index.html 即可离线运行，无需账号或服务器。保留 dist 内的文件在同一目录。将 dist 整个目录交给静态网页托管服务即可部署。

![呱叽的九组动作](docs/preview.gif)

[查看全部动作](docs/contact.png)

## 使用许可

互动代码按 [MIT](LICENSE) 开源。呱叽形象、动画、预览图和桌宠包[仅限非商业使用](ASSETS-LICENSE.md)。商用代码时请替换这些素材。

## 玩法

- 鼠标靠近，呱叽会朝 16 个方向转头。
- 轻点头部挥手，轻点肚子起跳。连点两下它会有点晕。
- 按住半秒会撒娇。向左右拖动会跑，松手后跳一下。
- 用下方按钮让它画画或仔细检查。声音默认关闭，打开后由浏览器现场合成。
- 用 Tab 选中呱叽，回车挥手，左右键移动，上键跳跃。
- 页面只接收自己窗口内的指针事件，不记录鼠标轨迹。系统开启减少动态效果时会关闭水波和自动动作。

## 两种版本

互动规则在 dist/guaji.js。网页使用 8 列 11 行的透明 WebP 动画，单帧为 192 × 208。dist/guaji-pet.zip 包含 pet.json、spritesheet.webp 和素材许可，适合使用该格式的 V2 桌宠客户端。客户端根据自身规则触发动作，安装包不加载网页脚本。

## 打包离线版

在仓库目录运行 `python3 offline.py`，用浏览器打开生成的 guaji.html 即可。分享离线版时请一并保留许可文件。

## 测试

用 Node.js 运行 `node test.cjs`。通过模拟指针事件检查视线方向、短按、长按、连点、拖动、边界和操作中断。
