# Verificar un contrato

~~~text
Objetivo. Verificar un contrato.
Contexto. Usar la regla y los ejemplos del mensaje. Si falta un dato decisivo, pedirlo antes de actuar. Señalar cualquier supuesto.
Método. Enumerar solicitud, campos obligatorios, unidades y ejemplos pactados. Probar al consumidor con una respuesta simulada y registrar lo que envía. Invocar al proveedor local por separado, sin sustituirlo por la simulación.
Alcance. Solo si se autoriza en el encargo y se dispone de una copia aislada, editar el archivo de pruebas indicado. Conservar las pruebas existentes y evitar duplicados. Ejecutar solo pruebas locales autorizadas. Sin acceso, entregar una propuesta para aplicar a mano. No modificar el programa, las dependencias ni la configuración. Detenerse si hacen falta credenciales, datos reales o permisos adicionales.
Entrega. Indicar qué lado falla ante una unidad equivocada o un campo omitido. Comprobar presencia y valor, incluido el cero. Separar lo probado del transporte de red. Separar lo observado de lo previsto. Explicar los límites de la comprobación en español sencillo.
~~~
