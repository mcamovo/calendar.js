# 小红书自动点击评论工具

这是一个用于自动化点击小红书评论的Python脚本，使用Selenium进行浏览器自动化操作。

## 功能特点

- 🚀 自动滚动页面加载更多评论
- 🎯 智能识别多种评论元素选择器
- ⏱️ 随机延迟避免被检测
- 📝 详细的日志记录
- ⚙️ 可配置的参数设置
- 🛡️ 异常处理和错误恢复

## 安装要求

### 1. Python环境
确保您的系统已安装Python 3.7或更高版本。

### 2. 安装依赖包
```bash
pip install -r requirements.txt
```

### 3. Chrome浏览器
确保您的系统已安装Chrome浏览器，脚本会自动下载对应的ChromeDriver。

## 使用方法

### 基本使用
```bash
python xiaohongshu_auto_comment.py
```

### 指定目标URL
运行脚本后，会提示您输入小红书页面URL。您可以直接回车使用默认首页，或输入具体的笔记页面URL。

### 配置文件
您可以通过修改 `config.json` 文件来自定义脚本行为：

```json
{
  "url": "https://www.xiaohongshu.com",
  "wait_timeout": 10,
  "scroll_pause_time": 2,
  "click_delay_min": 1,
  "click_delay_max": 3,
  "max_scrolls": 5,
  "comment_selectors": [
    "//div[contains(@class, 'comment')]//button[contains(text(), '点赞')]",
    "//div[contains(@class, 'comment')]//span[contains(@class, 'like')]"
  ],
  "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
  "headless_mode": false
}
```

### 配置参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `url` | 默认访问的URL | 小红书首页 |
| `wait_timeout` | 元素等待超时时间（秒） | 10 |
| `scroll_pause_time` | 滚动后暂停时间（秒） | 2 |
| `click_delay_min` | 点击间最小延迟（秒） | 1 |
| `click_delay_max` | 点击间最大延迟（秒） | 3 |
| `max_scrolls` | 最大滚动次数 | 5 |
| `comment_selectors` | 评论元素选择器列表 | 多种XPath选择器 |
| `user_agent` | 浏览器用户代理 | Chrome默认UA |
| `headless_mode` | 是否无头模式运行 | false |

## 工作原理

1. **初始化浏览器**: 启动Chrome浏览器并设置反检测参数
2. **访问页面**: 打开指定的小红书页面
3. **滚动加载**: 自动滚动页面加载更多评论内容
4. **查找评论**: 使用多种选择器查找页面上的评论元素
5. **自动点击**: 逐个点击找到的评论元素
6. **随机延迟**: 在操作间添加随机延迟避免被检测

## 日志文件

脚本运行时会生成 `xiaohongshu_auto.log` 日志文件，记录详细的操作过程和错误信息。

## 注意事项

⚠️ **重要提醒**：
- 本工具仅供学习和研究使用
- 请遵守小红书的使用条款和robots.txt
- 不要过度使用自动化工具，避免对服务器造成压力
- 建议在测试环境中先验证功能
- 使用时请保持合理的操作频率

## 故障排除

### 常见问题

1. **ChromeDriver错误**
   - 确保Chrome浏览器已安装
   - 检查网络连接，脚本会自动下载ChromeDriver

2. **找不到评论元素**
   - 小红书页面结构可能发生变化
   - 尝试更新 `comment_selectors` 配置
   - 检查页面是否完全加载

3. **操作被检测**
   - 增加 `click_delay_min` 和 `click_delay_max` 的值
   - 减少 `max_scrolls` 的值
   - 启用 `headless_mode` 可能有助于避免检测

## 技术栈

- **Python 3.7+**
- **Selenium 4.0+**
- **Chrome WebDriver**
- **JSON配置管理**

## 许可证

本项目仅供学习和研究使用，请勿用于商业用途。

## 更新日志

- v1.0.0: 初始版本，支持基本的自动点击评论功能