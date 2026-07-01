# actividad_m4_l5

1. ¿Qué tipo de error crees que es más común en programas reales?
 Los errores más comunes son los errores  de la informacion que ingresa el usuario, como de datos de entrada (Input Errors) y los valores nulos/inesperados, o que no cumplan con el fiormato solicitado.

2. ¿Por qué es importante manejar excepciones?
Manejar excepciones es la diferencia entre un programa profesional y uno deficiente. 

Evita el colapso (Crash): Si ocurre un error y no está manejado, el programa se cierra abruptamente en la cara del usuario. Capturar la excepción permite que el sistema siga funcionando.

Mejora la Experiencia de Usuario (UX): En lugar de mostrar un error técnico incomprensible en la terminal, puedes mostrar un mensaje amigable como: "Por favor, ingresa solo números".

Garantiza la Limpieza de Recursos: Permite usar bloques como finally para asegurar que, si algo falla (como una caída de internet o un error de cálculo), el programa cierre correctamente los archivos abiertos o las conexiones a bases de datos, evitando fugas de memoria.

# Enlace git https://github.com/kandylorena/actividad_m4_l5.git