from src import create_app, db

app = create_app()

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    print("🚀 Iniciando o servidor Flask...")
    print("Acesse: http://localhost:5000/companies")
    app.run(host="0.0.0.0", port=5000, debug=True)