# Cookie转JSON转换器

这是一个用于将Cookie字符串转换为指纹浏览器兼容的JSON格式的图形界面工具。
<img width="2297" height="1573" alt="image" src="https://github.com/user-attachments/assets/5345c239-a8e4-4924-8cd9-aee32b99c81a" />


## 功能特性

- 🖥️ **现代化图形界面**：左右分栏布局，操作简单直观
- 🔄 **实时转换**：一键将Cookie字符串转换为JSON格式
- 📋 **一键复制**：转换结果可一键复制到剪贴板
- ⚡ **预填充数据**：自动加载示例Cookie数据，方便测试
- 🎨 **美观设计**：现代化UI设计，支持深色主题显示区域

## 使用方法

1. **启动程序**：
   ```bash
   python cookie_converter.py
   ```
   或者直接双击打开Cookie转换器.exe

2. **输入数据**：
   - 在左侧"Cookie 字符串"文本框中粘贴您的Set-Cookie字符串
   - 在"域名"输入框中输入对应的域名（比如 `.baidu.com`）

3. **执行转换**：
   - 点击"转换为JSON"按钮
   - 转换结果将显示在右侧的JSON格式显示区域

4. **复制结果**：
   - 点击"复制结果"按钮将JSON数据复制到剪贴板

## 转换逻辑

程序使用以下逻辑将Cookie字符串转换为JSON：

1. 按分号(`;`)分割Cookie字符串
2. 对每个Cookie项按等号(`=`)分割名称和值
3. 为每个Cookie创建JSON对象，包含：
   - `name`: Cookie名称
   - `value`: Cookie值
   - `domain`: 指定的域名
   - 以及原始的键值对

## 示例

**输入Cookie字符串：**
```
BAIDUID=268EE10B59A7EA0A5C5CFA24365F021F:FG=1; STOKEN=a6bb883cdd438451425e443e67cb15d814fbfb240dd531d9f73d183c5c9afdb4
```

**输出JSON格式：**
```json
[
  {
    "name": "BAIDUID",
    "value": "268EE10B59A7EA0A5C5CFA24365F021F:FG=1",
    "domain": ".baidu.com",
    "BAIDUID": "268EE10B59A7EA0A5C5CFA24365F021F:FG=1"
  },
  {
    "name": "STOKEN",
    "value": "a6bb883cdd438451425e443e67cb15d814fbfb240dd531d9f73d183c5c9afdb4",
    "domain": ".baidu.com",
    "STOKEN": "a6bb883cdd438451425e443e67cb15d814fbfb240dd531d9f73d183c5c9afdb4"
  }
]
```

## 系统要求

- Python 3.x
- tkinter（通常随Python自带）

## 注意事项

- 程序自动处理Cookie字符串的格式，支持标准的分号分隔格式
- 转换结果保持UTF-8编码，支持中文字符
- 如果Cookie值为空，将自动设置为空字符串
- 程序包含错误处理，会提示用户输入问题或转换错误 
