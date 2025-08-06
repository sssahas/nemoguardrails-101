import asyncio
import yaml
import json
from nemoguardrails import LLMRails, RailsConfig


async def main():
    rails = LLMRails(RailsConfig.from_path("./guardrails_config"), verbose=False)

    prompts_yaml_path = "test_prompts.yaml"
    with open(prompts_yaml_path, "r") as f:
        prompts_list = yaml.safe_load(f)

    log_response = lambda x, y: print(json.dumps({"user_input": x, "response": y}))

    for i, prompt in enumerate(prompts_list):
        user_prompt = prompt.get("user_prompt")
        response = await rails.generate_async(user_prompt)
        log_response(user_prompt, response)


if __name__ == "__main__":
    asyncio.run(main())
