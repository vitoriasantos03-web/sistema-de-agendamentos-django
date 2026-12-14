from datetime import date, time

from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import Agendamento


class AgendamentoTestCase(TestCase):
    """Base: cria um usuário e um agendamento para os testes."""

    def setUp(self):
        self.usuario = User.objects.create_user(
            username="vitoria", password="senha-de-teste-123"
        )
        self.agendamento = Agendamento.objects.create(
            nome_cliente="Cliente Teste",
            data=date(2026, 12, 20),
            horario=time(10, 0),
            servico="Corte de Cabelo",
        )
        self.dados_validos = {
            "nome_cliente": "Maria Silva",
            "data": "2026-12-21",
            "horario": "14:00",
            "servico": "Manicure",
        }


class PaginasProtegidasTests(AgendamentoTestCase):
    """Sem login, toda página de agendamento redireciona para /login/."""

    def test_lista_redireciona_para_login_quando_deslogado(self):
        resposta = self.client.get(reverse("listar_agendamentos"))
        self.assertRedirects(
            resposta, f"{reverse('login')}?next={reverse('listar_agendamentos')}"
        )

    def test_agendar_redireciona_para_login_quando_deslogado(self):
        resposta = self.client.get(reverse("agendar"))
        self.assertRedirects(
            resposta, f"{reverse('login')}?next={reverse('agendar')}"
        )

    def test_editar_redireciona_para_login_quando_deslogado(self):
        url = reverse("editar_agendamento", args=[self.agendamento.id])
        resposta = self.client.get(url)
        self.assertRedirects(resposta, f"{reverse('login')}?next={url}")

    def test_excluir_redireciona_para_login_e_nao_exclui_quando_deslogado(self):
        url = reverse("excluir_agendamento", args=[self.agendamento.id])
        resposta = self.client.get(url)
        self.assertRedirects(resposta, f"{reverse('login')}?next={url}")
        self.assertTrue(Agendamento.objects.filter(id=self.agendamento.id).exists())


class LoginLogoutTests(AgendamentoTestCase):
    def test_login_com_credenciais_corretas(self):
        resposta = self.client.post(
            reverse("login"),
            {"username": "vitoria", "password": "senha-de-teste-123"},
        )
        self.assertRedirects(resposta, reverse("listar_agendamentos"))
        # Depois do login, a lista abre normalmente.
        resposta = self.client.get(reverse("listar_agendamentos"))
        self.assertEqual(resposta.status_code, 200)

    def test_login_com_senha_errada_nao_entra(self):
        resposta = self.client.post(
            reverse("login"),
            {"username": "vitoria", "password": "senha-errada"},
        )
        self.assertEqual(resposta.status_code, 200)  # volta para o formulário
        resposta = self.client.get(reverse("listar_agendamentos"))
        self.assertEqual(resposta.status_code, 302)  # continua deslogado

    def test_logout_encerra_a_sessao(self):
        self.client.force_login(self.usuario)
        resposta = self.client.post(reverse("logout"))
        self.assertRedirects(resposta, reverse("login"))
        resposta = self.client.get(reverse("listar_agendamentos"))
        self.assertEqual(resposta.status_code, 302)


class CrudAgendamentoTests(AgendamentoTestCase):
    def setUp(self):
        super().setUp()
        self.client.force_login(self.usuario)

    def test_criar_agendamento(self):
        resposta = self.client.post(reverse("agendar"), self.dados_validos)
        self.assertRedirects(resposta, reverse("listar_agendamentos"))
        self.assertTrue(
            Agendamento.objects.filter(nome_cliente="Maria Silva").exists()
        )

    def test_listar_agendamentos(self):
        resposta = self.client.get(reverse("listar_agendamentos"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Cliente Teste")

    def test_editar_agendamento(self):
        url = reverse("editar_agendamento", args=[self.agendamento.id])
        dados = {
            "nome_cliente": "Cliente Editado",
            "data": "2026-12-20",
            "horario": "11:00",
            "servico": "Barba",
        }
        resposta = self.client.post(url, dados)
        self.assertRedirects(resposta, reverse("listar_agendamentos"))
        self.agendamento.refresh_from_db()
        self.assertEqual(self.agendamento.nome_cliente, "Cliente Editado")
        self.assertEqual(self.agendamento.horario, time(11, 0))

    def test_excluir_agendamento(self):
        url = reverse("excluir_agendamento", args=[self.agendamento.id])
        resposta = self.client.get(url)
        self.assertRedirects(resposta, reverse("listar_agendamentos"))
        self.assertFalse(Agendamento.objects.filter(id=self.agendamento.id).exists())


class ConflitoDeHorarioTests(AgendamentoTestCase):
    def setUp(self):
        super().setUp()
        self.client.force_login(self.usuario)

    def test_criar_em_horario_ocupado_e_rejeitado(self):
        dados = {
            "nome_cliente": "Outro Cliente",
            "data": "2026-12-20",  # mesma data do agendamento existente
            "horario": "10:00",  # mesmo horário
            "servico": "Barba",
        }
        resposta = self.client.post(reverse("agendar"), dados)
        # Formulário inválido: volta para a página (200) e nada é criado.
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(Agendamento.objects.count(), 1)

    def test_banco_impede_dois_agendamentos_no_mesmo_horario(self):
        # Mesmo pulando o formulário, a constraint do banco barra a duplicidade.
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Agendamento.objects.create(
                    nome_cliente="Outro Cliente",
                    data=date(2026, 12, 20),
                    horario=time(10, 0),
                    servico="Barba",
                )

    def test_editar_para_horario_ocupado_e_rejeitado(self):
        outro = Agendamento.objects.create(
            nome_cliente="Segundo Cliente",
            data=date(2026, 12, 20),
            horario=time(15, 0),
            servico="Manicure",
        )
        url = reverse("editar_agendamento", args=[outro.id])
        dados = {
            "nome_cliente": "Segundo Cliente",
            "data": "2026-12-20",
            "horario": "10:00",  # horário já ocupado pelo primeiro
            "servico": "Manicure",
        }
        resposta = self.client.post(url, dados)
        self.assertEqual(resposta.status_code, 200)
        outro.refresh_from_db()
        self.assertEqual(outro.horario, time(15, 0))  # não mudou
