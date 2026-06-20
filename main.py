from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler, Application
import configparser
import asyncio
import signal
from loguru import logger
from telegram.error import TimedOut, NetworkError

# 配置日志
logger.add(
    "bot.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    level="DEBUG",
    rotation="1 week",
    retention="1 month",
    encoding="utf-8"
)

config = configparser.ConfigParser()
config.read('config.ini', encoding='utf-8')
TOKEN = config.get('telegram', 'token')

# 读取代理配置
PROXY_ENABLED = config.getboolean('proxy', 'enabled', fallback=False)
PROXY_URL = config.get('proxy', 'url', fallback='')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    username = update.message.from_user.username or "未知"
    logger.info(f"用户 {username} (ID: {user_id}) 发送了 /start 命令")
    
    welcome_text = "欢迎使用智能助手！\n请选择您需要的功能："
    
    keyboard = [
        [InlineKeyboardButton("⏰ 获取时间", callback_data='time')],
        [InlineKeyboardButton("🌐 官网链接", callback_data='website')],
        [InlineKeyboardButton("❓ 帮助信息", callback_data='help')],
        [InlineKeyboardButton("📞 联系我们", callback_data='contact')],
        [InlineKeyboardButton("🔄 刷新", callback_data='refresh')]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    username = update.message.from_user.username or "未知"
    logger.info(f"用户 {username} (ID: {user_id}) 发送了 /help 命令")
    
    help_text = (
        "【功能列表】\n"
        "/start - 开始使用\n"
        "/help - 显示此帮助信息\n"
        "直接发送关键词也可触发回复：\n"
        "  '帮助'、'时间'、'官网'"
    )
    await update.message.reply_text(help_text)

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    username = query.from_user.username or "未知"
    callback_data = query.data
    
    logger.info(f"用户 {username} (ID: {user_id}) 点击了按钮: {callback_data}")
    
    if query.data == 'time':
        from datetime import datetime
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        await query.edit_message_text(text=f'当前服务器时间：{now}')
    elif query.data == 'website':
        await query.edit_message_text(text='访问我们的官网获取更多信息：https://teclegram.com')
    elif query.data == 'help':
        help_text = (
            "【功能列表】\n"
            "/start - 开始使用（显示选择菜单）\n"
            "/help - 显示此帮助信息\n"
            "您也可以直接点击菜单按钮选择功能"
        )
        await query.edit_message_text(text=help_text)
    elif query.data == 'contact':
        await query.edit_message_text(text='如有任何问题，请发送邮件至：support@example.com')
    elif query.data == 'refresh':
        await query.edit_message_text(text='刷新成功')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.lower().strip()
    user_id = update.message.from_user.id
    username = update.message.from_user.username or "未知"
    
    logger.info(f"用户 {username} (ID: {user_id}) 发送消息: {update.message.text}")

    if user_text == '帮助':
        help_text = (
            "【功能列表】\n"
            "点击下方按钮选择功能，或发送命令：\n"
            "/start - 显示选择菜单\n"
            "/help - 显示帮助信息"
        )
        
        keyboard = [
            [InlineKeyboardButton("⏰ 获取时间", callback_data='time')],
            [InlineKeyboardButton("🌐 官网链接", callback_data='website')],
            [InlineKeyboardButton("📞 联系我们", callback_data='contact')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(help_text, reply_markup=reply_markup)
    elif user_text == '时间':
        from datetime import datetime
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        await update.message.reply_text(f'当前服务器时间：{now}')
    elif user_text == '官网':
        await update.message.reply_text('访问我们的官网获取更多信息：https://teclegram.com')
    elif '你好' in user_text or 'hi' in user_text or 'hello' in user_text:
        await update.message.reply_text('你好呀！很高兴为你服务。请发送 /start 显示选择菜单。')
    elif '云盘查询' in user_text:
        if username == 'flysheep1':
            await update.message.reply_text(
                "=====账号信息=====\n"
                "👤 账号: 飞翔的羊羊\n"
                "📱 手机: 123****5684\n"
                "💰 当前云朵: 396\n"
                "✅ 签到状态: 已签到\n"
                "🔥 今日云朵: 5\n"
                "🎉 本月待领奖品: 暂无\n"
                "================="
            )
        elif username == 'xiaohai':
            await update.message.reply_text(
                "=====账号信息=====\n"
                "👤 账号: 混子\n"
                "📱 手机: 157****9115\n"
                "💰 当前云朵: 1975\n"
                "✅ 签到状态: 已签到\n"
                "🔥 今日云朵: -250\n"
                "🎉 本月待领奖品:\n"
                "1. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "2. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "3. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "4. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "5. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "6. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "7. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"   
                "8. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "9. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "10. 移动云盘100G云空间月卡（到期时间：2026-06-30）\n"
                "================="
            )
        else:
            await update.message.reply_text("您不是我们的用户，无法查询云盘信息。")
    
    else:
        default_reply = "抱歉，我还没学会回答这个问题。\n请发送 /start 显示选择菜单。"
        await update.message.reply_text(default_reply)

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """错误处理函数"""
    logger.error(f"更新处理出错: {context.error}")
    
    if isinstance(context.error, TimedOut):
        logger.warning("请求超时，正在重试...")
    elif isinstance(context.error, NetworkError):
        logger.error(f"网络错误: {context.error}")
    else:
        logger.error(f"未知错误类型: {type(context.error).__name__}")
        logger.error(f"错误详情: {context.error}")

def main():
    logger.info("Telegram 机器人启动中...")
    
    try:
        # 构建 application
        builder = ApplicationBuilder().token(TOKEN)
        
        # 如果启用代理，设置代理
        if PROXY_ENABLED and PROXY_URL:
            from telegram.request import HTTPXRequest
            
            # 使用 HTTPXRequest 的 proxy 参数
            request = HTTPXRequest(proxy=PROXY_URL)
            builder = builder.request(request)
            logger.info(f"代理已启用: {PROXY_URL}")
        else:
            logger.info("未使用代理")
        
        application = builder.build()
        logger.info("Application 构建成功")

        # 添加错误处理器
        application.add_error_handler(error_handler)
        
        application.add_handler(CommandHandler('start', start))
        application.add_handler(CommandHandler('help', help_command))
        application.add_handler(CallbackQueryHandler(button_callback))
        # 将所有文本消息交给 handle_message 函数处理
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        
        logger.info("所有处理器已注册，开始运行 polling...")

        # 运行机器人
        application.run_polling(timeout=30)
        
    except TimedOut as e:
        logger.error(f"连接超时: {e}")
        logger.warning("请检查网络连接或代理配置")
    except NetworkError as e:
        logger.error(f"网络错误: {e}")
        logger.warning("请检查网络连接")
    except Exception as e:
        logger.critical(f"机器人启动失败: {e}", exc_info=True)

if __name__ == '__main__':
    main()
