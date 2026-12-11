# main.py
from config import MAX_HEAP_SIZE
from memory_manager import MemoryManager
from registry_emulator import RegistryEmulator

def test_memory():
    print("=== Тест управления памятью ===")
    mm = MemoryManager(max_heap_size=MAX_HEAP_SIZE)
    
    # Выделяем память
    p1 = mm.allocate(20)
    p2 = mm.allocate(30)
    print(f"После выделения 20+30: {mm.get_status()}")
    
    # Освобождаем одну
    mm.free(p1)
    print(f"После free(p1): {mm.get_status()}")
    
    # Утечка: p2 не освобожден
    print(f"Утечки: {mm.find_leaks()} (должен быть [{p2}])")
    
    # Пытаемся выделить больше, чем есть
    try:
        mm.allocate(100)
    except MemoryError as e:
        print(f"Ошибка памяти: {e}")

def test_registry():
    print("\n=== Тест эмулятора реестра ===")
    reg = RegistryEmulator()
    
    # Добавляем автозагрузку (как в реальном Windows)
    run_key = "Software\\Microsoft\\Windows\\CurrentVersion\\Run"
    reg.set_value("HKCU", run_key, "MyApp", "C:\\MyApp\\app.exe")
    
    # Читаем
    val = reg.get_value("HKCU", run_key, "MyApp")
    print(f"Автозагрузка: {val}")
    
    # Список ключей
    print(f"Содержимое HKCU: {reg.list_branch('HKCU')}")
    
    # Удаляем
    reg.delete_value("HKCU", run_key, "MyApp")
    print(f"После удаления: {reg.get_value('HKCU', run_key, 'MyApp')} (должно быть None)")

if __name__ == "__main__":
    test_memory()
    test_registry()
