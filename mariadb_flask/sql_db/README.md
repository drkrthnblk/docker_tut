## Run container
sudo docker run --name mariadb-container -e MYSQL_ROOT_PASSWORD=my_secret_password -p 3307:3306 -d mariadb:latest

## exec into continer
### when prompted for password use the one while creating the container
sudo docker exec -it mariadb-container mariadb -u root -p


## Using compose
sudo docker-compose up

## stop 
sudo docker-compose down -v
