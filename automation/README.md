# AWS Automation Toolkit

Scripts y plantillas para automatizar cualquier requerimiento en AWS desde Python.

## Estructura

```
automation/
├── infra/          # CDK stacks (infraestructura como código)
├── lambda/         # Funciones Lambda listas para deploy
├── scripts/        # Scripts CLI para tareas comunes
├── workflows/      # Step Functions y EventBridge
├── monitoring/     # Alertas y dashboards CloudWatch
└── iam/            # Políticas y roles reutilizables
```

## Requisitos

```bash
pip install -r requirements.txt
aws configure   # o exportar AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY
```

## Uso rápido

```bash
# Listar todos los recursos de una región
python scripts/inventory.py --region us-east-1

# Deploy de un stack CDK
cd infra && cdk deploy MyStack

# Invocar una Lambda
python scripts/invoke_lambda.py --function mi-funcion --payload '{"key":"val"}'
```
