from app.agents.tamamo import Tamamo
from app.core.facades.discord_client import DiscordClient

tamamo = Tamamo().get_agent()

discord_agent = DiscordClient(agent=tamamo, agent_prefix="!tamamo")

if __name__ == "__main__":
    discord_agent.serve()