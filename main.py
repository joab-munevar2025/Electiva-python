# 🔥 IMPORTANTE: cargar todos los modelos primero
import models  

# Importar controladores
from controllers.state_controller import create_state, get_states
from controllers.city_controller import create_city
from controllers.person_controller import create_person
from controllers.user_controller import create_user


def test_basico():
    print("=== PRUEBA BÁSICA STATE ===")

    state = create_state({"name": "Cundinamarca"})
    print("Estado creado:", state.id)

    estados = get_states()
    for e in estados:
        print(e.id, e.name)


def test_relaciones():
    print("\n=== PRUEBA CON RELACIONES ===")

    # 1. Crear estado
    state = create_state({"name": "Antioquia"})

    # 2. Crear ciudad
    city = create_city({
        "name": "Medellín",
        "state_id": state.id
    })

    # 3. Crear persona
    person = create_person({
        "first_name": "Juan",
        "last_name": "Perez",
        "phone": "123456",
        "city_id": city.id
    })

    # 4. Crear usuario
    user = create_user({
        "person_id": person.id,
        "email": "juan@test.com",
        "password_hash": "123",
        "is_active": True
    })

    print("Usuario creado correctamente:", user.id)


if __name__ == "__main__":
    print("🚀 INICIANDO PRUEBAS...\n")

    test_basico()
    test_relaciones()

    print("\n✅ TODO FINALIZADO")