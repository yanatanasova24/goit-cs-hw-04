import os

os.makedirs("texts", exist_ok=True)

texts = [
    "Python is a popular programming language for data analysis and web development.",
    "Data science involves statistics, Python, and machine learning.",
    "Artificial intelligence and deep learning are transforming the world.",
    "Java and C++ are also widely used programming languages.",
    "Analysis of data requires attention to detail and critical thinking.",
    "Web development often uses JavaScript, HTML, and CSS.",
    "Python can automate tasks, analyze data, and build applications.",
    "Big data technologies handle huge amounts of data efficiently.",
    "Machine learning models improve through iterative analysis.",
    "Learning programming languages can be fun and rewarding."
]

for i, text in enumerate(texts, start=1):
    file_path = os.path.join("texts", f"file_{i}.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

print("Файли успішно створено для тестування!")