FROM docker.io/jamescoleman/bospy

# DO NOT change the type
LABEL bos.type="application"
# name is the name of your app
LABEL bos.name="point-report"
# your name, github handle, etc. 
LABEL bos.author="Ada Lovelace"
# describe your app
LABEL bos.description="reports all current points and their names"

# replace "example-app" with the name of your app
COPY src/ /opt/apps/example-app/src
WORKDIR /opt/apps/example-app/

CMD ["python3", "src/app.py"]
