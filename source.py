import discord
import asyncio


client = discord.Client()


@client.event
async def on_ready():
    print(f':white_check_mark:{client.user}')
    print('-'*40)
    print(
    '''
⠀⠀⠀⠀⢀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⣠⠾⠛⠶⣄⢀⣠⣤⠴⢦⡀⠀⠀⠀⠀
⠀⠀⠀⢠⡿⠉⠉⠉⠛⠶⠶⠖⠒⠒⣾⠋⠀⢀⣀⣙⣯⡁⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⢸⡏⠀⠀⢯⣼⠋⠉⠙⢶⠞⠛⠻⣆⠀⠀⠀
⠀⠀⠀⢸⣧⠆⠀⠀⠀⠀⠀⠀⠀⠀⠻⣦⣤⡤⢿⡀⠀⢀⣼⣷⠀⠀⣽⠀⠀⠀
⠀⠀⠀⣼⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⢏⡉⠁⣠⡾⣇⠀⠀⠀
⠀⠀⢰⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠋⠉⠀⢻⡀⠀⠀
⣀⣠⣼⣧⣤⠀⠀⠀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡀⠀⠀⠐⠖⢻⡟⠓⠒
⠀⠀⠈⣷⣀⡀⠀⠘⠿⠇⠀⠀⠀⢀⣀⣀⠀⠀⠀⠀⠿⠟⠀⠀⠀⠲⣾⠦⢤⠀
⠀⠀⠋⠙⣧⣀⡀⠀⠀⠀⠀⠀⠀⠘⠦⠼⠃⠀⠀⠀⠀⠀⠀⠀⢤⣼⣏⠀⠀⠀
⠀⠀⢀⠴⠚⠻⢧⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⠞⠉⠉⠓⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠈⠉⠛⠛⠶⠶⠶⣶⣤⣴⡶⠶⠶⠟⠛⠉⠀⠀⠀\nBIT0 V1 --Creator: gabe scripter: gabe'''
)
    print(f'\n==Boas Vindas{client.user}!| Discord Cloner Server')

    # Servidor que Deseja clonar
    id = int(input("Digite o servidor de Origem(O'que deseja clonar): "))

    # Servidor que deseja injetar
    destinario = int(input('Digite o servidor destinado(Servidor que deseja injetar): '))

    # Objetos dos servidores
    id = client.get_guild(id)
    destinario = client.get_guild(destinario)

    if not id:
        print(':warning: | Servidor não encontrado!')
        await client.close()
        return

    if not destinario:
        print(':x: Servidor de destino não encontrado. Verifique o ID.')
        await client.close()
        return

    pergunta = input("Deseja continuar a ação? [s/n]: ") # Confirmações
    if pergunta == 's' or pergunta=='sim' or pergunta == 'yes' or pergunta=='y':
        print(f"\n:white_check_mark: Clonando: {id.name} | {destinario.name}")
        print('A clonagem do servidor pode levar alguns minutos, aguarde..')
    else:
        print('\nNão foi possivel clonar o servidor. erro: 010') # Avisando Erro
        await client.close()
        return

    for role in id.roles:

        if role.is_default():
            continue
        try:
            await destinario.create_role(
                name=role.name,
                permissions=role.permissions,
                colour=role.colour,
                hoist=role.hoist,
                mentionable=role.mentionable
            )
        except Exception as e:
            print(f'Erro no cargo {role.name}: {e}')


    for categoria in id.categories:
        try:
            cat_new = await destinario.create_category(categoria.name)

            for canal in categoria.channels:
                if isinstance(canal, discord.TextChannel):
                    await destinario.create_text_channel(canal.name, category=cat_new)
                elif isinstance(canal, discord.VoiceChannel):
                    await destinario.create_voice_channel(canal.name, category=cat_new)
                print()
        except Exception as e:
            print()

    for canal in id.channels:
        if canal.category is None:
            try:
                if isinstance(canal, discord.TextChannel):
                    await destinario.create_text_channel(canal.name)
                elif isinstance(canal, discord.VoiceChannel):
                    await destinario.create_voice_channel(canal.name)
                print()
            except Exception as e:
                print()
    try:
        await destinario.edit(name=id.name)
        print(f"   :white_check_mark: Nome: {id.name}")
    except Exception as e:
        print(f"   :warning: Erro ao mudar nome: {e}")

    
    if id.icon:  
        try:
            icon_bytes = await id.icon.read()
            await destinario.edit(icon=icon_bytes)
            print()
        except Exception as e:
            print()
    else:
        print()

    print("\n:white_check_mark: | Clonagem Finalizada com sucesso!")
    input("Clique em 'Enter' para finalizar..")

    await client.close()


token = input('Digite seu "Token" de autenticação: ').strip()
try:
    client.run(token)
except discord.LoginFailure:
    print('Token de autenticação inválido!')
