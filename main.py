from prometheus_client import start_http_server, Counter, Gauge
import time
import random

students = ["Козир Ярослав", "Дмитро Підковка", "Трегуб Кіра", "Недобросовісний Пан", "Староста"]
topics = ["RabbitMQ", "Docker", "EFK", "VMs", "CI/CD"]

EXAMS_PROCESSED = Counter('exams_processed_total', 'Total exams', ['status'])
LAST_SCORE = Gauge('last_exam_score', 'Score of the last student')

def pass_exam():
    student_name = random.choice(students)
    topic = random.choice(topics)
    score = random.randint(50, 100)
    
    LAST_SCORE.set(score)
    
    if score >= 60:
        EXAMS_PROCESSED.labels(status='passed').inc()
        print(f"✅ {student_name} здав {topic}. Оцінка: {score}")
    else:
        EXAMS_PROCESSED.labels(status='failed').inc()
        print(f"❌ {student_name} провалив {topic}. Оцінка: {score}")

if __name__ == "__main__":
    start_http_server(9091)
    print("📊 Сервер метрик запущено на порту 9091...")
    while True:
        pass_exam()
        time.sleep(3)