# 卡片模板库 - 小红书竖版教程卡片

## 目录

1. [基础 HTML 结构](#基础-html-结构)
2. [封面卡片模板](#封面卡片模板)
3. [内容卡片模板](#内容卡片模板)
4. [列表卡片模板](#列表卡片模板)
5. [对比卡片模板](#对比卡片模板)
6. [结尾卡片模板](#结尾卡片模板)

---

## 基础 HTML 结构

所有卡片共用的基础结构：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>卡片标题</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    
    body {
      width: 1080px;
      height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
      background: #FFFFFF;
      color: #1A1A2E;
    }
    
    .card {
      width: 100%;
      height: 100%;
      padding: 60px;
      display: flex;
      flex-direction: column;
    }
    
    /* 在此添加具体卡片样式 */
  </style>
</head>
<body>
  <div class="card">
    <!-- 卡片内容 -->
  </div>
</body>
</html>
```

---

## 封面卡片模板

### 模板 A: 双品牌布局（极简白）

> 浅灰背景、双品牌布局（左上+右上）、上下分区、留白 40-50%

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>封面</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      width: 1080px;
      height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #F5F5F7;  /* 浅灰背景 */
      overflow: hidden;
    }
    
    .card {
      width: 100%;
      height: 100%;
      padding: 60px;
      display: flex;
      flex-direction: column;
      position: relative;
    }
    
    /* 双品牌布局 - 左上角主品牌 */
    .brand-left {
      position: absolute;
      top: 60px;
      left: 60px;
      display: flex;
      align-items: center;
      gap: 12px;
    }
    
    .brand-left .logo {
      width: 48px;
      height: 48px;
    }
    
    .brand-left .name {
      font-size: 28px;
      font-weight: 500;
      color: #333;
    }
    
    /* 双品牌布局 - 右上角辅助品牌 */
    .brand-right {
      position: absolute;
      top: 60px;
      right: 60px;
    }
    
    .brand-right .icon {
      width: 56px;
      height: 56px;
    }
    
    /* 标题区 - 上半部 */
    .title-area {
      margin-top: 140px;
      margin-bottom: 40px;
    }
    
    .main-title {
      font-size: 88px;
      font-weight: 900;
      line-height: 1.2;
      color: #1A1A2E;
      letter-spacing: -2px;
      margin-bottom: 16px;
    }
    
    /* 彩色强调关键词 */
    .highlight {
      color: #2979FF;
    }
    
    .sub-title {
      font-size: 36px;
      color: #666666;
      font-weight: 400;
    }
    
    /* 截图区 - 下半部 */
    .visual-container {
      flex: 1;
      width: 100%;
      background: #FFFFFF;
      border-radius: 24px;
      overflow: hidden;
      box-shadow: 0 12px 40px rgba(0, 0, 0, 0.08);
      display: flex;
      justify-content: center;
      align-items: center;
    }
    
    .screenshot {
      width: 100%;
      height: auto;
      object-fit: contain;
    }
  </style>
</head>
<body>
  <div class="card">
    <!-- 左上角 - 主品牌 -->
    <div class="brand-left">
      <svg class="logo" viewBox="0 0 100 100" fill="none">
        <defs>
          <linearGradient id="gemGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:#9B7EDE"/>
            <stop offset="100%" style="stop-color:#7C4DFF"/>
          </linearGradient>
        </defs>
        <polygon points="50,5 85,35 70,95 30,95 15,35" fill="url(#gemGrad)"/>
        <polygon points="50,5 85,35 50,50" fill="#B39DDB"/>
        <polygon points="50,5 15,35 50,50" fill="#D1C4E9"/>
        <polygon points="15,35 30,95 50,50" fill="#7C4DFF"/>
        <polygon points="85,35 70,95 50,50" fill="#5E35B1"/>
        <polygon points="30,95 70,95 50,50" fill="#4527A0"/>
      </svg>
      <span class="name">Obsidian</span>
    </div>

    <!-- 右上角 - 辅助品牌/工具 Icon -->
    <div class="brand-right">
      <!-- 替换为对应的辅助品牌 Icon，如 Gemini、飞书等 -->
      <img class="icon" src="../user_assets/brand-icon.png" alt="Brand Icon">
    </div>

    <!-- 标题区 -->
    <div class="title-area">
      <h1 class="main-title">用Skill自建订阅<br><span class="highlight">自动推送到飞书</span></h1>
      <p class="sub-title">再也不用手动刷信息流</p>
    </div>

    <!-- 截图区 - 使用用户提供的真实截图 -->
    <div class="visual-container">
      <img class="screenshot" src="../user_assets/screenshot.png" alt="Screenshot">
    </div>
  </div>
</body>
</html>
```

### 模板 V: 视频封面模式 (Video Cover - Relakkes Style - White Tech/Light)

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { width: 1080px; height: 1440px; background: #F8F9FA; overflow: hidden; font-family: sans-serif; }
    .card { width: 100%; height: 100%; position: relative; display: flex; flex-direction: column; }
    
    /* 左上角胶囊图标组 - 高端质感 (适配白底) */
    .icon-capsule { position: absolute; top: 60px; left: 50px; display: flex; align-items: center; background: rgba(255, 255, 255, 0.9); border: 2px solid rgba(0, 0, 0, 0.05); border-radius: 60px; padding: 12px 24px; z-index: 100; box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); }
    .icon-obs { height: 64px; width: 64px; border-radius: 16px; object-fit: cover; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
    .icon-divider { width: 1.5px; height: 36px; background: linear-gradient(to bottom, rgba(0,0,0,0), rgba(0,0,0,0.1), rgba(0,0,0,0)); margin: 0 24px; }
    .icon-gemini { height: 64px; width: 64px; border-radius: 16px; object-fit: cover; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
    
    /* 标题区 */
    .title-area { padding-top: 180px; padding-left: 50px; padding-right: 50px; padding-bottom: 40px; text-align: left; }
    .main-title { font-size: 110px; font-weight: 900; line-height: 1.1; color: #111827; letter-spacing: -2px; margin-bottom: 20px; }
    .main-title span { color: #2979FF; }
    
    /* 录屏截图区 - 原比例铺满底部且右下对齐露出头像 */
    .screen-area { flex: 1; padding: 0 40px 0 40px; position: relative; }
    .screen-wrapper { width: 100%; height: 100%; background: #FFFFFF; border-radius: 30px 30px 0 0; overflow: hidden; border: 2px solid rgba(0,0,0,0.05); border-bottom: none; box-shadow: 0 20px 60px rgba(0,0,0,0.1); }
    .screenshot { width: 100%; height: 100%; object-fit: cover; object-position: right bottom; }
    
    /* 底部品牌水印 */
    .footer { position: absolute; bottom: 30px; left: 50px; font-size: 28px; color: rgba(0,0,0,0.4); font-weight: 500; letter-spacing: 2px; z-index: 10; }
  </style>
</head>
<body>
  <div class="card">
    <div class="icon-capsule">
      <!-- 替换为你的两款互联产品图标 -->
      <img src="icon-1.png" class="icon-obs">
      <div class="icon-divider"></div>
      <img src="icon-2.png" class="icon-gemini">
    </div>
    <div class="title-area">
      <h1 class="main-title">标题最多两行<br>包含<span>科技蓝</span>强调</h1>
    </div>
    <div class="screen-area">
      <div class="screen-wrapper">
        <img src="screenshot_with_avatar_.png" class="screenshot">
      </div>
    </div>
    <div class="footer">@品牌水印文案</div>
  </div>
</body>
</html>
```


### 模板 B: 左对齐标题 + 装饰

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>封面</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      width: 1080px;
      height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #FFFFFF;
    }
    
    .card {
      width: 100%;
      height: 100%;
      padding: 80px;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }
    
    .decorator {
      width: 80px;
      height: 8px;
      background: linear-gradient(90deg, #2979FF, #7C4DFF);
      border-radius: 4px;
      margin-bottom: 40px;
    }
    
    .title {
      font-size: 64px;
      font-weight: 700;
      line-height: 1.4;
      margin-bottom: 32px;
    }
    
    .subtitle {
      font-size: 28px;
      color: #888888;
      margin-bottom: 48px;
    }
    
    .tags {
      display: flex;
      gap: 16px;
    }
    
    .tag {
      padding: 12px 24px;
      background: #F5F5F5;
      color: #666666;
      font-size: 22px;
      border-radius: 24px;
    }
  </style>
</head>
<body>
  <div class="card">
    <div class="decorator"></div>
    <h1 class="title">
      AI 工具推荐<br>
      5 个神器让工作更轻松
    </h1>
    <p class="subtitle">亲测好用，强烈推荐收藏 ⭐</p>
    <div class="tags">
      <span class="tag">#效率提升</span>
      <span class="tag">#AI工具</span>
      <span class="tag">#职场必备</span>
    </div>
  </div>
</body>
</html>
```

---

## 内容卡片模板

### 模板 A: 编号要点列表

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>内容卡片</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      width: 1080px;
      height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #FFFFFF;
    }
    
    .card {
      width: 100%;
      height: 100%;
      padding: 60px;
    }
    
    .header {
      display: flex;
      align-items: center;
      gap: 20px;
      margin-bottom: 48px;
      padding-bottom: 32px;
      border-bottom: 2px solid #EEEEEE;
    }
    
    .page-num {
      font-size: 24px;
      color: #2979FF;
      font-weight: 600;
    }
    
    .section-title {
      font-size: 42px;
      font-weight: 600;
    }
    
    .points {
      display: flex;
      flex-direction: column;
      gap: 32px;
    }
    
    .point {
      display: flex;
      align-items: flex-start;
      gap: 24px;
    }
    
    .point-number {
      width: 56px;
      height: 56px;
      min-width: 56px;
      background: #2979FF;
      color: white;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 28px;
      font-weight: 600;
    }
    
    .point-content {
      flex: 1;
      padding-top: 8px;
    }
    
    .point-title {
      font-size: 32px;
      font-weight: 600;
      margin-bottom: 12px;
    }
    
    .point-desc {
      font-size: 26px;
      color: #666666;
      line-height: 1.6;
    }
  </style>
</head>
<body>
  <div class="card">
    <div class="header">
      <span class="page-num">02</span>
      <h2 class="section-title">核心功能介绍</h2>
    </div>
    
    <div class="points">
      <div class="point">
        <div class="point-number">1</div>
        <div class="point-content">
          <h3 class="point-title">智能分析</h3>
          <p class="point-desc">AI 自动分析内容，提取关键信息，生成结构化摘要</p>
        </div>
      </div>
      
      <div class="point">
        <div class="point-number">2</div>
        <div class="point-content">
          <h3 class="point-title">一键生成</h3>
          <p class="point-desc">输入素材后自动生成专业级别的输出，无需手动排版</p>
        </div>
      </div>
      
      <div class="point">
        <div class="point-number">3</div>
        <div class="point-content">
          <h3 class="point-title">多平台支持</h3>
          <p class="point-desc">适配小红书、微信公众号、抖音等主流平台格式</p>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
```

### 模板 B: 卡片式要点

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>内容卡片</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      width: 1080px;
      height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #F8F9FA;
    }
    
    .card {
      width: 100%;
      height: 100%;
      padding: 60px;
    }
    
    .title {
      font-size: 42px;
      font-weight: 600;
      text-align: center;
      margin-bottom: 48px;
    }
    
    .grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px;
    }
    
    .item {
      background: #FFFFFF;
      border-radius: 16px;
      padding: 32px;
      box-shadow: 0 2px 12px rgba(0,0,0,0.05);
    }
    
    .item-icon {
      font-size: 48px;
      margin-bottom: 20px;
    }
    
    .item-title {
      font-size: 28px;
      font-weight: 600;
      margin-bottom: 12px;
    }
    
    .item-desc {
      font-size: 22px;
      color: #666666;
      line-height: 1.5;
    }
  </style>
</head>
<body>
  <div class="card">
    <h2 class="title">四大核心优势</h2>
    
    <div class="grid">
      <div class="item">
        <div class="item-icon">⚡</div>
        <h3 class="item-title">极速响应</h3>
        <p class="item-desc">毫秒级响应，操作流畅无等待</p>
      </div>
      
      <div class="item">
        <div class="item-icon">🎯</div>
        <h3 class="item-title">精准识别</h3>
        <p class="item-desc">AI 深度理解，准确率超 95%</p>
      </div>
      
      <div class="item">
        <div class="item-icon">🔒</div>
        <h3 class="item-title">安全可靠</h3>
        <p class="item-desc">数据加密传输，隐私有保障</p>
      </div>
      
      <div class="item">
        <div class="item-icon">💡</div>
        <h3 class="item-title">简单易用</h3>
        <p class="item-desc">零学习成本，开箱即用</p>
      </div>
    </div>
  </div>
</body>
</html>
```

---

## 列表卡片模板

### 模板 A: Checklist 风格

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>列表卡片</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      width: 1080px;
      height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #FFFFFF;
    }
    
    .card {
      width: 100%;
      height: 100%;
      padding: 60px;
    }
    
    .title {
      font-size: 48px;
      font-weight: 700;
      margin-bottom: 48px;
    }
    
    .list {
      display: flex;
      flex-direction: column;
      gap: 20px;
    }
    
    .list-item {
      display: flex;
      align-items: center;
      gap: 24px;
      padding: 28px 32px;
      background: #F8F9FA;
      border-radius: 12px;
    }
    
    .checkbox {
      width: 36px;
      height: 36px;
      border-radius: 8px;
      background: #2979FF;
      color: white;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 20px;
    }
    
    .list-text {
      font-size: 30px;
      flex: 1;
    }
    
    .list-tag {
      padding: 8px 16px;
      background: #E3F2FD;
      color: #2979FF;
      font-size: 20px;
      border-radius: 16px;
    }
  </style>
</head>
<body>
  <div class="card">
    <h2 class="title">📋 每日必做清单</h2>
    
    <div class="list">
      <div class="list-item">
        <div class="checkbox">✓</div>
        <span class="list-text">检查今日待办事项</span>
        <span class="list-tag">5 分钟</span>
      </div>
      
      <div class="list-item">
        <div class="checkbox">✓</div>
        <span class="list-text">回复重要消息和邮件</span>
        <span class="list-tag">15 分钟</span>
      </div>
      
      <div class="list-item">
        <div class="checkbox">✓</div>
        <span class="list-text">完成核心工作任务</span>
        <span class="list-tag">2 小时</span>
      </div>
      
      <div class="list-item">
        <div class="checkbox">✓</div>
        <span class="list-text">整理笔记和文档</span>
        <span class="list-tag">20 分钟</span>
      </div>
      
      <div class="list-item">
        <div class="checkbox">✓</div>
        <span class="list-text">复盘今日工作总结</span>
        <span class="list-tag">10 分钟</span>
      </div>
    </div>
  </div>
</body>
</html>
```

---

## 对比卡片模板

### 模板 A: 左右对比

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>对比卡片</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    body {
      width: 1080px;
      height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #FFFFFF;
    }
    
    .card {
      width: 100%;
      height: 100%;
      padding: 60px;
    }
    
    .title {
      font-size: 42px;
      font-weight: 600;
      text-align: center;
      margin-bottom: 48px;
    }
    
    .compare {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 32px;
      height: calc(100% - 120px);
    }
    
    .column {
      padding: 32px;
      border-radius: 16px;
    }
    
    .column.before {
      background: #FFF5F5;
      border: 2px solid #FED7D7;
    }
    
    .column.after {
      background: #F0FFF4;
      border: 2px solid #C6F6D5;
    }
    
    .column-header {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      padding-bottom: 24px;
      margin-bottom: 24px;
      border-bottom: 2px dashed;
    }
    
    .before .column-header {
      border-color: #FC8181;
    }
    
    .after .column-header {
      border-color: #68D391;
    }
    
    .column-title {
      font-size: 32px;
      font-weight: 600;
    }
    
    .before .column-title { color: #E53E3E; }
    .after .column-title { color: #38A169; }
    
    .points {
      display: flex;
      flex-direction: column;
      gap: 20px;
    }
    
    .point {
      font-size: 26px;
      line-height: 1.5;
      display: flex;
      align-items: flex-start;
      gap: 12px;
    }
    
    .point-icon {
      font-size: 24px;
    }
  </style>
</head>
<body>
  <div class="card">
    <h2 class="title">使用前 VS 使用后</h2>
    
    <div class="compare">
      <div class="column before">
        <div class="column-header">
          <span class="point-icon">❌</span>
          <span class="column-title">之前</span>
        </div>
        <div class="points">
          <div class="point">
            <span class="point-icon">😫</span>
            <span>手动整理笔记，耗时 2 小时</span>
          </div>
          <div class="point">
            <span class="point-icon">😵</span>
            <span>信息分散，找资料困难</span>
          </div>
          <div class="point">
            <span class="point-icon">😩</span>
            <span>经常遗忘重要内容</span>
          </div>
        </div>
      </div>
      
      <div class="column after">
        <div class="column-header">
          <span class="point-icon">✅</span>
          <span class="column-title">之后</span>
        </div>
        <div class="points">
          <div class="point">
            <span class="point-icon">🚀</span>
            <span>AI 自动整理，10 分钟搞定</span>
          </div>
          <div class="point">
            <span class="point-icon">📚</span>
            <span>知识体系化，秒速检索</span>
          </div>
          <div class="point">
            <span class="point-icon">🧠</span>
            <span>智能提醒，不再遗忘</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
```

---

## 结尾卡片模板

### 模板 A: 纯问题式 Ending（Apple 风格）

> 居中一个沁人心脾的问题，无 CTA 按钮，无品牌水印，无装饰。

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1080, height=1440">
  <title>结尾</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      width: 1080px; height: 1440px;
      font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
      background: #FFFFFF;
    }
    .card {
      width: 100%; height: 100%;
      padding: 80px;
      display: flex; flex-direction: column;
      justify-content: center;
      align-items: center;
      text-align: center;
    }
    .question {
      font-size: 64px;
      font-weight: 700;
      line-height: 1.5;
      color: #1A1A2E;
      max-width: 800px;
      letter-spacing: -1px;
    }
    .question .hl {
      color: #2979FF;
    }
    .hint {
      margin-top: 80px;
      font-size: 28px;
      color: #CCCCCC;
      letter-spacing: 4px;
    }
  </style>
</head>
<body>
  <div class="card">
    <p class="question">
      你有多久<br>
      没有<span class="hl">安心睡过一觉</span>了
    </p>
  </div>
</body>
</html>
```

---

## 使用说明

1. **选择合适的模板**: 根据内容类型选择封面/内容/列表/对比/结尾模板
2. **替换占位内容**: 修改标题、文字、颜色等
3. **保存为 HTML**: 每张卡片保存为独立的 HTML 文件
4. **Playwright 截图**: 运行截图命令生成 PNG

```bash
# 单张截图
npx playwright screenshot --viewport-size="1080,1440" card.html card.png

# 批量截图
python scripts/screenshot.py ./html_dir ./output_dir
```
