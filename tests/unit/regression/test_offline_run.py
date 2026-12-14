"""Os cenários de Produtos e Entregas, linha a linha, pelo executor de verdade, contra telas falsas calculadas da planilha falsa.

Cenário:
- cada cenário de Produtos e de Entregas passa quando a tela mostra o que a planilha diz;
- o mesmo cenário com um valor mudado no texto reprova no valor mudado;
- uma tela que mostra outra coisa reprova.
"""

import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

REGRESSION = Path(__file__).parents[2] / "regression"
SCENARIOS = {s["id"]: s for s in json.loads((Path(__file__).parent / "fixtures" / "scenarios.json").read_text(encoding="utf-8"))}
PRODUCTS = ["MCBDD-2", "MCBDD-3", "MCBDD-4", "MCBDD-5", "MCBDD-6", "MCBDD-11", "MCBDD-12", "MCBDD-14", "MCBDD-15", "MCBDD-22"]
DELIVERIES = ["MCBDD-24", "MCBDD-25", "MCBDD-26", "MCBDD-27", "MCBDD-28", "MCBDD-29", "MCBDD-30", "MCBDD-39"]


class App:
    """O app que as frases enxergam: só o que elas perguntam fora das funções de tela."""

    recorder = None

    def __init__(self, ui):
        self.ui = ui

    def ids(self):
        return {"deliveries.no_pendent"} if self.ui.screen == "deliveries" and not self.ui.pending() else set()

    def text_of(self, auto_id):
        return "Sem nenhuma pendência"

    def dialogs(self):
        return []

    def shot(self, path):
        Path(path).write_bytes(b"png")
        return (10, 10)

    def set_date(self, auto_id, value):
        self.ui.day = value
        return value

    def until(self, condition, seconds=0):
        return bool(condition())

    def click(self, auto_id):
        pass


class Ui:
    """As telas de Produtos e Entregas, calculadas da planilha falsa como o app calcula."""

    def __init__(self, world):
        self.world, self.screen, self.period, self.day, self.clipboard = world, "", ("", ""), "", ""

    def rows(self):
        return self.world.between(*self.period) if self.screen == "products" else self.world.between(self.day, self.day)

    def pending(self):
        return [r for r in self.rows() if self.world.to_pay(r) > 0]

    def table(self):
        found = self.world.products(*self.period)
        for row in self.rows():
            for quantity, name in re.findall(r"(\d+) (\w+)", row["outro espec."]):
                found[name] = found.get(name, 0) + int(quantity)
        return found

    def report(self):
        a, b = self.period
        return f"Entre {a} e {b} há {len(self.rows())} pedido(s)\n" + "".join(f"{q} -> {n}\n" for n, q in self.table().items())

    def deliveries_report(self):
        kinds = self.chart()
        lines = [f'{r["pedido"]} -> {r["nome comprador"]} | {r["modalidade"]} | {r["tel"]}' for r in self.pending()]
        return f"Para o dia {self.day[:6]}{self.day[8:]} temos: {len(self.rows())} pedido(s)\n" + "".join(f"{k} = {v}\n" for k, v in kinds.items()) + "\n".join(lines)

    def chart(self):
        kinds = {}
        for r in self.rows():
            kinds[r["modalidade"]] = kinds.get(r["modalidade"], 0) + 1
        return kinds


