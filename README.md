![呱叽的小池塘 · Guaji，一只站在荷叶上朝你挥手的毛绒小青蛙](docs/pond/pond.png)

<p align="center">
  <strong>离线可玩</strong> · 9 组动作 · 16 个视线方向
</p>

<p align="center">
  <a href="https://github.com/Jay1023CN/guaji/raw/refs/heads/main/downloads/guaji-offline.zip"><img src="docs/pond/play.png" width="42%" alt="下载互动版 ZIP"></a>&nbsp;&nbsp;
  <a href="https://github.com/Jay1023CN/guaji/raw/refs/heads/main/dist/guaji-pet.zip"><img src="docs/pond/pet.png" width="42%" alt="下载桌宠包 ZIP"></a>
</p>

<p align="center">
  <a href="#play">怎么玩</a>　·　<a href="#gallery">看动作</a>　·　<a href="#build">改代码</a>　·　<a href="#license">授权</a>
</p>

<p align="center">鼠标一靠近，毛绒小青蛙就抬眼看你。</p>

**想逗它玩？** [下载互动版](https://github.com/Jay1023CN/guaji/raw/refs/heads/main/downloads/guaji-offline.zip)，解压后用浏览器打开 <code>guaji.html</code>。不用登录，断网也能玩。

**想让它陪你工作？** [下载桌宠包](https://github.com/Jay1023CN/guaji/raw/refs/heads/main/dist/guaji-pet.zip)，在支持 V2 格式的客户端中导入。客户端决定何时播放动作，下面的点按和拖动玩法仅在互动版中提供。

<a id="play"></a>

## 先摸摸头，再戳戳肚子

<p align="center">
  <img src="docs/pond/gaze.gif" width="258" alt="光标绕着呱叽转了一圈，它的眼睛也跟着看向 16 个方向">
  <br>
  <sub>绕着它慢慢画个圈，看它能不能跟上。</sub>
</p>

| 试试看 | 呱叽的反应 |
| --- | --- |
| 点一下头顶 | 歪头，眨眼，挥挥小手 |
| 轻戳肚子 | 蹲低，举起双手，跳！ |
| 快速连点两下 | 捧着脸犯晕，过一会儿又笑了 |
| 按住半秒 | 两只小手攥在胸前，等你再摸一下 |
| 按住左右拖动 | 迈开小短腿跟着跑，松手再蹦一下 |

![互动版实拍，呱叽站在池塘中央，下面有挥手、跳跃、画画和检查四个按钮](docs/pond/app.png)

点 **画画**，看看它的眼睛怎么追着笔尖走。再点 **瞧一瞧**，它就托着下巴检查自己的作品。右上角可以打开声音，默认静音。

<details>
<summary>用键盘玩，或让池塘安静一点</summary>

- 按 <kbd>Tab</kbd> 选中呱叽，按 <kbd>Enter</kbd> 挥手，按 <kbd>←</kbd> <kbd>→</kbd> 移动，按 <kbd>↑</kbd> 起跳。
- 在系统中开启「减少动态效果」后重新打开页面，水波和自动待机动作会停下来，手动互动仍然可用。
- 网页只响应窗口内的指针，不记录鼠标轨迹。声音由浏览器在本地合成。

</details>

<a id="gallery"></a>

## 工作时画画，等你时搓手

<p align="center">
  <img src="docs/preview.gif" width="516" alt="呱叽的九组动作，发呆、打招呼、跳跃、向左跑、等待、向右跑、沮丧、画画和检查">
</p>

一张透明图里藏着 **73 帧动画**。其中 57 帧组成上面的九组动作，另有 16 帧负责转头。还多留了一张平视的脸，供客户端在静止时使用。

<p align="center">
  <a href="docs/contact.png">逐帧看动作</a>　·　<a href="dist/spritesheet.webp">查看原始图集</a>　·　<a href="https://github.com/legeling/awesome-codex-pet/pull/412">社区投稿</a>
</p>

<a id="build"></a>

## 给呱叽换一句台词

打开 [dist/guaji.js](dist/guaji.js)，在 <code>messages</code> 里把「呱，起飞！」改成你想说的话。保存后用浏览器打开 [dist/index.html](dist/index.html)，戳一下肚子就能看到新台词。

<details>
<summary>从源码运行、打包和测试</summary>

```sh
git clone https://github.com/Jay1023CN/guaji.git
cd guaji
```

保留 `dist/` 里的文件在同一个目录，双击 `index.html` 即可运行。也可以把整个 `dist/` 部署到静态网站。

| 想做什么 | 文件或命令 |
| --- | --- |
| 调整池塘配色和布局 | [dist/style.css](dist/style.css) |
| 修改触摸、键盘和视线逻辑 | [dist/guaji.js](dist/guaji.js) |
| 替换动作 | [dist/spritesheet.webp](dist/spritesheet.webp)，8 列 × 11 行，每格 192 × 208 像素 |
| 生成单文件互动版 | `python3 offline.py`，在仓库根目录生成 `guaji.html` |
| 检查互动逻辑 | `node test.cjs`，模拟视线、点按、拖动、边界和中断 |
| 重建本页插图 | 先生成离线版，再按 [tools/pond.py](tools/pond.py) 文件开头的说明运行脚本 |

打包网页时会嵌入现有的桌宠 ZIP。换了角色图集后，记得同时更新桌宠包里的图集和许可文件。

</details>

<a id="license"></a>

## 带走呱叽之前

**互动代码**按 [MIT](LICENSE) 开源，可以修改和商用。**呱叽的形象、动画、预览图和桌宠包**[仅限非商业使用](ASSETS-LICENSE.md)。如果要把代码用在商业项目里，请换成你有权商用的素材。

<p align="center">
  <sub>Jay1023CN　·　<a href="https://github.com/Jay1023CN/guaji/releases">版本记录</a>　·　<a href="https://github.com/Jay1023CN/guaji/issues">建议新动作</a></sub>
</p>
