from javascript import require, On

# Import the mineflayer library via the bridge
mineflayer = require('mineflayer')

# Bot configuration
bot_config = {
    'host': 'zerokira.aternos.me', # Replace with your IP
    'port': 60574,
    'username': 'livekira67',
    'version': '1.21.4'                 # Match your server version
}

def start_bot():
    bot = mineflayer.createBot(bot_config)

    @On(bot, 'spawn')
    def handle_spawn(this):
        print(f"Bot {bot.username} has joined the server!")
        
        # Anti-AFK: Jump every 30 seconds
        def jump_loop():
            bot.setControlState('jump', True)
            bot.waitForTicks(5)
            bot.setControlState('jump', False)
            # Re-run after 30 seconds (30000ms)
            require('timeout-refresh').setTimeout(jump_loop, 30000)
            
        jump_loop()

    @On(bot, 'chat')
    def handle_chat(this, username, message, *args):
        if username == bot.username:
            return
        if message == 'status':
            bot.chat('I am online and keeping the server active.')

    @On(bot, 'end')
    def handle_end(this, reason):
        print(f"Disconnected: {reason}. Reconnecting in 10 seconds...")
        # Add a delay before restarting to avoid spamming
        require('timeout-refresh').setTimeout(start_bot, 10000)

if __name__ == "__main__":
    start_bot()
