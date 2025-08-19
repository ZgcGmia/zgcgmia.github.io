# 联系页面设计建议 - 基于北京中关村学院分析

## 当前ZGC-AGI网站联系页面可以改进的方面

### 1. 联系表单优化

#### 北京中关村学院的做法：
- 简洁的4字段表单：姓名*、电话*、邮箱*、留言
- 清晰的必填字段标记 (*)
- 单一提交按钮

#### 建议应用到ZGC-AGI：
```html
<!-- 建议的联系表单结构 -->
<form class="contact-form">
  <div class="form-group">
    <label for="name">姓名 *</label>
    <input type="text" id="name" name="name" required>
  </div>
  
  <div class="form-group">
    <label for="email">邮箱 *</label>
    <input type="email" id="email" name="email" required>
  </div>
  
  <div class="form-group">
    <label for="phone">电话</label>
    <input type="tel" id="phone" name="phone">
  </div>
  
  <div class="form-group">
    <label for="message">留言 *</label>
    <textarea id="message" name="message" rows="5" required></textarea>
  </div>
  
  <button type="submit" class="submit-btn">发送消息</button>
</form>
```

### 2. 联系信息展示优化

#### 北京中关村学院的优点：
- 工作时间明确标注
- 多种联系方式并列展示
- 每种联系方式都有对应的行动按钮

#### 建议的联系信息布局：
```html
<div class="contact-info-grid">
  <div class="contact-item">
    <h3>📧 邮箱</h3>
    <p>contact@zgc-agi.com</p>
    <a href="mailto:contact@zgc-agi.com" class="action-btn">发送邮件</a>
  </div>
  
  <div class="contact-item">
    <h3>📍 地址</h3>
    <p>中国科学技术大学<br>安徽省合肥市</p>
    <a href="#" class="action-btn">查看地图</a>
  </div>
  
  <div class="contact-item">
    <h3>🕒 工作时间</h3>
    <p>周一至周五<br>9:00-17:00</p>
  </div>
</div>
```

### 3. 社交媒体整合

#### 北京中关村学院的做法：
- 微信、领英、知乎、小红书全覆盖
- 图标 + 链接的组合
- 在页面中部和底部都有展示

#### 建议的社交媒体区域：
```html
<div class="social-media-section">
  <h3>关注我们</h3>
  <div class="social-links">
    <a href="#" class="social-link">
      <img src="/icons/wechat.svg" alt="微信">
      <span>微信</span>
    </a>
    <a href="#" class="social-link">
      <img src="/icons/github.svg" alt="GitHub">
      <span>GitHub</span>
    </a>
    <a href="#" class="social-link">
      <img src="/icons/linkedin.svg" alt="LinkedIn">
      <span>LinkedIn</span>
    </a>
    <a href="#" class="social-link">
      <img src="/icons/zhihu.svg" alt="知乎">
      <span>知乎</span>
    </a>
  </div>
</div>
```

### 4. 页面布局结构建议

#### 推荐的页面结构：
```html
<div class="contact-page">
  <!-- 页面标题区域 -->
  <section class="page-header">
    <h1>联系我们</h1>
    <p>我们很乐意听到您的声音</p>
  </section>
  
  <!-- 主要内容区域 -->
  <section class="contact-main">
    <div class="container">
      <div class="row">
        <!-- 左侧：联系表单 -->
        <div class="col-md-8">
          <div class="contact-form-wrapper">
            <h2>发送消息</h2>
            <!-- 联系表单 -->
          </div>
        </div>
        
        <!-- 右侧：联系信息 -->
        <div class="col-md-4">
          <div class="contact-info-wrapper">
            <h2>联系信息</h2>
            <!-- 联系信息网格 -->
            <!-- 社交媒体链接 -->
          </div>
        </div>
      </div>
    </div>
  </section>
  
  <!-- 可选：地图区域 -->
  <section class="map-section">
    <!-- 嵌入地图 -->
  </section>
</div>
```

### 5. CSS样式建议

#### 关键样式类：
```css
.contact-form {
  background: #f8f9fa;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.contact-info-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
}

.contact-item {
  padding: 1.5rem;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

.social-links {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.social-link {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1rem;
  background: #f8f9fa;
  border-radius: 6px;
  text-decoration: none;
  transition: background-color 0.3s;
}

.social-link:hover {
  background: #e9ecef;
}
```

### 6. 实施优先级

#### 高优先级 (立即实施)：
1. 优化联系表单的字段和布局
2. 添加清晰的联系信息展示
3. 改进页面的视觉层次

#### 中优先级 (后续实施)：
1. 添加社交媒体链接
2. 集成地图功能
3. 添加工作时间信息

#### 低优先级 (可选)：
1. 多语言支持
2. 表单提交后的确认页面
3. 联系方式的图标优化

这个分析为你们的联系页面改进提供了具体的方向和实施建议。
