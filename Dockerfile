# Utiliza la imagen base oficial de AWS Lambda para Python
FROM public.ecr.aws/lambda/python:3.13

# Copia los archivos de dependencias e instala
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código fuente
COPY index.py .

# Handler de Lambda (formato: archivo.funcion)
CMD ["index.handler"]