import sqlite3

print("🎉 Iniciando criação do banco de dados...")

try:
    # Conectar ao banco (cria se não existir)
    conn = sqlite3.connect('meu_banco.db')
    cursor = conn.cursor()
    
    # Tabela de níveis de experiência 
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS nivel_experiencia (
        nivel_id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE,
        descricao TEXT,
        peso REAL DEFAULT 1.00
    )
    ''')
    
    # Tabela de categorias de skills
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS categoria_skill (
        categoria_id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        tipo TEXT NOT NULL CHECK (tipo IN ('hard_skill', 'soft_skill')), 
        descricao TEXT
    )
    ''')
    
    # Tabela de skills individuais 
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS skill (
        skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
        categoria_id INTEGER NOT NULL,
        nome TEXT NOT NULL,
        descricao TEXT,
        FOREIGN KEY (categoria_id) REFERENCES categoria_skill(categoria_id)
    )
    ''')
    
    # Tabela de colaboradores (PRECISA EXISTIR antes de colaborador_skill)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS colaborador (
        colaborador_id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT UNIQUE,
        data_cadastro DATE DEFAULT CURRENT_DATE
    )
    ''')
    
    # Tabela de relação colaborador-skill 
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS colaborador_skill (
        colaborador_skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        skill_id INTEGER NOT NULL,
        nivel_experiencia_id INTEGER,
        data_avaliacao DATE DEFAULT CURRENT_DATE,
        confianca REAL DEFAULT 1.00,
        FOREIGN KEY (colaborador_id) REFERENCES colaborador(colaborador_id) ON DELETE CASCADE,
        FOREIGN KEY (skill_id) REFERENCES skill(skill_id),
        FOREIGN KEY (nivel_experiencia_id) REFERENCES nivel_experiencia(nivel_id),
        UNIQUE (colaborador_id, skill_id)
    )
    ''')
    
    # Tabela de interesses 
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS interesse (
        interesse_id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE,
        descricao TEXT
    )
    ''')
    
    # Inserir alguns dados de exemplo
    print("✅ Tabelas criadas com sucesso!")
    print("📊 Inserindo dados de exemplo...")
    
    # Inserir níveis de experiência
    niveis = [
        (1, 'Iniciante', 'Conhecimento básico', 0.3),
        (2, 'Intermediário', 'Conhecimento prático', 0.6),
        (3, 'Avançado', 'Domínio do assunto', 0.8),
        (4, 'Especialista', 'Referência no assunto', 1.0)
    ]
    
    cursor.executemany('''
    INSERT OR IGNORE INTO nivel_experiencia (nivel_id, nome, descricao, peso)
    VALUES (?, ?, ?, ?)
    ''', niveis)
    
    # Inserir categorias
    categorias = [
        (1, 'Programação', 'hard_skill', 'Linguagens e tecnologias de desenvolvimento'),
        (2, 'Design', 'hard_skill', 'Design gráfico e UX/UI'),
        (3, 'Comunicação', 'soft_skill', 'Habilidades de comunicação interpessoal')
    ]
    
    cursor.executemany('''
    INSERT OR IGNORE INTO categoria_skill (categoria_id, nome, tipo, descricao)
    VALUES (?, ?, ?, ?)
    ''', categorias)
    
    # Salvar e fechar
    conn.commit()
    conn.close()
    
    print("✅ Dados de exemplo inseridos!")
    print("-" * 40)
    print(f"✅ Versão do SQLite: {sqlite3.sqlite_version}")
    print("🎊 Banco de dados de skills criado com sucesso!")
    
except Exception as e:
    print(f"❌ Erro: {e}")