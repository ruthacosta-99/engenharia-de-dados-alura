from dados import vagas


# ========================================
# RESUMO DAS VAGAS
# ========================================

resumo = input("Deseja ver o resumo das vagas? (s/n): ").strip().lower()

if resumo == "s":
    n_vagas = len(vagas)

    vaga_remota = 0
    vaga_presencial = 0

    maior_salario = 0
    menor_salario = 0
    empresa_maior_salario = ""
    empresa_menor_salario = ""

    soma_salario = 0
    n_candidatos = 0

    contagem_tecnologias = {}

    for vaga in vagas:

        # Modalidade
        if vaga["remoto"] == True:
            vaga_remota += 1
        else:
            vaga_presencial += 1

        # Salários
        soma_salario += vaga["salario"]

        if vaga["salario"] > maior_salario:
            maior_salario = vaga["salario"]
            empresa_maior_salario = vaga["empresa"]

        if vaga["salario"] < menor_salario or menor_salario == 0:
            menor_salario = vaga["salario"]
            empresa_menor_salario = vaga["empresa"]

        # Candidatos
        n_candidatos += vaga["candidatos"]

        # Tecnologias
        for tecnologia in vaga["tecnologias"]:
            if tecnologia in contagem_tecnologias:
                contagem_tecnologias[tecnologia] += 1
            else:
                contagem_tecnologias[tecnologia] = 1

    porcentagem_remota = (vaga_remota / n_vagas) * 100

    # Exibição do resumo
    print()
    print("📊 RESUMO DAS VAGAS")
    print("--------------------")
    print(f"Total de vagas: {n_vagas}")
    print(f"Vagas remotas: {vaga_remota}")
    print(f"Vagas presenciais: {vaga_presencial}")
    print(f"Porcentagem de vagas remotas: {porcentagem_remota:.2f}%")

    print()
    print("💰 SALÁRIOS")
    print("--------------------")
    print(f"Salário médio: R${soma_salario / n_vagas:.2f}")
    print(f"Maior salário: R${maior_salario:.2f}")
    print(f"Menor salário: R${menor_salario:.2f}")
    print(f"Empresa com maior salário: {empresa_maior_salario}")

    print()
    print("👥 CANDIDATOS")
    print("--------------------")
    print(f"Total de candidatos: {n_candidatos}")
    print(f"Média de candidatos por vaga: {n_candidatos / n_vagas:.2f}")

    print()
    print("💻 TECNOLOGIAS")
    print("--------------------")

    maior_tecnologia = ""
    maior_quantidade = 0

    for tecnologia, quantidade in contagem_tecnologias.items():
        porcentagem = (quantidade / n_vagas) * 100

        print(
            f"{tecnologia}: {quantidade}, "
            f"que corresponde a {porcentagem:.2f}% das vagas"
        )

        if quantidade > maior_quantidade:
            maior_quantidade = quantidade
            maior_tecnologia = tecnologia

    porcentagem_maior_tecnologia = (maior_quantidade / n_vagas) * 100

    print(
        f"\nA tecnologia mais requisitada é: {maior_tecnologia} "
        f"com {maior_quantidade} vagas, que corresponde a "
        f"{porcentagem_maior_tecnologia:.2f}% das vagas."
    )

else:
    print("\nResumo das vagas não será exibido.")


# ========================================
# BUSCADOR DE VAGAS
# ========================================

procura = input("\nDeseja procurar vagas específicas? (s/n): ").strip().lower()

