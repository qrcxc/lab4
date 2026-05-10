from my_trans_pack import mod_gtrans3

print("--- Демонстрація роботи mod_gtrans3 ---")
print("Переклад 'Добрий день' на англійську:")
print(mod_gtrans3.TransLate("Добрий день", "uk", "en"))
print("\nВизначення мови слова 'Bonjour':")
print(mod_gtrans3.LangDetect("Bonjour"))