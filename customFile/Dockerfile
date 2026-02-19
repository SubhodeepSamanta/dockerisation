FROM bitnami/java

WORKDIR /javaProgram

COPY /PrintNNumbers.java .

RUN javac PrintNNumbers.java 

CMD ["java", "PrintNNumbers"]