while procura == "s":

    print()
    print("🔎 BUSCADOR DE VAGAS")
    print("--------------------")
    print("1 - Empresa")
    print("2 - Cargo")
    print("3 - Tecnologia")
    print("4 - Modalidade (remoto/presencial)")

    filtro_vagas = input("\nComo você deseja filtrar suas vagas? ")

    contador = 0

    # ========================================
    # FILTRO POR EMPRESA
    # ========================================

    if filtro_vagas == "1":
        empresa = input("Digite o nome da empresa: ").strip()

        for vaga in vagas:
            if empresa.lower() == vaga["empresa"].lower():
                contador += 1

                print()
                print(f"VAGA {contador}")
                print("--------------------")
                print(f"Empresa: {vaga['empresa']}")
                print(f"Cargo: {vaga['cargo']}")
                print(f"Salário: R${vaga['salario']:.2f}")
                print(f"Tecnologias: {', '.join(vaga['tecnologias'])}")
                print(f"Remoto: {'Sim' if vaga['remoto'] else 'Não'}")
                print(f"Candidatos: {vaga['candidatos']}")
                print("--------------------")

        if contador == 0:
            print("\nNenhuma vaga encontrada para essa empresa.")

    # ========================================
    # FILTRO POR CARGO
    # ========================================

    elif filtro_vagas == "2":
        cargo = input("Digite o nome do cargo: ").strip()

        for vaga in vagas:
            if cargo.lower() == vaga["cargo"].lower():
                contador += 1

                print()
                print(f"VAGA {contador}")
                print("--------------------")
                print(f"Empresa: {vaga['empresa']}")
                print(f"Cargo: {vaga['cargo']}")
                print(f"Salário: R${vaga['salario']:.2f}")
                print(f"Tecnologias: {', '.join(vaga['tecnologias'])}")
                print(f"Remoto: {'Sim' if vaga['remoto'] else 'Não'}")
                print(f"Candidatos: {vaga['candidatos']}")
                print("--------------------")

        if contador == 0:
            print("\nNenhuma vaga encontrada para esse cargo.")

    # ========================================
    # FILTRO POR TECNOLOGIA
    # ========================================

    elif filtro_vagas == "3":
        tecnologia = input("Digite o nome da tecnologia: ").strip()

        for vaga in vagas:
            for tecnologia_vaga in vaga["tecnologias"]:

                if tecnologia.lower() == tecnologia_vaga.lower():
                    contador += 1

                    print()
                    print(f"VAGA {contador}")
                    print("--------------------")
                    print(f"Empresa: {vaga['empresa']}")
                    print(f"Cargo: {vaga['cargo']}")
                    print(f"Salário: R${vaga['salario']:.2f}")
                    print(f"Tecnologias: {', '.join(vaga['tecnologias'])}")
                    print(f"Remoto: {'Sim' if vaga['remoto'] else 'Não'}")
                    print(f"Candidatos: {vaga['candidatos']}")
                    print("--------------------")

        if contador == 0:
            print("\nNenhuma vaga encontrada para essa tecnologia.")

    # ========================================
    # FILTRO POR MODALIDADE
    # ========================================

    elif filtro_vagas == "4":
        modalidade = input(
            "A vaga deve ser remota? (s/n): "
        ).strip().lower()

        while modalidade != "s" and modalidade != "n":
            print("Opção inválida.")
            modalidade = input(
                "A vaga deve ser remota? (s/n): "
            ).strip().lower()

        if modalidade == "s":
            modalidade = True
        else:
            modalidade = False

        for vaga in vagas:
            if vaga["remoto"] == modalidade:
                contador += 1

                print()
                print(f"VAGA {contador}")
                print("--------------------")
                print(f"Empresa: {vaga['empresa']}")
                print(f"Cargo: {vaga['cargo']}")
                print(f"Salário: R${vaga['salario']:.2f}")
                print(f"Tecnologias: {', '.join(vaga['tecnologias'])}")
                print(f"Remoto: {'Sim' if vaga['remoto'] else 'Não'}")
                print(f"Candidatos: {vaga['candidatos']}")
                print("--------------------")

        if contador == 0:
            print("\nNenhuma vaga encontrada.")

    else:
        print("\nFiltro incorreto.")

    # Pergunta se deseja fazer outra busca
    procura = input(
        "\nDeseja utilizar outro filtro? (s/n): "
    ).strip().lower()


print("\nBusca encerrada.")