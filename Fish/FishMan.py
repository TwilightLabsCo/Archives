import discord
from discord.ext import commands

# Initialize bot with intents
intents = discord.Intents.default()
intents.message_content = True  # Enable message content intent
bot = commands.Bot(command_prefix='!', intents=intents)

# Target user ID (replace with the actual user ID)
TARGET_USER_ID = USERID  # Replace with the target user's ID

# Bot ready event
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

# Message event to add fish reaction
@bot.event
async def on_message(message):
    # Ignore messages from the bot itself
    if message.author == bot.user:
        return
    
    # Check if message is from the target user
    if message.author.id == TARGET_USER_ID:
        try:
            # Add fish emoji reaction
            await message.add_reaction('🐟')
        except discord.errors.Forbidden:
            print(f"Missing permissions to add reaction in {message.channel}")
        except discord.errors.HTTPException as e:
            print(f"Failed to add reaction: {e}")
    
    # Process commands if any
    await bot.process_commands(message)

# Run the bot (replace 'YOUR_BOT_TOKEN' with your actual bot token)
bot.run('TOKEN')
