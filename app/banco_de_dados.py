from decimal import Decimal
from remedio import Remedio

database: list[Remedio] = []

database.extend([

    Remedio(
        nome="Dipirona Sódica",
        principio_ativo="Dipirona Sódica",
        apresentacao="comprimido",
        concentracao="500mg",
        fabricante="Medley",
        preco=Decimal("5.99"),
        quantidade_estoque=150,
        receita_obrigatoria=False,
        data_validade="2026-08-10",
        disponivel_farmacia_popular=False
    ),
    Remedio(
        nome="Amoxicilina",
        principio_ativo="Amoxicilina",
        apresentacao="cápsula",
        concentracao="500mg",
        fabricante="EMS",
        preco=Decimal("22.50"),
        quantidade_estoque=80,
        receita_obrigatoria=True,
        data_validade="2027-01-25",
        disponivel_farmacia_popular=False
    ),

    Remedio(
        nome="Omeprazol",
        principio_ativo="Omeprazol",
        apresentacao="cápsula",
        concentracao="20mg",
        fabricante="Prati-Donaduzzi",
        preco=Decimal("14.80"),
        quantidade_estoque=200,
        receita_obrigatoria=False,
        data_validade="2026-11-05",
        disponivel_farmacia_popular=True
    ),

    Remedio(
        nome="Buscopan",
        principio_ativo="Butilbrometo de escopolamina",
        apresentacao="comprimido revestido",
        concentracao="10mg",
        fabricante="Boehringer Ingelheim",
        preco=Decimal("18.99"),
        quantidade_estoque=75,
        receita_obrigatoria=False,
        data_validade="2027-04-15",
        disponivel_farmacia_popular=False
    ),

    Remedio(
        nome="Losartana Potássica",
        principio_ativo="Losartana Potássica",
        apresentacao="comprimido",
        concentracao="50mg",
        fabricante="Novartis",
        preco=Decimal("11.25"),
        quantidade_estoque=120,
        receita_obrigatoria=True,
        data_validade="2026-09-30",
        disponivel_farmacia_popular=True
    ),

    Remedio(
        nome="Neosaldina",
        principio_ativo="Dipirona + Isometepteno + Cafeína",
        apresentacao="cápsula gelatinosa mole",
        concentracao="300mg/30mg/50mg",
        fabricante="Takeda",
        preco=Decimal("25.00"),
        quantidade_estoque=90,
        receita_obrigatoria=False,
        data_validade="2027-03-20",
        disponivel_farmacia_popular=False
    ),

    Remedio(
        nome="Sinvastatina",
        principio_ativo="Sinvastatina",
        apresentacao="comprimido revestido",
        concentracao="20mg",
        fabricante="Eurofarma",
        preco=Decimal("17.50"),
        quantidade_estoque=60,
        receita_obrigatoria=True,
        data_validade="2026-10-18",
        disponivel_farmacia_popular=True
    ),

    Remedio(
        nome="Ibuprofeno",
        principio_ativo="Ibuprofeno",
        apresentacao="xarope",
        concentracao="100mg/5ml",
        fabricante="Germed",
        preco=Decimal("9.90"),
        quantidade_estoque=45,
        receita_obrigatoria=False,
        data_validade="2026-12-01",
        disponivel_farmacia_popular=False
    ),

    Remedio(
        nome="Paracetamol",
        principio_ativo="Paracetamol",
        apresentacao="gotas",
        concentracao="200mg/ml",
        fabricante="Neo Química",
        preco=Decimal("6.75"),
        quantidade_estoque=110,
        receita_obrigatoria=False,
        data_validade="2027-05-22",
        disponivel_farmacia_popular=False
    ),
    Remedio(
        nome="Cloridrato de Fluoxetina",
        principio_ativo="Cloridrato de Fluoxetina",
        apresentacao="cápsula",
        concentracao="20mg",
        fabricante="Pfizer",
        preco=Decimal("34.00"),
        quantidade_estoque=50,
        receita_obrigatoria=True,
        data_validade="2026-07-07",
        disponivel_farmacia_popular=False
    )
])
