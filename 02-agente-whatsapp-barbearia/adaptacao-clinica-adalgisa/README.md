# Adaptação — Clínica Adalgisa (demo)

Versão do agente de WhatsApp adaptada para a **Clínica Adalgisa — Clínica de Estética Avançada** (Av. Visconde de Guarapuava, 1708, Centro, Curitiba/PR).

## O que muda em relação ao demo da barbearia

- **Serviços da clínica:** limpeza de pele com extração, massagem modeladora, depilação a laser e avaliação
- **Preço confirmado:** limpeza de pele **R$ 89,90** (valor publicado pela própria clínica no Instagram)
- **Horários:** segunda a sexta, das 8h às 20h, e sábado das 8h às 14h; domingo fechado
- **Atendimento humano:** encaminha para a recepcionista (não para o barbeiro)

## Atenção

Os preços de massagem modeladora, depilação a laser e avaliação estão como **"sob consulta"** — confirmar os valores com a clínica antes de usar esta versão com clientes reais. Os horários também valem uma confirmação, pois há duas fontes com horários diferentes.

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
Cliente: Oi, quanto custa a limpeza de pele?
Agente: Nossos serviços:
- Limpeza de pele com extração: R$ 89,90
- Massagem modeladora: sob consulta
- Depilação a laser: sob consulta
- Avaliação: sob consulta
Qual você quer agendar?
```
