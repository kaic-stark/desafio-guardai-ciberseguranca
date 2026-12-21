# Fundamentos de segurança

Este arquivo guarda os conceitos básicos que o agente usa ao analisar
uma vulnerabilidade.

## Conceitos

- **Vulnerabilidade:** uma fraqueza em código, configuração ou processo
  que pode ser explorada.
- **Ameaça:** quem ou o que pode explorar essa fraqueza.
- **Risco:** a combinação da chance de exploração com o impacto que ela
  causaria.
- **Impacto:** o prejuízo possível, como vazamento de dados ou perda
  de acesso ao sistema.
- **Probabilidade:** o quanto é fácil ou provável explorar a falha no
  contexto analisado.
- **Severidade:** a importância da falha considerando impacto e
  probabilidade.

## Tríade CIA

- **Confidencialidade:** só pessoas autorizadas acessam a informação.
- **Integridade:** a informação não é alterada sem autorização.
- **Disponibilidade:** o sistema continua acessível para quem precisa
  dele.

## Boas práticas

- Validar e tratar toda entrada do usuário como não confiável.
- Usar consultas parametrizadas em vez de montar SQL com texto digitado.
- Guardar senhas com hash forte e sal, nunca em texto puro.
- Aplicar o menor privilégio: cada usuário e serviço só com o acesso
  necessário.
- Manter sistemas e dependências atualizados.
- Testar correções com uma nova varredura antes de considerar a falha
  mitigada.
- Trabalhar somente em laboratório ou com autorização clara.
