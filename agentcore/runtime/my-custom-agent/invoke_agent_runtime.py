import boto3
import json
import os
import sys

region = os.getenv('AWS_DEFAULT_REGION', 'us-west-2')
agent_core_client = boto3.client('bedrock-agentcore', region_name=region)
payload = json.dumps({
    "input": {"prompt": "Explain machine learning in simple terms"}
})

response = agent_core_client.invoke_agent_runtime(
    agentRuntimeArn=sys.argv[1],
    runtimeSessionId='dfmeoagmreaklgmrkleafremoigrmtesogmtrskhmtkrlshmt',  # Must be 33+ chars
    payload=payload,
    qualifier="DEFAULT"
)

response_body = response['response'].read()
response_data = json.loads(response_body)
print("Agent Response:", response_data)
