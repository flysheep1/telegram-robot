# Telegram 智能助手机器人

一个基于 Python 的 Telegram 智能助手机器人。

## 功能特性

- 🕐 获取服务器当前时间
- 🌐 官网链接导航
- ❓ 帮助信息展示
- 📞 联系我们
- ☁️ 云盘查询（特定用户）

## 技术栈

- Python 3.10+
- python-telegram-bot 22.8
- loguru（日志管理）

## 安装与运行

### 安装依赖

```bash
pip install python-telegram-bot==22.8 loguru
```

### 配置

创建 `config.ini` 文件：

```ini
[telegram]
token = YOUR_TELEGRAM_BOT_TOKEN

[proxy]
enabled = false
url = socks5h://user:password@host:port
```

### 运行

```bash
python main.py
```

## 使用说明

1. 在 Telegram 中搜索你的机器人
2. 发送 `/start` 开始使用
3. 点击菜单按钮选择功能，或直接发送关键词

## 项目结构

```
├── main.py          # 主程序文件
├── config.ini       # 配置文件（不上传）
├── requirements.txt # 依赖列表（不上传）
├── config.json      # 其他配置（不上传）
├── bot.log          # 日志文件（不上传）
└── README.md        # 说明文档
```

> **注意**：仅 `main.py` 和 `README.md` 为需要上传的代码文件，其他文件均为配置或日志文件，不应上传到版本控制系统。

## 许可证

MIT
