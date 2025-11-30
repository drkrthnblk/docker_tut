============DOCKER NOTES==================

=============list images===========
docker images

==============list running containers=========
docker ps -a

============stopping running containers========
docker stop <container_id>

==============remove container===========
docker rm <container_id>


============create/build docker image with custom tag===========
docker build -t <custom_tag_name> .

==========run image=======
docker run <image_name/image_id>

==========remove image==========
docker rmi <image_id>

============run shell of running container===========
docker exec -it <container_id> /bin/bash


==================remove all stopped contaier=============
docker container prune

=======Cleaning up stopped containers, unused images, and volumes:==========
docker system prune --volumes -a

================remvove exited networks===========
docker network prune

===========inspect network==============
docker network inspect <network_name_or_id>
