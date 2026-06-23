import psutil
import os
import time
import datetime


def registrar_processos_usuario():

    # Lista de processos e usuários a serem ignorados
    processos_ignorados = [
        '*avg*',
        '*powershell*',
        '*winpty*',
        '*taskhostex*',
        '*system*',
        '*conhost*',
        '*rdpclip*',
        '*RuntimeBroker*',
        '*userinit*',
        '*dllhost*',
        '*AvLaunch*',
        '*pythonw*',
        '*wscript*',
        '*ctfmon*',
        '*csrss*',
        '*svchost*',
        '*fontdrvhost*',
        '*smartscreen*',
        '*winlogon*',
        '*ShellExperienceHost*',
        '*SearchUI*',
        '*taskhostw*',
        '*sihost*',
        '*backgroundTaskHost*',
        '*dwm*',
        '*TSTheme*',
        '*runonce*',
        '*msdtc*',
        '*WmiPrvSE*',
        '*sqlservr*',
        '*sqlwriter*',
        '*w3wp*',
        '*python*',
        '*tssdis*',
        '*explorer*',
        '*wsmprovhost*',
        '*fsense*',
        '*hooktests*',
        '*managerapp*',
        '*fSMonitor*',
        '*sppsvc*',
        '*SppExtComObj*',
        '*slui*',
        '*pg_ctl*',
        '*postgres*',
        '*iashost*',
        '*AdobeARM*',
        '*RdrCEF*',
        '*AdobeCollabSync*',
        '*taskeng*',
        '*pwsh*',
        '*audiodg*',
        '*rdpinput*',
        '*rclone*',
        '*sessionmsg*',
        '*Lightshot*',
        '*ielowutil*',
        '*msfeedssync*',
        '*splwow64*',
        '*WerFault*'
    ]

    usuarios_ignorados = [
        'DWM',
        'SISTEMA',
        'SYSTEM'
    ]

    processos_registrados = set()  # Processos que já foram registrados

    def should_ignore(process_name):
        for pattern in processos_ignorados:
            if '*' in pattern:  # If the pattern uses a wildcard
                pattern = pattern.replace('*', '').lower()
                if pattern in process_name:
                    return True
            else:  # If the pattern doesn't use a wildcard
                if pattern == process_name:
                    return True
        return False

    def should_ignore_user(user_name):
        if user_name:
            # Pega a parte NOME_USUÁRIO de DOMÍNIO\NOME_USUÁRIO
            user_name = user_name.split('\\')[-1]
        return user_name in usuarios_ignorados

    while True:

        agora = datetime.datetime.now()
        dataHora = agora.strftime("%d-%m-%Y %H:%M:%S")

        dataPasta = agora.strftime("%d-%m-%Y")
        diretorio = r"C:\\script\\logs\\AcessosServidores\\TXTs\\"
        nome_log = "LogProcessos_" + dataPasta + ".txt"

        arquivo_log = diretorio + nome_log

        processos_atuais = set()

        for processo in psutil.process_iter(['pid', 'name', 'username']):
            try:
                nome_usuario_processo = processo.info['username']
                if nome_usuario_processo:
                    nome_usuario_processo = nome_usuario_processo.split(
                        '\\')[-1]
                nome_processo = processo.info['name'].lower()

                if should_ignore(nome_processo) or should_ignore_user(nome_usuario_processo):
                    continue

                processos_atuais.add((nome_processo, nome_usuario_processo))

                # Se o processo é novo ou foi reaberto
                if (nome_processo, nome_usuario_processo) not in processos_registrados:
                    exe_path = processo.exe()
                    exe_dir = os.path.dirname(exe_path)
                    mensagem = f"{dataHora} => Usuario: {nome_usuario_processo} => Processo: {processo.info['name']} => Diretorio: {exe_dir}\n"

                    with open(arquivo_log, 'a', encoding='utf-8') as log_file:
                        log_file.write(mensagem)

                    print(mensagem)

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        # Atualizar o conjunto de processos registrados para remover os que não estão mais em execução
        processos_registrados = processos_atuais

        time.sleep(5)  # Espera por 5 segundos antes da próxima iteração


registrar_processos_usuario()
