from abc import ABC, abstractmethod
from dataclasses import dataclass


# ==========================================
# MODELO DE NOTIFICACAO
# ==========================================

@dataclass
class Notificacao:
    destinatario: str
    mensagem: str

    def get_mensagem(self):
        return self.mensagem

    def get_destinatario(self):
        return self.destinatario


# ==========================================
# STRATEGY - CANAIS DE NOTIFICACAO
# ==========================================

class CanalNotificacao(ABC):

    @abstractmethod
    def enviar(self, notificacao: Notificacao) -> bool:
        pass


class Email(CanalNotificacao):

    def enviar(self, notificacao: Notificacao) -> bool:
        print("\n--- ENVIO POR EMAIL ---")
        print(f"Destinatario: {notificacao.get_destinatario()}")
        print(f"Mensagem: {notificacao.get_mensagem()}")
        print("Email enviado com sucesso!")
        return True


class SMS(CanalNotificacao):

    def enviar(self, notificacao: Notificacao) -> bool:
        print("\n--- ENVIO POR SMS ---")
        print(f"Destinatario: {notificacao.get_destinatario()}")
        print(f"Mensagem: {notificacao.get_mensagem()}")
        print("SMS enviado com sucesso!")
        return True


class Push(CanalNotificacao):

    def enviar(self, notificacao: Notificacao) -> bool:
        print("\n--- ENVIO POR PUSH ---")
        print(f"Destinatario: {notificacao.get_destinatario()}")
        print(f"Mensagem: {notificacao.get_mensagem()}")
        print("Notificacao Push enviada com sucesso!")
        return True


# ==========================================
# FACTORY METHOD - CRIACAO DOS CANAIS
# ==========================================

class CriadorNotificacao(ABC):

    @abstractmethod
    def criar_canal(self) -> CanalNotificacao:
        pass


class CriadorEmail(CriadorNotificacao):

    def criar_canal(self) -> CanalNotificacao:
        return Email()


class CriadorSMS(CriadorNotificacao):

    def criar_canal(self) -> CanalNotificacao:
        return SMS()


class CriadorPush(CriadorNotificacao):

    def criar_canal(self) -> CanalNotificacao:
        return Push()


# ==========================================
# SERVICO PRINCIPAL
# ==========================================

class ServicoNotificacao:

    def __init__(self, criador: CriadorNotificacao):
        self.criador = criador

    def notificar(self, notificacao: Notificacao) -> bool:
        canal = self.criador.criar_canal()

        resultado = canal.enviar(notificacao)

        if resultado:
            print("\nResultado: notificacao realizada com sucesso.")
        else:
            print("\nResultado: falha no envio da notificacao.")

        return resultado


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def main():

    print("================================")
    print("          NOTIFYHUB")
    print("   Sistema de Notificacao")
    print("================================")

    print("\nEscolha o canal de notificacao:")
    print("1 - Email")
    print("2 - SMS")
    print("3 - Push")

    escolha = input("\nOpcao: ").strip()

    criadores = {
        "1": CriadorEmail,
        "2": CriadorSMS,
        "3": CriadorPush
    }

    if escolha not in criadores:
        print("\nOpcao invalida! Encerrando o programa.")
        return

    destinatario = input("Digite o destinatario: ").strip()
    mensagem = input("Digite a mensagem: ").strip()

    if not destinatario or not mensagem:
        print("\nErro: destinatario e mensagem sao obrigatorios.")
        return

    notificacao = Notificacao(
        destinatario=destinatario,
        mensagem=mensagem
    )

    criador = criadores[escolha]()
    servico = ServicoNotificacao(criador)

    servico.notificar(notificacao)


if __name__ == "__main__":
    main()
