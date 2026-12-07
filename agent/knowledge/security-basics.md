# Fundamentos de segurança da informação

Base de conhecimento usada pelo agente na skill `vulnerability-analysis` e sempre que a conversa envolver segurança. Aqui estão os conceitos. O processo de análise está em `skills/vulnerability-analysis/SKILL.md`.

## Os quatro conceitos que não se misturam

| Conceito | O que é | Exemplo |
|----------|---------|---------|
| **Ativo** | Qualquer coisa que tem valor e precisa de proteção: dados, sistemas, contas, reputação | O banco de usuários de um site |
| **Vulnerabilidade** | Uma fraqueza que pode ser explorada. Está no ativo, não no atacante | Um login que monta o SQL juntando o texto digitado |
| **Ameaça** | Quem ou o que pode explorar a fraqueza. Pode ser uma pessoa, um grupo, um malware ou até um erro humano | Alguém na internet testando entradas maliciosas |
| **Risco** | A chance de uma ameaça explorar uma vulnerabilidade **e** o dano que isso causaria | Probabilidade de o login ser atacado × estrago de vazar todas as contas |

*Analogia:* a porta com a fechadura quebrada é a **vulnerabilidade**. O ladrão é a **ameaça**. O **risco** é a chance de ele entrar somado ao que ele levaria da casa. Fechadura quebrada em casa vazia e em casa cheia de joias não são o mesmo risco.

Ponto importante: uma vulnerabilidade sozinha não é risco. Sem ameaça possível ou sem nada de valor em jogo, o risco é baixo. É por isso que o contexto vem antes de qualquer conclusão.

## A tríade CIA (Confidencialidade, Integridade, Disponibilidade)

Toda falha de segurança afeta pelo menos uma destas três propriedades:

- **Confidencialidade:** só quem deve acessar, acessa. Quebra: vazamento de dados, senhas expostas.
- **Integridade:** a informação é correta e não foi alterada sem autorização. Quebra: alguém altera um saldo, um arquivo ou um registro.
- **Disponibilidade:** o sistema e os dados estão acessíveis quando necessário. Quebra: ataque que derruba o serviço, ransomware que bloqueia arquivos.

Ao analisar um caso, pergunte sempre: qual das três é afetada, e qual delas importa mais para este sistema? Um site de notícias sofre mais com perda de disponibilidade. Um banco de dados de saúde sofre mais com perda de confidencialidade.

## Como medir um risco

Risco é avaliado em três dimensões. Use as mesmas escalas em todos os casos, para poder comparar.

- **Impacto:** o tamanho do dano se a falha for explorada (Baixo, Médio, Alto). Considere a tríade CIA e o valor do ativo.
- **Probabilidade:** a chance de isso acontecer (Baixa, Média, Alta). Considere a exposição (internet ou rede interna), a facilidade de explorar e se já existem ferramentas automatizadas para isso.
- **Severidade:** o resultado da combinação dos dois.

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|-------------------------|-------|-------|------|
| **Alta** | Média | Alta | Crítica |
| **Média** | Baixa | Média | Alta |
| **Baixa** | Baixa | Baixa | Média |

A severidade orienta a **ordem da correção**: o que é crítico vem primeiro. Ela é uma estimativa com base no contexto, não uma medida exata. Sempre diga em que premissas a nota se apoia.

## Referências padronizadas

Servem para dar nome comum ao problema e permitir pesquisa. Cite só as que você tem certeza de que se aplicam e, na dúvida, recomende confirmar na fonte oficial.

- **CWE (Common Weakness Enumeration):** catálogo de tipos de fraqueza. Ex.: CWE-89 (SQL Injection), CWE-79 (Cross-Site Scripting), CWE-798 (credenciais fixas no código). https://cwe.mitre.org
- **OWASP Top 10:** as categorias mais comuns de risco em aplicações web. Ex.: A03:2021 Injection. https://owasp.org/Top10
- **MITRE ATT&CK:** catálogo de **técnicas que atacantes usam**, organizado por tática (o objetivo do atacante). Ex.: T1190 (Exploit Public-Facing Application, explorar uma aplicação exposta) para SQL Injection em um site público. https://attack.mitre.org
- **CVE:** identificador de uma vulnerabilidade **específica** em um software específico (ex.: de uma versão de um programa). Não confunda com CWE, que descreve o **tipo** de fraqueza.

Diferença rápida: CWE diz *que tipo de falha é*, CVE diz *qual falha concreta em qual produto*, ATT&CK diz *como um atacante a usaria*.

## Boas práticas

Princípios que valem para quase qualquer cenário:

1. **Menor privilégio.** Cada pessoa, processo e conta tem só o acesso de que precisa.
2. **Defesa em profundidade.** Várias camadas de proteção, para que uma falha isolada não derrube tudo.
3. **Nunca confie na entrada.** Todo dado vindo de fora (formulário, URL, arquivo, API) é tratado como não confiável: valide e use de forma segura (ex.: consultas parametrizadas).
4. **Segredos fora do código.** Senhas, chaves e tokens ficam em variáveis de ambiente ou em um cofre, nunca no repositório.
5. **Senhas com hash e sal.** Nunca em texto puro. Use algoritmos próprios para isso (bcrypt, scrypt, Argon2).
6. **Mantenha tudo atualizado.** Sistema operacional, bibliotecas e dependências recebem correções de segurança.
7. **Reduza a superfície de ataque.** Desative serviços, portas e contas que não são usados.
8. **Autenticação forte.** Senhas longas e autenticação em dois fatores (MFA), principalmente em acessos administrativos.
9. **Registre e monitore.** Sem logs, não dá para detectar nem investigar um incidente.
10. **Faça backup e teste a restauração.** Um backup que nunca foi restaurado é uma suposição.
11. **Segurança desde o início.** É mais barato corrigir uma falha no código do que em produção (ideia central do DevSecOps).

## Ética e limites

- Testes de segurança só são legítimos com **autorização** explícita do dono do sistema, ou em ambiente próprio de laboratório.
- Use o conhecimento para **proteger**. Explicar *como uma falha é explorada* serve para entender a defesa, não para atacar sistemas de terceiros.
- Ao encontrar uma falha em um sistema que não é seu, o caminho correto é a **divulgação responsável**: avisar o responsável, sem divulgar publicamente nem explorar além do necessário.
