@echo off
REM This script has been adapted from:
REM https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-mcp.html

if "%AWS_REGION%"=="" (
    set AWS_REGION=us-west-2
)
echo Using region %AWS_REGION%

REM Create User Pool and capture Pool ID directly
for /f "tokens=*" %%i in ('aws cognito-idp create-user-pool --pool-name "MyUserPool" --policies "{\"PasswordPolicy\":{\"MinimumLength\":8}}" --region %AWS_REGION% --query "UserPool.Id" --output text') do set POOL_ID=%%i
echo Pool id: %POOL_ID%

REM Create App Client and capture Client ID directly
for /f "tokens=*" %%i in ('aws cognito-idp create-user-pool-client --user-pool-id %POOL_ID% --client-name "MyClient" --no-generate-secret --explicit-auth-flows "ALLOW_USER_PASSWORD_AUTH" "ALLOW_REFRESH_TOKEN_AUTH" --region %AWS_REGION% --query "UserPoolClient.ClientId" --output text') do set CLIENT_ID=%%i
echo Client ID: %CLIENT_ID%

REM Create User
aws cognito-idp admin-create-user --user-pool-id %POOL_ID% --username "testuser" --temporary-password "TEMP_PASSWORD" --region %AWS_REGION% --message-action SUPPRESS >nul 2>&1
echo Cognito user created

REM Set Permanent Password
aws cognito-idp admin-set-user-password --user-pool-id %POOL_ID% --username "testuser" --password "PERMANENT_PASSWORD" --region %AWS_REGION% --permanent >nul 2>&1
echo Cognito user password set

REM Save the variables POOL_ID, Discovery URL, CLIENT_ID in .env
(
echo POOL_ID=%POOL_ID%
echo DISCOVERY_URL=https://cognito-idp.%AWS_REGION%.amazonaws.com/%POOL_ID%/.well-known/openid-configuration
echo CLIENT_ID=%CLIENT_ID%
) > .env

REM Output the required values
echo ----- Environment variables saved in .env -----
type .env