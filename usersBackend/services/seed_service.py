"""
seed/seed_roles_and_admin.py

Inicialización de roles y usuario administrador del sistema.

Este script se ejecuta normalmente una sola vez (o en cada arranque controlado)
para asegurar que:
- existan los roles base del sistema
- exista una empresa interna del sistema
- exista un usuario administrador funcional
"""

from models import Role, User
from models.empresa import Empresa
from extensions import db
from werkzeug.security import generate_password_hash


def seed_roles_and_admin():
    """
    Inicializa roles base y el usuario administrador.

    Este método es idempotente:
    - Si los registros existen, los actualiza
    - Si no existen, los crea
    """

    # ======================
    # PERMISOS BASE
    # ======================

    # Permisos comunes que todos los roles pueden heredar
    base_permissions = [
        "dashboard.ver",
        # Mantenciones
        "mantenciones.ver",
        "mantenciones.crear",
        "mantenciones.editar",
        "mantenciones.eliminar",
    ]

    # ======================
    # ADMIN → TODOS LOS PERMISOS
    # ======================

    # El rol administrador incluye todos los permisos del sistema
    admin_permissions = base_permissions + [
        # Usuarios
        "usuarios.ver",
        "usuarios.crear",
        "usuarios.editar",
        "usuarios.eliminar",
        # Empresas
        "empresas.ver",
        "empresas.crear",
        "empresas.editar",
        "empresas.eliminar",
    ]

    # Permisos del rol usuario estándar
    user_permissions = base_permissions

    # ======================
    # UPSERT ROLES (CRÍTICO)
    # ======================

    def upsert_role(key, name, permissions):
        """
        Crea o actualiza un rol según su clave interna.

        🔥 Importante:
        - Si el rol existe, se actualizan SIEMPRE los permisos
        - Evita inconsistencias al modificar permisos en el tiempo
        """

        # Busca el rol por su clave interna
        role = Role.query.filter_by(key=key).first()

        if not role:
            # Si el rol no existe, se crea
            role = Role(
                key=key,
                name=name,
                permissions=permissions,
            )
            db.session.add(role)
        else:
            # 🔥 CLAVE: forzar actualización de permisos
            # Garantiza que los permisos estén sincronizados
            role.permissions = permissions

        return role

    # Upsert del rol administrador
    admin_role = upsert_role(
        key="admin",
        name="Administrador",
        permissions=admin_permissions,
    )

    # Upsert del rol usuario estándar
    user_role = upsert_role(
        key="user",
        name="Usuario",
        permissions=user_permissions,
    )

    # ======================
    # EMPRESA SYSTEM
    # ======================

    # Empresa interna del sistema
    # Se utiliza para asociar usuarios administrativos
    system_empresa = Empresa.query.filter_by(app_id="SYSTEM").first()

    if not system_empresa:
        # Si no existe, se crea la empresa del sistema
        system_empresa = Empresa(
            app_id="SYSTEM",
            razon_social="Sistema Interno",
            rut="00.000.000-0",
            casa_matriz="Sistema",
            email="sistema@interno.local",
            is_active=True,
        )
        db.session.add(system_empresa)

    # Flush para asegurar que los IDs estén disponibles
    # (role.id, empresa.id) antes de crear el usuario admin
    db.session.flush()

    # ======================
    # USUARIO ADMIN (UPSERT REAL)
    # ======================

    # Busca el usuario administrador por username
    admin_user = User.query.filter_by(username="admin").first()

    if not admin_user:
        # Si no existe, se crea el usuario administrador
        admin_user = User(
            username="admin",
            # La contraseña se almacena como hash
            password_hash=generate_password_hash("admin123"),
            nombre="Administrador",
            apellido="Sistema",
            email="admin@sistema.local",
            telefono="",
            ciudad="",
            comuna="",
            # Se asocia a la empresa del sistema
            empresa_id=system_empresa.id,
            # Se asigna el rol administrador
            role_id=admin_role.id,
        )
        db.session.add(admin_user)
    else:
        # 🔥 CLAVE: asegurar que SIEMPRE tenga el rol admin
        # Evita que se pierda el acceso administrativo
        admin_user.role_id = admin_role.id
        admin_user.empresa_id = system_empresa.id

    # Confirma todas las operaciones en la base de datos
    db.session.commit()