@pytest.fixture
def run(monkeypatch, tmp_path):
    sys.path[:0] = [str(REGRESSION / "engine"), str(REGRESSION)]
    import layout
    import plan
    import runner
    from steps import common, deliveries, products, world

    dictionary = layout.dictionary(REGRESSION)
    ui = Ui(world)
    app = App(ui)
    saved = tmp_path / "resumo.txt"

    def set_period(_app, a, b):
        ui.period = (a, b)
        return {"date_start": a, "date_end": b}

    def screen(name):
        def open_screen(_app):
            ui.screen = name
        return open_screen

    def cards(_app):
        if ui.screen == "deliveries":
            return {"total": len(ui.rows()), "pending": len(ui.pending()), "carriers": len(ui.chart())}
        return {"orders": len(ui.rows()), "items": sum(ui.table().values()), "products": len(ui.table())}

    def copied(_app, button):
        ui.clipboard = ui.report()
        return ui.clipboard

    def choose_file(_app, path):
        saved.write_text(ui.report(), encoding="utf-8")

    def day_groups(_app):
        days = {}
        for r in ui.rows():
            orders, items = days.get(r["data"], (0, 0))
            days[r["data"]] = (orders + 1, items + sum(q for _, q in world.items(r)))
        return days

    def order_groups(_app):
        return {r["pedido"]: {"delivery": r["modalidade"], "phone": r["tel"], "units": dict(world.items(r))} for r in ui.rows()}

    def pending_rows(_app, carrier=False):
        return [{"order": r["pedido"], "name": r["nome comprador"], "phone": r["tel"], "value": "R$ " + f'{world.to_pay(r):.2f}'.replace(".", ","), "carrier": r["modalidade"]} for r in ui.pending()]

    for module, names in {products: {"open_products": screen("products"), "set_period": set_period, "query": lambda _app: None, "cards": cards, "table_rows": lambda _app: ui.table(),
                                     "total_geral": lambda _app: {"total": sum(ui.table().values())}, "day_groups": day_groups, "order_groups": order_groups,
                                     "open_tab": lambda *_: None, "copied": copied, "choose_file": choose_file, "SAVED": saved, "FILES": tmp_path},
                          deliveries: {"open_deliveries": screen("deliveries"), "query_day": lambda _app, day: ui.__setattr__("day", day) or day, "consult": lambda _app: None,
                                       "cards": cards, "chart": lambda _app: ui.chart(), "pending_rows": pending_rows,
                                       "copy_report": lambda _app: (setattr(ui, "clipboard", ui.deliveries_report()), ui.clipboard)[1]},
                          common: {"current_screen": lambda _app: ui.screen}}.items():
        for name, value in names.items():
            monkeypatch.setattr(module, name, value)

    def play(text, scenario_id="MCBDD-X"):
        lines, problems = dictionary.read(text)
        assert problems == []
        ui.screen = {"products-empty": "products", "deliveries-empty": "deliveries"}[plan.derive(lines)[0]["start"]]  # the state the runner resets the app to
        ctx = runner.Context(app, {"id": scenario_id}, lines, [], tmp_path, ())
        for index in range(len(lines)):
            ctx.run_line(index)
        return ctx.steps

    return play


@pytest.mark.parametrize("scenario_id", PRODUCTS + DELIVERIES)
def test_the_scenario_passes_when_the_screens_show_what_the_sheet_says(run, scenario_id):
    steps = run(SCENARIOS[scenario_id]["text"])

    assert [s["error"] for s in steps] == [""] * len(steps)
    assert all(s["checks"] for s in steps if s["kind"] != "quando")


@pytest.mark.parametrize(("scenario_id", "old", "new"), [
    ("MCBDD-2", "3 pedidos", "4 pedidos"),
    ("MCBDD-3", "Pirulito 25", "Pirulito 26"),
    ("MCBDD-4", "62 itens", "63 itens"),
    ("MCBDD-11", "08/12 mostra 2 pedidos", "08/12 mostra 3 pedidos"),
    ("MCBDD-12", "90003,0, com", "90004,0, com"),
    ("MCBDD-22", "somam 80", "somam 81"),
    ("MCBDD-24", "Retirada 2, Sedex 2", "Retirada 3, Sedex 2"),
    ("MCBDD-26", "a de R$ 0,01", "a de R$ 0,02"),
    ("MCBDD-27", "Cliente Dois", "Cliente Três"),
    ("MCBDD-28", "pendentes são 1", "pendentes são 2"),
])
def test_a_value_changed_in_the_text_fails_on_that_value(run, scenario_id, old, new):
    text = SCENARIOS[scenario_id]["text"]
    assert old in text

    steps = run(text.replace(old, new))

    assert any(not c["ok"] for s in steps for c in s["checks"])
    assert [s["n"] for s in steps if not s["ok"]]


