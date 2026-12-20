# Fundamentos de segurança da informação

Este arquivo fornece conceitos para apoiar análises defensivas. A aplicação prática depende do contexto, do ativo e do impacto para o negócio.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** fraqueza em software, hardware, processo ou configuração que pode ser explorada.
- **Ameaça:** circunstância ou agente capaz de causar dano, intencionalmente ou não.
- **Exploração:** uso de uma vulnerabilidade para violar uma propriedade de segurança.
- **Risco:** combinação da probabilidade de um evento e das consequências caso ocorra.
- **Controle:** medida preventiva, detectiva ou corretiva que reduz probabilidade ou impacto.
- **Risco residual:** risco que permanece após a aplicação dos controles.

Não confunda vulnerabilidade com incidente: a primeira é uma fraqueza; o segundo é um evento que compromete ou ameaça a segurança.

## Tríade CID

- **Confidencialidade:** somente pessoas, sistemas e processos autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos, completos e protegidos contra alteração indevida.
- **Disponibilidade:** informações e serviços permanecem acessíveis quando necessários.

Um mesmo achado pode afetar mais de uma propriedade. Exemplo: SQL Injection pode permitir leitura indevida (confidencialidade), alteração (integridade) ou, em certas condições, indisponibilidade.

## Avaliação de risco

Avalie impacto e probabilidade separadamente. Considere sensibilidade dos dados, exposição, privilégios necessários, facilidade de exploração, controles existentes, alcance e consequências operacionais/legais/reputacionais.

A severidade deve vir acompanhada de justificativa. CVSS pode complementar a análise técnica, mas não substitui o contexto de negócio.

## Boas práticas

- Princípio do menor privilégio.
- Defesa em profundidade.
- Secure by default e configurações seguras.
- Validação de entrada e codificação de saída conforme o contexto.
- Consultas parametrizadas para acesso a banco de dados.
- Autenticação forte e autorização no servidor.
- Gestão segura de segredos; nunca versionar credenciais.
- Atualização de dependências e correções de segurança.
- Logs úteis, protegidos e sem segredos/dados sensíveis desnecessários.
- Backups testados e plano de recuperação.
- Revisão de código, testes automatizados e análise de dependências.
- Segmentação, monitoramento e resposta a incidentes.

## SQL Injection

Ocorre quando dados controlados pelo usuário são incorporados à instrução SQL como sintaxe, em vez de serem tratados como valores. A defesa primária é usar consultas parametrizadas/prepared statements. Não confie apenas em filtros por caracteres ou listas de bloqueio.

## Referências conceituais

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- CWE-89 — Improper Neutralization of Special Elements used in an SQL Command: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK: https://attack.mitre.org/

ATT&CK é uma base de conhecimento de táticas e técnicas observadas em atividades adversárias. Não force um mapeamento ATT&CK para toda vulnerabilidade; CWE e OWASP frequentemente são classificações mais apropriadas para falhas de aplicação.
