import clases

persona = clases.Persona()
persona.setNombre("Lucas")
persona.setApellidos("Pez")
persona.setAltura("172cm")
persona.setEdad("34 años")

print(f"La perona es : {persona.getNombre()} {persona.getApellidos()}")
print(persona.hablar())

print("--------------------------------")

informatico = clases.Informatico()
informatico.setNombre("Juan")
informatico.setApellidos("Morales")

print(f"El informatico es {informatico.getNombre()} {informatico.getApellidos()}")
print(informatico.getLenguajes())
print(informatico.caminar())
print(informatico.experiencia)
print("--------------------------------")

tecnico = clases.TecnicoRedes()
tecnico.setNombre("lola")
print(tecnico.auditarRedes, tecnico.getNombre(), tecnico.experiencia, tecnico.getLenguajes())