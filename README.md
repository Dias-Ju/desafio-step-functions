# Desafio AWS Step Functions - DIO

## Descrição
Este projeto foi desenvolvido como parte do bootcamp da DIO com foco em **AWS Step Functions**, com o objetivo de criar e documentar um **workflow automatizado** utilizando funções **AWS Lambda**.  
O fluxo criado valida e processa dados de forma automatizada, integrando dois serviços Lambda em sequência.

---

## 🎯 Objetivo do Desafio
Consolidar o aprendizado sobre **Step Functions** por meio da criação de uma **máquina de estado** que:
- Orquestra funções Lambda.
- Realiza a validação e o processamento de dados.
- Documenta e demonstra a execução do fluxo completo na AWS.

---

## Tecnologias Utilizadas
- **AWS Lambda**
- **AWS Step Functions**
- **IAM (Identity and Access Management)**
- **Python 3.9**
- **Amazon CloudWatch** (para logs)


---

## Estrutura do Projeto

desafio-step-functions/
│
├── validate-data/
│   └── lambda_function.py
│
├── save-result/
│   └── lambda_function.py
│
├── images/
│   ├── criacao_lambda.png
│   ├── lambda_validade_data.png
│   ├── lambda_save_result.png
│   ├── criacao_step_functions.png
│   ├── maquina_de_estado-FluxoValidacaoDados.png
│   ├── validade_data-grafico.png
│   └── save_result-grafico.png
│
└── README.md




## Passo a Passo de Implementação

```python
import json

def lambda_handler(event, context):
    name = event.get("name")
    age = event.get("age")

    if not name:
        return {"status": "error", "message": "missing field: name"}
    if not isinstance(age, int):
        return {"status": "error", "message": "age must be integer"}

    return {
        "status": "success",
        "data": {
            "name": name,
            "age": age,
            "validated": True
        }
    }


import json

def lambda_handler(event, context):
    print("Recebido no save-result:", event)
    resultado = {
        "status": "saved",
        "record": event.get("data", {})
    }
    print("Resultado salvo:", resultado)
    return resultado



## Máquina de Estado no AWS Step Functions

**Fluxo criado:**

Start → ValidateData → SaveResult → End

Cada etapa:
1. `ValidateData` — valida os dados.
2. `SaveResult` — salva o resultado final.

**Entrada do teste:**
```json
{
  "name": "Julia",
  "age": 25
}

{
  "status": "saved",
  "record": {
    "name": "Julia",
    "age": 25,
    "validated": true
  }
}



## Prints da Execução

📸 **Criação e código da Lambda**
- ![Criação Lambda](images/criacao_lambda.png)
- ![Função validate-data](images/lambda_validade_data.png)

📸 **Criação e fluxo:**
- ![Criação Step Functions](images/criacao_step_functions.png)
- ![Máquina de estado](images/maquina_de_estado-FluxoValidacaoDados.png)

📸 **Execução do fluxo:**
- ![Validação de dados](images/validade_data-grafico.png)
- ![Resultado salvo](images/save_result-grafico.png)




