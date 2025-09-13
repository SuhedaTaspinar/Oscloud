import subprocess
import os

target_urls = os.environ.get("TARGET")
target_level = os.environ.get("LEVEL")

if target_level == 1:
    whatweb_command = f"./WhatWeb/whatweb '{target_urls}' '{target_level}'"
else:
    whatweb_command = f"./WhatWeb/whatweb -v '{target_urls}'"

try:
    result = subprocess.check_output(whatweb_command, shell=True, text=True)

    output_file = "output.txt"
    with open(output_file, "w") as file: 
        file.write(result)

    print(f"Çıktı {output_file} adlı dosyaya kaydedildi.")
    with open(output_file, "r") as read_file:
        content = read_file.read()
        print("Çıktı:")
        print(content)
except subprocess.CalledProcessError as e:
    print(f"Hata çıktısı: {e}")
except Exception as ex:
    print(f"Bir hata oluştu: {ex}")

print("TARGET:", target_urls)
print("LEVEL:", target_level)
