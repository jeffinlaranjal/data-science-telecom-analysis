# Script de análise de latência para Telecomunicações
# Desenvolvido por Jefferson Tome Monteiro Lima

def avaliar_conexao(latencia):
    if latencia < 30:
        return "Excelente (Ideal para aplicações em tempo real)"
    elif 30 <= latencia <= 70:
        return "Boa (Estável para uso geral)"
    else:
        return "Alerta (Necessita otimização de rota)"

# Simulação de dados coletados na Imicro Telecom
testes_ms = [22, 45, 88, 15]

print("--- Relatório de Performance de Rede ---")
for ms in testes_ms:
    status = avaliar_conexao(ms)
    print(f"Latência detectada: {ms}ms | Status: {status}")
