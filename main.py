from pySMART import DeviceList

devices = DeviceList().devices

for dev in devices:
    print("Disco:", dev.name)
    print("Modelo:", dev.model)
    print("Serial:", getattr(dev, "serial", "No disponible"))
    print("Estado:", dev.assessment)
    print("Temperatura:", dev.temperature)
    print("Horas encendido:", getattr(dev, "power_on_time", "No disponible"))

    print("Atributos SMART disponibles:")
    if hasattr(dev, "attributes") and dev.attributes:
        for attr in dev.attributes:
            if attr is not None:
                print(f" - {attr.name}: Raw={attr.raw}, Umbral={getattr(attr, 'thresh', 'No disponible')}")
    else:
        print("  No hay atributos SMART expuestos por pySMART")

    print("-" * 40)
