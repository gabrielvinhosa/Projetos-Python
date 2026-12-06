# agente.py — Agente de WhatsApp para agendamento (demo adaptada)
# Clínica Adalgisa — Clínica de Estética Avançada, Curitiba/PR
# Adaptação do demo da Barbearia do Zé para os serviços da clínica.
# Para rodar: python3 agente.py
# Para ver uma conversa pronta: python3 agente.py demo

# Serviços reais da clínica (fonte: Instagram @clinicaadalgisa).
# Preço confirmado: limpeza de pele R$ 89,90 (post da clínica).
# Os demais estão como "sob consulta" — confirmar os valores com a clínica.
SERVICOS = {
    "limpeza de pele": {"nome": "Limpeza de pele com extração", "preco": 89.90},
    "massagem modeladora": {"nome": "Massagem modeladora", "preco": None},
    "depilação a laser": {"nome": "Depilação a laser", "preco": None},
    "avaliação": {"nome": "Avaliação", "preco": None},
}

ABERTURA = 9   # primeiro horário de agendamento: 9h
FECHAMENTO = 19  # último horário: 18h
DIAS_FECHADO = ["domingo"]

agenda = {}  # {"08/12 15:00": {"cliente": "Ana", "servico": "limpeza de pele"}}
estado = {"etapa": "inicio", "servico": None, "dia": None, "hora": None}


def preco_texto(servico):
    if servico["preco"] is None:
        return "sob consulta"
    return f"R$ {servico['preco']:.2f}".replace(".", ",")


def lista_precos():
    linhas = ["Nossos serviços:"]
    for servico in SERVICOS.values():
        linhas.append(f"- {servico['nome']}: {preco_texto(servico)}")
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

    if "humano" in texto or "atendente" in texto or "recepcionista" in texto:
        return "Claro! Vou chamar a recepcionista para te atender. (encaminhado para um humano)"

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
        # confere os nomes maiores primeiro ("depilação a laser" antes de "laser")
        for chave in sorted(SERVICOS, key=len, reverse=True):
            if chave in texto:
                estado["servico"] = chave
                estado["etapa"] = "dia"
                return f"Boa! {SERVICOS[chave]['nome']} ({preco_texto(SERVICOS[chave])}). Para qual dia? (exemplo: 08/12)"
        return "Não entendi o serviço. Temos: limpeza de pele, massagem modeladora, depilação a laser e avaliação."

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
        return "Funcionamos de segunda a sexta, das 8h às 20h, e sábado das 8h às 14h. Domingo estamos fechados."

    return ("Oi! Sou a assistente da Clínica Adalgisa. Posso te passar os preços, "
            "os horários de funcionamento ou agendar um horário. O que você precisa?")


def conversa_exemplo():
    mensagens = [
        "Oi, quanto custa a limpeza de pele?",
        "quero agendar",
        "limpeza de pele",
        "08/12",
        "15:00",
        "Ana",
        "tchau",
    ]
    for mensagem in mensagens:
        print(f"Cliente: {mensagem}")
        resposta = responder(mensagem)
        if resposta is None:
            print("Agente: Até mais! Obrigada pela preferência.")
            break
        print(f"Agente: {resposta}\n")


def main():
    import sys

    print("=== WhatsApp — Clínica Adalgisa (demo) ===")
    print("Digite 'sair' para encerrar.\n")

    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        conversa_exemplo()
        return

    print("Agente: Oi! Sou a assistente da Clínica Adalgisa. Como posso ajudar?")
    while True:
        mensagem = input("Você: ")
        resposta = responder(mensagem)
        if resposta is None:
            print("Agente: Até mais! Obrigada pela preferência.")
            break
        print(f"Agente: {resposta}\n")


if __name__ == "__main__":
    main()