def test_a_dado_that_lies_about_the_sheet_fails_the_step(run):
    steps = run(SCENARIOS["MCBDD-28"]["text"].replace("1 deles pendente", "2 deles pendente"))

    assert not steps[0]["ok"] and "[2, 2]" in steps[0]["error"].replace("'", "")


META = ["MCBDD-62", "MCBDD-63", "MCBDD-64", "MCBDD-65", "MCBDD-66", "MCBDD-67", "MCBDD-68", "MCBDD-70", "MCBDD-74", "MCBDD-76", "MCBDD-83"]
MOTIVES = {"down": "Não foi possível falar com a Meta. Tente novamente em instantes.", "refuse": "A Meta recusou o envio deste pedido."}


class MetaUi:
    """A tela Meta e a Meta simulada, com as regras que o app tem para cada pedido."""

    def __init__(self, world, today, short):
        self.world, self.today, self.short = world, today, short
        self.view, self.control, self.posts, self.dialog, self.sent, self.refused = None, {}, [], [], set(), set()

    def open(self):
        self.view = None

    def search(self, number):
        if self.control.get("sheets") == "drop":
            self.view, self.dialog = None, ["Erro DS06 | A conexão com a planilha caiu"]
            return
        row = self.world.order(number)
        age = self.world.paid_days_ago(row)
        if number in self.sent or row["meta status"] == "Enviado":
            notice = f"Já enviado para a Meta em {row['meta dt envio'] or self.short(self.today())}"
            self.view = {"notice": notice if row["meta dt envio"] else f"Enviado para a Meta em {self.short(self.today())}", "note": None, "can": False, "label": None}
        elif number in self.refused:
            self.view = {"notice": "A Meta recusou este pedido", "note": None, "can": False, "label": "Enviar"}
        elif age is None:
            self.view = {"notice": "Sem data do 1º pagamento — não é possível enviar", "note": None, "can": False, "label": "Enviar"}
        elif age > 7:
            self.view = {"notice": f"Fora do prazo da Meta — pagamento em {self.short(self.today() - __import__('datetime').timedelta(days=age))}, limite de 7 dias", "note": None, "can": False, "label": "Enviar"}
        elif not row["tel"] and not row["email"]:
            self.view = {"notice": "Sem telefone e sem e-mail — não é possível enviar", "note": None, "can": False, "label": "Enviar"}
        else:
            self.view = {"notice": "Pronto para enviar", "note": None, "can": True, "label": "Enviar"}

    def send(self, number, double):
        row, mode = self.world.order(number), self.control.get("meta")
        if row["total"] == "0,00":
            self.view = {"notice": "Não foi possível enviar", "note": "Valor total zerado — pedido provavelmente cancelado", "can": True, "label": "Enviar"}
        elif mode in MOTIVES:
            if mode == "refuse":
                self.refused.add(number)
            self.view = {"notice": "Não foi possível enviar", "note": MOTIVES[mode], "can": True, "label": "Enviar"}
        else:
            self.posts.append({"order": number.replace(",", "-"), "event_name": "Purchase", "user_data": self.world.meta_keys(row)})
            self.sent.add(number)
            self.view = {"notice": f"Enviado para a Meta em {self.short(self.today())}", "note": None, "can": False, "label": None}


