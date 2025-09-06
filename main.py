import boto3
from botocore.config import Config as BotocoreConfig
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPServerStdio
from pydantic_ai.models.bedrock import BedrockConverseModel
from pydantic_ai.providers.bedrock import BedrockProvider
bedrock_config = BotocoreConfig(
    read_timeout=300,
    connect_timeout=60,
    retries={"max_attempts": 3},
)
bedrock_client = boto3.client(
    "bedrock-runtime", region_name="us-east-2", config=bedrock_config
)
model = BedrockConverseModel(
    # need inference profile setup in bedrock for this
    # "anthropic.claude-sonnet-4-20250514-v1:0",
    model_name="meta.llama3-3-70b-instruct-v1:0",
    # "anthropic.claude-3-7-sonnet-20250219-v1:0"
    provider=BedrockProvider(bedrock_client=bedrock_client),
)
agent = Agent(
    model=model,
)
if __name__ == "__main__":
  agent.to_cli_sync()
