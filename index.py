import json
import logging

# Configurar logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def handler(event, context=None):
    logger.info("=== INICIO DE EJECUCIÓN DEL HANDLER LAMBDA ===")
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
