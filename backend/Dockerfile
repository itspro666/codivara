# Build the Spring Boot application with a reproducible Java 21 toolchain.
FROM maven:3.9.11-eclipse-temurin-21 AS build
WORKDIR /workspace
COPY pom.xml .
RUN mvn -B -q dependency:go-offline
COPY src ./src
RUN mvn -B -DskipTests package

# Small runtime image; the container runs as a non-root user.
FROM eclipse-temurin:25-jre-alpine AS runtime
# Apply the latest Alpine security fixes instead of inheriting stale packages
# from the upstream JRE image layer.
RUN apk upgrade --no-cache
WORKDIR /app
RUN addgroup -S backendatlas && adduser -S backendatlas -G backendatlas
# Prepare persistent import storage with ownership for the non-root runtime user.
RUN mkdir -p /app/data/curriculum-imports && chown -R backendatlas:backendatlas /app/data
COPY --from=build /workspace/target/backend-atlas-api-1.0.0.jar /app/app.jar
USER backendatlas
EXPOSE 8080
ENV JAVA_OPTS="-XX:MaxRAMPercentage=75.0 -XX:+UseContainerSupport"
HEALTHCHECK --interval=20s --timeout=5s --start-period=50s --retries=5 \
  CMD wget -q -O - http://127.0.0.1:8080/actuator/health | grep -q '"status":"UP"' || exit 1
ENTRYPOINT ["sh", "-c", "exec java $JAVA_OPTS -jar /app/app.jar"]
