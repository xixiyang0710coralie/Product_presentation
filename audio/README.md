# TTS 音色音频文件使用说明

## 如何获取音频文件？

### 方法一：从腾讯云控制台下载（推荐）

1. 访问腾讯云 TTS 控制台：
   https://console.cloud.tencent.com/tts/complexaudio

2. 在「音色试听」区域，选择对应音色（如 WeWinny、智斌 等）

3. 点击「播放」按钮试听，确认音色正确

4. 使用浏览器开发者工具（F12 → Network → Media）捕获音频 URL，或用录音方式保存

5. 将下载的 .mp3 文件重命名为以下对应文件名，放入本文件夹：

---

## 文件名对照表

### 外语类音色（英语）

| 音色名称 | 文件名 | 说明 |
|---------|--------|------|
| WeWinny | `WeWinny.mp3` | 专业女声，英文 |
| WeJames | `WeJames.mp3` | 磁性男声，英文 |
| WeJack | `WeJack.mp3` | 美式英语，英文 |

### 教育类音色（中文）

| 音色名称 | 文件名 | 说明 |
|---------|--------|------|
| 智斌 | `ZhiBin.mp3` | 男声，大模型 |
| 智菊 | `ZhiJu.mp3` | 女声，大模型 |
| 智宇 | `ZhiYu.mp3` | 男声，大模型 |
| 爱小伊 | `AiXiaoYi.mp3` | 女声，大模型 |
| 智燕 | `ZhiYan.mp3` | 女声，精品 |
| 智辉 | `ZhiHui.mp3` | 男声，精品 |

---

## 方法二：用 TTS API 自行合成（适合有开发能力）

```bash
# 使用腾讯云 SDK 调用 TTS API，合成示例文本
# 示例文本建议：
#   中文：「你好，我是你的AI学习助手，有什么可以帮你的吗？」
#   英文：「Hello, this is your AI learning assistant. How can I help you today?」

# 安装 SDK
pip install tencentcloud-sdk-python

# 运行合成脚本（需要你的 SecretId / SecretKey）
python tts_synthesize.py
```

示例代码 `tts_synthesize.py` 可参考腾讯云官方文档：
https://cloud.tencent.com/document/product/1073/92668

---

## 文件放置后效果

将音频文件放入本文件夹后，打开 `腾讯云教育产品卡片.html`：

- ✅ 音频可播放 → 状态显示「已加载，点击播放」（绿色）
- ⚠️ 音频未找到 → 状态显示「音频文件未加载」（黄色）

---

## 常见问题

**Q：我没有腾讯云账号，能试用吗？**
A：可以，腾讯云 TTS 提供免费试用额度，注册即可领取。

**Q：音频文件可以用自己的录音吗？**
A：可以，只要文件名对应，内容任意 mp3 文件均可。

**Q：支持哪些音频格式？**
A：推荐 .mp3，也支持 .wav / .ogg（修改 HTML 中 audio 标签的 src 后缀即可）。
