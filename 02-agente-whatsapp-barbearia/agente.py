# agente.py — Agente de WhatsApp para agendamento (demo)
# Simula o atendimento de uma barbearia fictícia: responde dúvidas,
# agenda horários, confirma e lembra o cliente.
# Para rodar: python3 agente.py
# Para ver uma conversa pronta: python3 agente.py demo

SERVICOS = {
    "corte": {"nome": "Corte social", "preco": 35},
    "barba": {"nome": "Barba", "preco": 25},
    "corte e barba": {"nome": "Corte + barba", "preco": 55},
    "sobrancelha": {"nome": "Sobrancelha", "preco": 15},
}

ABERTURA = 9   # abre às 9h
FECHAMENTO = 19  # fecha às 19h
DIAS_FECHADO = ["domingo", "segunda"]

agenda = {}  # {"2026-12-08 15:00": {"cliente": "Ana", "servico": "corte"}}
estado = {"etapa": "inicio", "servico": None, "dia": None, "hora": None}


def lista_precos():
    linhas = ["Nossos serviços:"]
    for servico in SERVICOS.values():
        linhas.append(f"- {servico['nome']}: R$ {servico['preco']}")
    linhas.append("Qual você quer agendar?")
    return "\n".join(linhas)


def horarios_livres(dia):
    livres = []
    for hora in range(ABERTURA, FECHAMENTO):
        horario = f"{dia} {hora:02d}:00"
        if horario not in agenda:
            livres.append(f"{hora:02d}:00")
    return livres


def responder(msg):
    texto = msg.lower().strip()

    if "tchau" in texto or texto == "sair":
        return None  # encerra a conversa

    if "humano" in texto or "atendente" in texto or "barbeiro" in texto:
        return "Claro! Vou chamar o barbeiro para te atender. (encaminhado para um humano)"

    # Primeiro resolve a etapa atual do agendamento/cancelamento,
    # para que "quero agendar um horário" não caia na resposta de horários.
    if estado["etapa"] == "cancelar":
        if texto in agenda:
            del agenda[texto]
            estado["etapa"] = "inicio"
            return f"Pronto, cancelei o horário de {texto}. Quer agendar outro dia?"
        estado["etapa"] = "inicio"
        return "Não encontrei agendamento nesse dia e hora. Quer tentar agendar de novo?"

    if estado["etapa"] == "servico":
        # confere os nomes maiores primeiro ("corte e barba" antes de "corte")
        for chave in sorted(SERVICOS, key=len, reverse=True):
            if chave in texto:
                estado["servico"] = chave
                estado["etapa"] = "dia"
                return f"Boa! {SERVICOS[chave]['nome']} por R$ {SERVICOS[chave]['preco']}. Para qual dia? (exemplo: 08/12)"
        return "Não entendi o serviço. Temos: corte, barba, corte e barba, sobrancelha."

    if estado["etapa"] == "dia":
        estado["dia"] = texto
        estado["etapa"] = "hora"
        livres = horarios_livres(texto)
        if not livres:
            estado["etapa"] = "inicio"
            return "Esse dia já está lotado. Quer tentar outro dia?"
        return f"Horários livres em {texto}: {', '.join(livres)}. Qual hora você quer?"

    if estado["etapa"] == "hora":
        horario = f"{estado['dia']} {texto}"
        if horario in agenda:
            return "Esse horário já está ocupado. Escolhe outro da lista?"
        estado["hora"] = texto
        estado["etapa"] = "nome"
        return "Perfeito! Qual é o seu nome?"

    if estado["etapa"] == "nome":
        horario = f"{estado['dia']} {estado['hora']}"
        agenda[horario] = {"cliente": msg.strip(), "servico": estado["servico"]}
        servico = SERVICOS[estado["servico"]]["nome"]
        estado["etapa"] = "inicio"
        return (f"Agendado, {msg.strip()}! {servico} no dia {estado['dia']} às {estado['hora']}. "
                "Te mando um lembrete no dia anterior. Até lá!")

    # Nenhuma etapa em andamento: entende a intenção da mensagem.
    if "agendar" in texto:
        estado["etapa"] = "servico"
        return lista_precos()

    if "cancelar" in texto:
        estado["etapa"] = "cancelar"
        return "Sem problema! Me diz o dia e a hora do agendamento (exemplo: 08/12 15:00)."

    if "preço" in texto or "preco" in texto or "valor" in texto or "quanto custa" in texto:
        return lista_precos()

    if "horário" in texto or "horario" in texto or "abre" in texto or "funciona" in texto:
        return "Funcionamos de terça a sábado, das 9h às 19h. Domingo e segunda estamos fechados."

    return ("Oi! Sou o assistente da Barbearia do Zé. Posso te passar os preços, "
            "os horários de funcionamento ou agendar um horário. O que você precisa?")


def conversa_exemplo():
    mensagens = [
        "Oi, quanto custa o corte?",
        "quero agendar",
        "corte e barba",
        "08/12",
        "15:00",
        "Gabriel",
        "tchau",
    ]
    for mensagem in mensagens:
        print(f"Cliente: {mensagem}")
        resposta = responder(mensagem)
        if resposta is None:
            print("Agente: Até mais! Obrigado pela preferência.")
            break
        print(f"Agente: {resposta}\n")


def main():
    import sys

    print("=== WhatsApp — Barbearia do Zé (demo) ===")
    print("Digite 'sair' para encerrar.\n")

    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        conversa_exemplo()
        return

    print("Agente: Oi! Sou o assistente da Barbearia do Zé. Como posso ajudar?")
    while True:
        mensagem = input("Você: ")
        resposta = responder(mensagem)
        if resposta is None:
            print("Agente: Até mais! Obrigado pela preferência.")
            break
        print(f"Agente: {resposta}\n")


if __name__ == "__main__":
    main()
