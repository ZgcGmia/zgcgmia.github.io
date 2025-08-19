# Publications页面点击控制说明

## 功能说明

本功能允许您控制Publications页面中论文标题是否可以点击跳转到详细页面。

## 配置方法

在 `config/_default/params.yaml` 文件中，找到 `publications` 部分：

```yaml
publications:
  date_format: January 2006
  citation_style: apa
  # Control whether publication titles are clickable (true/false)
  enable_title_links: false
  # Control whether to show PDF and other attachment buttons (true/false)
  show_attachment_buttons: false
```

## 参数说明

- `enable_title_links: true` - 论文标题可以点击，会跳转到详细页面（默认行为）
- `enable_title_links: false` - 论文标题不可点击，只显示为普通文本
- `show_attachment_buttons: true` - 显示PDF下载按钮和其他附件链接
- `show_attachment_buttons: false` - 隐藏所有PDF按钮和附件链接

## 当前设置

当前设置为 `enable_title_links: false` 和 `show_attachment_buttons: false`，这意味着：

✅ **论文标题不可点击** - 用户点击标题不会跳转到详细页面
✅ **PDF按钮已隐藏** - 所有PDF下载按钮和附件链接都不显示
✅ **搜索和筛选器已移除** - 页面顶部的搜索框、Type和Date筛选器已完全移除
✅ **极简列表显示** - 只显示论文的核心信息（作者、标题、期刊、年份）

## 如何修改

### 启用点击跳转和PDF按钮
如果您想让论文标题可以点击跳转，并显示PDF按钮：

```yaml
publications:
  enable_title_links: true
  show_attachment_buttons: true
```

### 只启用PDF按钮（保持标题不可点击）
如果您想显示PDF按钮但保持标题不可点击：

```yaml
publications:
  enable_title_links: false
  show_attachment_buttons: true
```

### 完全简洁模式（当前设置）
如果您想要最简洁的显示，禁用所有交互元素：

```yaml
publications:
  enable_title_links: false
  show_attachment_buttons: false
```

## 样式说明

- 不可点击的标题使用深灰色 (#333) 显示
- **极简列表设计** - 移除了所有悬停效果，避免鼠标抖动
- **移除图标** - 去掉了论文条目前的文件图标，使列表更简洁
- **移除搜索和筛选** - 完全移除了页面顶部的搜索框和Type/Date筛选器
- **优化间距** - 调整了条目间距，提供更好的阅读体验
- 保持了与原始设计一致的字体大小和行高

## 技术实现

1. **配置文件**: `config/_default/params.yaml` - 添加了控制参数
2. **模板文件**: `layouts/partials/li_citation.html` - 自定义模板覆盖默认行为
3. **页面模板**: `themes/wowchemy/layouts/section/publication.html` - 移除搜索和筛选功能
4. **样式文件**: `assets/scss/template.scss` - 添加了相应的CSS样式

## 注意事项

- 修改配置后需要重新构建网站才能生效
- 此设置只影响Publications列表页面，不影响其他页面的链接行为
- PDF下载链接和其他外部链接不受此设置影响
