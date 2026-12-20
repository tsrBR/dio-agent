import unittest

from app_vulnerable import criar_banco as criar_banco_vulneravel, autenticar as autenticar_vulneravel
from app_fixed import criar_banco as criar_banco_corrigido, autenticar as autenticar_corrigido


class TestSQLInjectionDidatico(unittest.TestCase):
    def test_login_legitimo_vulneravel(self):
        db = criar_banco_vulneravel()
        self.assertIsNotNone(autenticar_vulneravel(db, "aluno", "senha123"))

    def test_login_legitimo_corrigido(self):
        db = criar_banco_corrigido()
        self.assertIsNotNone(autenticar_corrigido(db, "aluno", "senha123"))

    def test_entrada_como_dado_nao_burla_consulta_corrigida(self):
        db = criar_banco_corrigido()
        resultado = autenticar_corrigido(db, "' OR '1'='1", "qualquer")
        self.assertIsNone(resultado)


if __name__ == "__main__":
    unittest.main()
