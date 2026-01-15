import asyncio
from telethon import TelegramClient, events
import os

# 你的 API 信息（已填好）
api_id = 33720825
api_hash = 'e45a15f9f5d377c1c824097df5e4dd2d'

# 改成你的TG手机号码（国际格式，必须带+）
phone = '+你的手机号码'  # ←←← 这里必须改！例如 '+861234567890'

# 频道标识（公开频道用 @用户名）
group_id = '@miaoflj'  # 如果是私人频道，后面我们改成 -100 开头的数字

# 下载保存路径（会自动创建文件夹）
download_path = './TG_Videos_Download'  # 改成这个相对路径（当前文件夹下创建）

# 如果文件夹不存在，自动创建
if not os.path.exists(download_path):
    os.makedirs(download_path)

# 创建客户端（session 文件会自动生成并记住登录状态）
client = TelegramClient('my_session', api_id, api_hash)

async def main():
    # 启动并登录（第一次运行会提示输入验证码）
    await client.start(phone=+14587776177)
    print("登录成功！已连接到你的 Telegram 账号。")

    # 先下载历史视频（测试用 limit=50，成功后可以改大或删除 limit）
    print(f"开始扫描频道 {group_id} 的最近历史视频...")
    async for message in client.iter_messages(group_id, limit=50):
        if message.video:
            print(f"找到视频 (消息ID: {message.id})，正在下载到 {download_path}...")
            await message.download_media(file=download_path)
            print(f"下载完成: {message.id}")

    print("历史视频下载完毕！现在开始监听新视频（保持窗口打开即可自动下载）...")

    # 监听新消息：频道发新视频时自动下载
    @client.on(events.NewMessage(chats=group_id))
    async def handler(event):
        if event.message.video:
            print(f"检测到新视频！(消息ID: {event.message.id})")
            await event.message.download_media(file=download_path)
            print("新视频下载完成！")

    # 保持运行，直到你手动按 Ctrl+C 关闭
    print("脚本运行中... 按 Ctrl+C 停止")
    await client.run_until_disconnected()

# 用 asyncio.run() 安全运行整个异步程序（推荐方式，不会报 event loop 错误）
if __name__ == '__main__':
    asyncio.run(main())
