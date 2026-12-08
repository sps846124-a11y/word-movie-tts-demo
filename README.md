# Word → Scene · 单词电影台词配音

一个纯静态的 TTS 演示：把 3 个单词（**dream / light / night**）分别写成 5 种电影风格（noir / rom-com / sci-fi / thriller / period）的台词，用不同角色的声音和情绪演绎，前端以"剧本放映"的方式播放。

## 在线预览

打开 `index.html` 即可（也可启用 GitHub Pages 后直接访问仓库页面）。

## 内容

- `index.html` — 演示页面（配合 `lines.js` 展示台词并播放音频）
- `lines.source.json` — 原始台词数据（词 / 风格 / 角色 / 情绪）
- `config.json` — 语音映射与情绪 prosody 参数
- `build_demo.py` — 构建脚本：用 [edge-tts](https://github.com/rany2/edge-tts) 合成语音、ffmpeg 拼接
- `dream/ light/ night/` — 每个词的整段循环音频及分句音频
- `render_gui.py` / `start_gui.bat` — 本地 GUI 渲染入口
- `gui-preview.png` — 界面预览图

## 重新生成语音

需要 Python 3、`edge-tts`、`ffmpeg`：

```bash
pip install edge-tts
python build_demo.py
```

语音通过 Edge TTS 合成；Edge TTS 不提供原生 emotion 参数，情绪由 `config.json` 中的 prosody 映射（rate / pitch）实现。
