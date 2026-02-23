🔐 Sistema de Autenticação Dinâmico (Python)

Este projeto é um simulador de login que demonstra o uso avançado da estrutura while-else no Python, focado em segurança de entrada de dados e controle de fluxo.
✨ Novidades desta Versão

    Configuração On-the-fly: O usuário mestre define as credenciais no momento da execução.

    Privacidade Total: Implementação da biblioteca getpass para que as senhas não sejam exibidas no terminal durante a digitação.

🛠️ Como Funciona?

    Fase de Setup: O programa solicita um nome de usuário e uma senha para servirem de base.

    Fase de Login: O sistema abre um ciclo de 3 tentativas.

    Lógica Interna: * Se o login for bem-sucedido: O comando break é disparado e o bloco else é ignorado.

        Se as tentativas esgotarem: O loop termina naturalmente e o bloco else executa a mensagem de bloqueio.

🚀 Como Executar

Certifique-se de ter o Python 3 instalado.

    Baixe o arquivo sistema_login.py.

    Abra o terminal ou CMD na pasta do arquivo.

    Execute:
    Bash

    python sistema_login.py

    ⚠️ Nota de Compatibilidade: O recurso de "senha invisível" (getpass) funciona melhor se executado diretamente no terminal do sistema (Windows CMD, PowerShell, Terminal do Mac/Linux) em vez de consoles internos de algumas IDEs.

📄 Licença

Este projeto está licenciado sob a Licença MIT - sinta-se à vontade para usar, modificar e distribuir!
