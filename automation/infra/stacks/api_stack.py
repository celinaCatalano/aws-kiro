from aws_cdk import (
    Stack,
    Duration,
    aws_lambda as _lambda,
    aws_apigateway as apigw,
    aws_iam as iam,
)
from constructs import Construct
from .storage_stack import StorageStack


class ApiStack(Stack):
    def __init__(self, scope: Construct, id: str, storage_stack: StorageStack, **kwargs):
        super().__init__(scope, id, **kwargs)

        fn = _lambda.Function(
            self, "ApiHandler",
            runtime=_lambda.Runtime.PYTHON_3_11,
            handler="handler.lambda_handler",
            code=_lambda.Code.from_asset("../lambda/hello_world"),
            timeout=Duration.seconds(30),
            environment={
                "TABLE_NAME": storage_stack.table.table_name,
                "BUCKET_NAME": storage_stack.bucket.bucket_name,
            },
        )

        storage_stack.table.grant_read_write_data(fn)
        storage_stack.bucket.grant_read_write(fn)

        api = apigw.RestApi(self, "Api", rest_api_name="aws-kiro-api")
        api.root.add_method("ANY", apigw.LambdaIntegration(fn))
        api.root.add_resource("{proxy+}").add_method("ANY", apigw.LambdaIntegration(fn))
