Containerized "Hello World" flask app

to run the image from dockerhub
- pull the tag "opherl/hello_world_flask:latest" from dockerhub and run the image by running the command "docker run -p 5000:5000 opherl/hello_world_flask:latest"
- navigate to localhost port 5000 to get the "Hello World!" response

To build the image and run it locally
- extract the zip to a local directory
- navigate to that directory
- run the command "docker build --no-cache -t opherl/hello_world_flask_local ."
- run the command ""docker run -p 5000:5000 opherl/hello_world_flask_local"
- navigate to localhost port 5000 to get the "Hello World!" response
