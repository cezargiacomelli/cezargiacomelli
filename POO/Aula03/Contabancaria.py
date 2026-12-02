from Contabancaria import ContaBancaria


class ContaBancaria:
    def __init__(self, titular: str, numero: str, agencia: str = "0001", saldo_inicial: float = 0.0):
        self.titular = titular
        self.numero = numero
        self.agencia = agencia
        self._saldo = saldo_inicial
        self._historico = []

    @property
    def saldo(self) -> float:
        return self._saldo

    def depositar(self, valor: float) -> bool:
        if valor <= 0:
            print("Valor de depósito deve ser maior que zero.")
            return False

        self._saldo += valor
        self._registrar_transacao("Depósito", valor)
        return True

    def sacar(self, valor: float) -> bool:
        if valor <= 0:
            print("Valor de saque deve ser maior que zero.")
            return False
        if valor > self._saldo:
            print("Saldo insuficiente para realizar o saque.")
            return False

        self._saldo -= valor
        self._registrar_transacao("Saque", -valor)
        return True

    def _registrar_transacao(self, tipo: str, valor: float) -> None:
        self._historico.append({
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "tipo": tipo,
            "valor": valor,
        })

    def exibir_extrato(self) -> None:
        print(f"\n=== EXTRATO | Ag: {self.agencia} | Conta: {self.numero} ===")
        print(f"Titular: {self.titular}")
        if not self._historico:
            print("Nenhuma movimentação registrada.")
        else:
            for item in self._historico:
                sinal = "+" if item["valor"] >= 0 else "-"
                valor_abs = abs(item["valor"])
                print(f"{item['data']} | {item['tipo']:<8} | {sinal} R$ {valor_abs:,.2f}")
        print(f"Saldo atual: R$ {self._saldo:,.2f}\n")


# Exemplo de uso
if __name__ == "__main__":
    conta = ContaBancaria(titular="Ana Souza", numero="12345-6", saldo_inicial=500.0)
    conta.depositar(250.0)
    conta.sacar(120.0)
    conta.exibir_extrato()
