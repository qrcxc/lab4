import asyncio
from my_trans_pack import mod_gtrans4

async def main():
    print("--- Демонстрація роботи mod_gtrans4 ---")
    print("Переклад 'Привіт світ' на англійську:")
    print(await mod_gtrans4.TransLate("Привіт світ", "uk", "en"))
    print("\nВизначення мови слова 'Hello':")
    print(await mod_gtrans4.LangDetect("Hello"))

if __name__ == "__main__":
    asyncio.run(main())