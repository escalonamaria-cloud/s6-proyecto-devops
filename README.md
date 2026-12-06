

Solución web multicontenedor ejecutada localmente con **Docker Compose** y automatizada mediante **GitHub Actions**.


* Docker Desktop activo
* Git instalado


1. Copiar variables de entorno: `cp .env.example .env`
2. Validar configuración: `docker compose config`
3. Construir y levantar servicios: `docker compose up -d --build`
4. Verificar estado: `docker compose ps`
5. Abrir en navegador: `http://localhost:8080`
6. Detener entorno: `docker compose down`