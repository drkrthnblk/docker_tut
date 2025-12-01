# to build from the multi_stage_build directory run
docker build -t multistage-flask-app .

# Run mariadb separately and then run
# we have to pass in the network and the host name is the service name from the sql_db docker-compose file
docker run --rm -p 8000:5000 -e DB_HOST=mariadb -e DB_PORT=3306 -e DB_USER=root -e DB_PASSWORD=pass --network sql_db_app-network --name docker-flask-app-container  multistage-flask-app