@pytest.fixture
def run_meta(monkeypatch, tmp_path):
    sys.path[:0] = [str(REGRESSION / "engine"), str(REGRESSION)]
    import layout
    import runner
    from netmock import today
    from screens_meta import short
    from steps import common, meta, world

    dictionary = layout.dictionary(REGRESSION)
    ui = MetaUi(world, today, short)
    app = App(ui)
    app.ids = lambda: {"meta.empty_state"} if ui.view is None else {"meta.notice"}
    app.dialogs = lambda: ui.dialog

    names = {"open_meta": lambda _app: ui.open(), "search": lambda _app, n: ui.search(n), "send": lambda _app, double=False: ui.send(current[0], double),
             "notice": lambda _app: ui.view and ui.view["notice"], "note": lambda _app: ui.view and ui.view["note"], "can_send": lambda _app: bool(ui.view and ui.view["can"]),
             "send_label": lambda _app: ui.view and ui.view["label"], "current_screen": lambda _app: "meta", "wait_dialog": lambda _app, text, seconds=0: ui.dialog[0].split(" | "),
             "settle_posts": lambda _app, n, seconds=0: ui.posts, "meta_posts": lambda: ui.posts,
             "SIMULATION": SimpleNamespace(control=lambda **kw: ui.control.update(kw))}
    current = [None]
    real_search = names["search"]
    names["search"] = lambda _app, n: (current.__setitem__(0, n), real_search(_app, n))[1]
    for name, value in names.items():
        monkeypatch.setattr(meta, name, value)
    monkeypatch.setattr(common, "current_screen", lambda _app: "meta")

    def play(text):
        lines, problems = dictionary.read(text)
        assert problems == []
        ctx = runner.Context(app, {"id": "MCBDD-X"}, lines, [], tmp_path, ())
        for index in range(len(lines)):
            ctx.run_line(index)
        return ctx.steps

    return play


@pytest.mark.parametrize("scenario_id", META)
def test_the_meta_scenario_passes_when_the_screen_and_the_simulated_meta_do_what_the_app_does(run_meta, scenario_id):
    text = SCENARIOS[scenario_id]["text"]
    steps = run_meta(text)

    assert [s["error"] for s in steps] == [""] * len(steps)
    assert all(s["checks"] for s in steps if s["kind"] != "quando")


@pytest.mark.parametrize(("scenario_id", "old", "new"), [
    ("MCBDD-62", "Enviado para a Meta", "Enviado para o Meta"),
    ("MCBDD-63", "05/12/2026\" e", "06/12/2026\" e"),
    ("MCBDD-64", "o 91003,0 está \"Pronto para enviar\"", "o 91003,0 está \"Fora do prazo\""),
    ("MCBDD-66", "o 91007,0 e o 91008,0 podem", "o 91006,0 e o 91008,0 podem"),
    ("MCBDD-68", "Enviar está ativo", "Enviar fica desativado"),
    ("MCBDD-70", "A Meta recusou este pedido", "A Meta recusou o pedido"),
    ("MCBDD-74", "Valor total zerado", "Valor total alto"),
])
def test_a_value_changed_in_a_meta_scenario_fails(run_meta, scenario_id, old, new):
    text = SCENARIOS[scenario_id]["text"]
    assert old in text

    steps = run_meta(text.replace(old, new))

    assert any(not c["ok"] for s in steps for c in s["checks"])


@pytest.mark.parametrize(("scenario_id", "photos"), [
    ("MCBDD-62", []), ("MCBDD-83", []), ("MCBDD-64", [(0, "02-91003.png")]), ("MCBDD-66", [(0, "02-91006.png"), (0, "02-91007.png")]),
    ("MCBDD-68", [(0, "02-falha.png")]), ("MCBDD-70", [(0, "02-falha.png")]), ("MCBDD-74", [(0, "02-busca.png")]),
])
def test_an_extra_image_is_kept_only_for_a_moment_a_later_line_reads_and_the_end_of_its_step_no_longer_shows(run_meta, scenario_id, photos):
    steps = run_meta(SCENARIOS[scenario_id]["text"])

    kept = [(i, p["shot"]) for i, s in enumerate(steps) for p in s["photos"]]
    assert sorted(shot for _, shot in kept) == sorted(shot for _, shot in photos)
