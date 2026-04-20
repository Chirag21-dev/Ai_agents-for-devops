# Ai_agents-for-devops
Provide aws credentials in order to communicate with aws bedrock model,which are stored in ~/.aws/credentials and ~/.aws/config such as AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_DEFAULT_REGION.

And while running this through the vm- ec2 instance give the ec2 having permissions such as bedrock:InvokeModel → allows your agent to send requests to a specific Bedrock model.

bedrock:InvokeModelWithResponseStream → if you want streaming responses.

bedrock:ListFoundationModels by attaching a IAM Role with the aboce permissions.
