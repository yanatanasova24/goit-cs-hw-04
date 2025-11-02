import threading
import os
import time
from collections import defaultdict

# пошук у файлах слів і записування в словник
def search_in_files(files, keywords, result_dic, lock):
    for file_path in files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
                for keyword in keywords:
                    if keyword in text:
                        with lock:
                            result_dic[keyword].append(file_path)
        except Exception as e:
            print(f"Помилка при обробці файлу {file_path}: {e}")

# робота з потоками
def threaded_search(file_list, keywords, num_threads=4):
    result_dic = defaultdict(list)
    lock = threading.Lock()
    threads = []

    # розподілення між потоками
    chunk_size = max(1, len(file_list) // num_threads)
    for i in range(num_threads):
        chunk = file_list[i*chunk_size : (i+1)*chunk_size]
        t = threading.Thread(target=search_in_files, args=(chunk, keywords, result_dic, lock))
        threads.append(t)
        t.start()

    # зупинити головний потік поки всі не завершать роботу
    for t in threads:
        t.join()

    return dict(result_dic)

if __name__ == "__main__":
    keywords = ["Python", "data", "analysis"]
    file_list = [os.path.join("texts", f) for f in os.listdir("texts") if f.endswith(".txt")]

    start_time = time.time()
    results = threaded_search(file_list, keywords, num_threads=4)
    end_time = time.time()

    print("Результати пошуку (threading):")
    for k, v in results.items():
        print(f"{k}: {v}")
    print(f"Час виконання: {end_time - start_time:.2f} секунд")