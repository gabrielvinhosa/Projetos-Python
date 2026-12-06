# 02 — Agente de WhatsApp para agendamento (demo)

Um agente em Python que simula o atendimento de uma barbearia fictícia no WhatsApp: responde dúvidas, passa preços e horários, agenda, confirma e cancela horários.

## O que ele faz

- Responde perguntas sobre preços e horário de funcionamento
- Agenda um serviço passo a passo (serviço → dia → hora → nome)
- Mostra só os horários livres e não deixa agendar duas vezes no mesmo horário
- Cancela agendamentos
- Chama um humano quando o cliente pede ("quero falar com o barbeiro")

## Como rodar

```bash
python3 agente.py
```

Para ver uma conversa pronta, sem digitar nada:

```bash
python3 agente.py demo
```

## Exemplo de conversa

```
Cliente: Oi, quanto custa o corte?
Agente: Nossos serviços:
- Corte social: R$ 35
- Barba: R$ 25
- Corte + barba: R$ 55
- Sobrancelha: R$ 15
Qual você quer agendar?

Cliente: quero agendar
Agente: ... (pergunta o serviço, o dia, a hora e o nome)
Agente: Agendado, Gabriel! Corte + barba no dia 08/12 às 15:00.
Te mando um lembrete no dia anterior. Até lá!
```

## O que pratica

Dicionários, funções, laços, condicionais, máquina de estados simples e entrada do usuário.

## Ideia por trás

Este é o demo do serviço de consultoria de IA para pequenos negócios: o mesmo agente, ligado ao WhatsApp real de uma loja, atenderia os clientes dela 24h por dia.

## Adaptações

- [Clínica Adalgisa](adaptacao-clinica-adalgisa/) — versão com os serviços, preços e horários da Clínica Adalgisa (Curitiba/PR).
