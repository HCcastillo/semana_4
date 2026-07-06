class Cliente:
    """Clase que representa un cliente registrado en el sistema"""
 
    def _init_(self, id_cliente: int, nombre: str, telefono: str, es_frecuente: bool):
        # Atributos con tipos de datos solicitados
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono
        self.es_frecuente = es_frecuente
 
    def _str_(self) -> str:
        """Representación en texto del cliente"""
        tipo_cliente = "⭐ Cliente frecuente" if self.es_frecuente else "Cliente nuevo"
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Teléfono: {self.telefono} | {tipo_cliente}"
   