## Build the app
sudo docker build -t docker-flask-app .

# Run the container named "docker-flask-app-container" 
### --rm removes the conatiner once exited
### -e is used to set environment vars, since were running with flask run we hav to specify ike FLSK_RUN_... 
sudo docker run --rm -p 8000:5000 -e FLASK_RUN_HOST=0.0.0.0 -e FLASK_RUN_PORT=5000  --name docker-flask-app-container  docker-flask-app

# with gunicorn
sudo docker run --rm -p 8000:5000 --name docker-flask-app-container  docker-flask-app