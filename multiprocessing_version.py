import multiprocessing
import os
import time
from collections import defaultdict

def search_in_files_process(files, keywords, queue):
    # локальний словник процессу
    local_result = defaultdict(list)
    for file_path in files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
                for keyword in keywords:
                    if keyword in text:
                        local_result[keyword].append(file_path)
        except Exception as e:
            print(f"Помилка при обробці файлу {file_path}: {e}")

    # передати результат у головний процесс
    queue.put(dict(local_result))

def multiprocess_search(file_list, keywords, num_processes=4):
    # черга для збору результатів
    queue = multiprocessing.Queue()
    processes = []

    # поділити між процессами
    chunk_size = max(1, len(file_list) // num_processes)
    for i in range(num_processes):
        chunk = file_list[i*chunk_size : (i+1)*chunk_size]
        p = multiprocessing.Process(target=search_in_files_process, args=(chunk, keywords, queue))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    # обєднання результатів
    final_result = defaultdict(list)
    while not queue.empty():
        result = queue.get()
        for k, v in result.items():
            final_result[k].extend(v)

    return dict(final_result)

if __name__ == "__main__":
    keywords = ["Python", "data", "analysis"]
    file_list = [os.path.join("texts", f) for f in os.listdir("texts") if f.endswith(".txt")]

    start_time = time.time()
    results = multiprocess_search(file_list, keywords, num_processes=4)
    end_time = time.time()

    print("Результати пошуку (multiprocessing):")
    for k, v in results.items():
        print(f"{k}: {v}")
    print(f"Час виконання: {end_time - start_time:.2f} секунд")