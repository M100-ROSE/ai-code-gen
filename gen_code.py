#!/usr/bin/env python3
"""CLI para gerar código a partir de uma descrição natural usando a API da OpenAI."""

import argparse
import os
import sys

import openai


def gerar_codigo(prompt: str, lang: str, api_key: str) -> str:
    """Gera código Python a partir de um prompt."""
    client = openai.OpenAI(api_key=api_key)
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": f"Você é um assistente de programação. Gere apenas o código {lang} para o seguinte pedido, sem explicações adicionais.",
            },
            {"role": "user", "content": prompt},
        ],
    )
    return completion.choices[0].message.content


def main():
    parser = argparse.ArgumentParser(description="Gera código Python a partir de um prompt usando a API da OpenAI.")
    parser.add_argument("prompt", help="Descrição da funcionalidade desejada.")
    parser.add_argument("--lang", default="python", help="Linguagem alvo (python por padrão).")
    parser.add_argument("--output", help="Caminho do arquivo para salvar o código gerado.")
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Erro: variável de ambiente OPENAI_API_KEY não definida.", file=sys.stderr)
        sys.exit(1)

    try:
        codigo = gerar_codigo(args.prompt, args.lang, api_key)
    except Exception as e:
        print(f"Erro ao gerar código: {e}", file=sys.stderr)
        sys.exit(1)

    if args.output:
        with open(args.output, "w") as f:
            f.write(codigo)
        print(f"Código salvo em {args.output}")
    else:
        print(codigo)


if __name__ == "__main__":
    main()
