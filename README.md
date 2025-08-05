# lambda-ecr-image

## Descripción

Proyecto de ejemplo para desplegar una función AWS Lambda utilizando una imagen Docker almacenada en Amazon ECR. Este proyecto incluye un handler básico de Lambda, un Dockerfile para construir la imagen y un archivo `requirements.txt` para gestionar las dependencias de Python.

---

## Estructura del Proyecto

```
lambda-ecr-image/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
├── index.py
└── README.md
```

---

## 1. Creación del Código Fuente

El archivo principal es `index.py`, que define el handler de AWS Lambda:

```python
import json
import logging

# Configurar logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def handler(event, context=None):
    """
    Handler principal de AWS Lambda
    
    Args:
        event: Evento de entrada de Lambda
        context: Contexto de ejecución de Lambda
    
    Returns:
        dict: Respuesta HTTP con statusCode y body
    """
    try:
        # Validar entrada
        if not isinstance(event, dict):
            logger.error("Formato de evento inválido")
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Formato de evento inválido"})
            }
        
        logger.info(f"Procesando evento: {event}")
        
        # Lógica principal
        response = {
            "statusCode": 200,
            "body": json.dumps({"message": "Hola mundo"})
        }
        
        logger.info("Respuesta generada exitosamente")
        return response
        
    except Exception as e:
        logger.error(f"Error inesperado: {str(e)}")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Error interno del servidor"})
        }

if __name__ == "__main__":
    # Ejemplo de ejecución local
    print(handler({}))
```

---

## 2. Dependencias

Las dependencias de Python se listan en `requirements.txt`. Por ejemplo, se puede agregar:

```
boto3
```

---

## 3. Dockerización

Se utiliza un `Dockerfile` basado en la imagen oficial de AWS Lambda para Python:

```dockerfile
FROM public.ecr.aws/lambda/python:3.13

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY index.py ./

CMD ["index.handler"]
```

---

## 4. Construcción de la Imagen Docker (ver Notas):

```sh
docker build --platform linux/amd64 -t lambda-ecr-image .
```

---

## 5. Pruebas Locales

Se puede ejecutar el handler localmente con:

```sh
python index.py
```

O probar la imagen Docker como Lambda localmente:

```sh
docker run -p 9000:8080 lambda-ecr-image
```

> **Nota sobre los puertos:**  
> El comando anterior mapea el puerto 8080 del contenedor (donde escucha el runtime de Lambda) al puerto 9000 local. Se puede cambiar este puerto, pero el 8080 dentro del contenedor no debe modificarse.

**En otra terminal ejecutar:**

```sh
curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" -d '{}'
```

> **¿Por qué `/2015-03-31/` en la URL?**  
> Ese segmento corresponde a la versión de la API de AWS Lambda y es requerido por el runtime oficial para simular una invocación real. No es necesario modificarlo.

---

## 6. Despliegue en AWS Lambda

1. Subir la imagen Docker a Amazon ECR.
2. Crear una función Lambda en AWS usando la imagen de ECR.
3. Configurar el handler como `index.handler`.

---

## Notas
- Si se utiliza una Mac con chip Apple Silicon (M1/M2), se puede construir la imagen sin especificar la plataforma **solo si la función Lambda está configurada para arquitectura ARM64**. Si la función Lambda está configurada para x86_64, se debe construir la imagen usando `--platform linux/amd64`. De lo contrario, la imagen podría no ejecutarse correctamente en AWS Lambda.

### Mejoras implementadas:
- ✅ **Logging completo**: Se agregó configuración de logging para mejor debugging
- ✅ **Validación de entrada**: El handler valida que el evento sea un diccionario válido
- ✅ **Manejo de errores**: Implementación robusta de manejo de excepciones
- ✅ **Respuestas JSON consistentes**: Uso de `json.dumps()` para serialización correcta
- ✅ **Documentación mejorada**: Handler documentado con docstring descriptivo
- ✅ **Consistencia de nombres**: Corregidos los nombres de imagen Docker en todos los comandos

---