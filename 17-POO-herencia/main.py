import clases

persona = clases.Persona()
persona.setNombre("Carlos")
persona.setApellidos("Pérez")
persona.setAltura("170cm")
persona.setEdad("40")

print(f"La persona es: {persona.getNombre()} {persona.getApellidos()} ")
print(persona.hablar())

print("----------------------------------------------------")

informatico = clases.Informatico()
informatico.setNombre("Juan")
informatico.setApellidos("García")



print(f"El informático es: {informatico.getNombre()} {informatico.getApellidos()}")
print(informatico.getLenguajes())
print(informatico.caminar())

print("----------------------------------------------------")

tecnico = clases.TecnicoRedes()
tecnico.setNombre("Raúl")
print(tecnico.auditarRedes, tecnico.getNombre, tecnico.getLenguajes())
