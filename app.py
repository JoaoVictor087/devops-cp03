from src import create_app, db

app = create_app()

with app.app_context():
    try:
        db.create_all()
        print("✅ Tabelas sincronizadas com o banco de dados.")
    except Exception as e:
        print(f"⚠️ Aviso: Não foi possível conectar ao banco de dados no momento da inicialização.")

if __name__ == "__main__":
    print("Iniciando o servidor Flask...")
    print("Acesse: http://localhost:5000/companies")
    app.run(host="0.0.0.0", port=5000, debug=True)