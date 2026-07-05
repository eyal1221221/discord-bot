import discord
from discord import app_commands
from views.join_view import JoinView

active_contests = {}

async def setup(bot):

    @bot.tree.command(name="תחרותיופי", description="פותח תחרות יופי")
    @app_commands.describe(נושא="נושא התחרות", זמן="זמן בדקות")
    async def beauty(interaction: discord.Interaction, נושא: str, זמן: int):

        channel_id = interaction.channel.id

        active_contests[channel_id] = {
            "theme": נושא,
            "time": זמן,
            "players": []
        }

        embed = discord.Embed(
            title="🎭 תחרות יופי",
            description=f"**נושא:** {נושא}\n**זמן:** {זמן} דקות",
            color=0xff66cc
        )

        view = JoinView(active_contests)

        await interaction.response.send_message(embed=embed, view=view)