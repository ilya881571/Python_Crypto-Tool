import os
from cryptography.fernet import Fernet

def generate_key():
    """Генерирует уникальный секретный ключ и сохраняет его в файл."""
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("🔑 Новый ключ успешно создан и сохранен в файл 'secret.key'!")
    print("⚠️  ВНИМАНИЕ: Никогда и никому не показывай этот файл.")

def load_key():
    """Загружает ключ из файла."""
    if not os.path.exists("secret.key"):
        print("❌ Ошибка: Файл 'secret.key' не найден! Сначала сгенерируй его (пункт 1).")
        return None
    with open("secret.key", "rb") as key_file:
        return key_file.read()

def encrypt_message():
    """Шифрует текст пользователя с помощью ключа."""
    key = load_key()
    if not key:
        return

    message = input("\n📝 Введи секретный текст для шифрования: ")
    # Переводим текст в байты, так как криптография работает только с байтами
    encoded_message = message.encode()
    
    # Шифруем
    f = Fernet(key)
    encrypted_message = f.encrypt(encoded_message)
    
    print("\n🔒 Зашифрованный текст (можешь сохранить его куда угодно):")
    print(encrypted_message.decode()) # Декодируем в строку для вывода

def decrypt_message():
    """Расшифровывает секретный текст обратно."""
    key = load_key()
    if not key:
        return

    encrypted_text = input("\n🔓 Введи зашифрованный текст: ")
    
    try:
        f = Fernet(key)
        # Расшифровываем строку, предварительно переведя её в байты
        decrypted_message = f.decrypt(encrypted_text.encode())
        print(f"\n✅ Успешно расшифровано! Твой текст:\n👉 {decrypted_message.decode()}")
    except Exception:
        print("\n❌ Ошибка расшифровки! Возможно, использован неверный ключ secret.key или текст поврежден.")

def main():
    """Главное меню программы."""
    while True:
        print("\n" + "="*35)
        print("🧰 PYTHON CRYPTO-TOOL")
        print("="*35)
        print("1. Сгенерировать новый ключ (secret.key)")
        print("2. Зашифровать текст")
        print("3. Расшифровать текст")
        print("4. Выйти")
        
        choice = input("\nВыбери действие (1-4): ")
        
        if choice == "1":
            generate_key()
        elif choice == "2":
            encrypt_message()
        elif choice == "3":
            decrypt_message()
        elif choice == "4":
            print("👋 Пока!")
            break
        else:
            print("🤔 Неверный пункт меню, попробуй еще раз.")

if __name__ == "__main__":
    main()
