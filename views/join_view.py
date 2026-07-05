import discord

class JoinView(discord.ui.View):

    def __init__(self, contests):
        super().__init__(timeout=None)
        self.contests = contests

    @discord.ui.button(label="🎨 הצטרף", style=discord.ButtonStyle.success)
    async def join(self, interaction: discord.Interaction, button: discord.ui.Button):

        channel_id = interaction.channel.id
        user_id = interaction.user.id

        contest = self.contests.get(channel_id)

        if not contest:
            await interaction.response.send_message("אין תחרות פעילה", ephemeral=True)
            return

        if user_id not in contest["players"]:
            contest["players"].append(user_id)

        await interaction.response.send_message("✅ הצטרפת לתחרות!", ephemeral=True)