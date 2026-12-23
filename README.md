# devops-prac-10

Практическая работа №10: Дополнительные инструменты для Kubernetes (Helm, Kompose, Kustomize)


Цель работы

Освоить инструменты управления конфигурациями и пакетирования приложений в Kubernetes: конвертировать проект Docker Compose в Helm-чарт с помощью kompose, выполнить его параметризацию, упаковку, установку и обновление в локальном кластере Minikube, а также организовать развёртывание изолированных окружений dev и prod для многоконтейнерного приложения Flask + Redis с помощью Kustomize.

Что было сделано

1. Развёртывание кластера Minikube и установка инструментов
	• Установлены и проверены утилиты minikube, kubectl, helm и kompose.
	• Запущен локальный кластер Kubernetes (minikube start --driver=docker), выполнена проверка состояния узла и системных служб.
2. Конвертация стека мониторинга в Helm-чарт (Kompose + Helm)
	• Проект prometheus_grafana из предыдущей работы сконвертирован в структуру Helm-чарта командой kompose convert --chart и переименован в promgra.
	• Добавлен файл values.yaml (EXTERNAL_IP, EXTERNAL_PORT, GF_ADMIN_PASSWORD) и параметризован шаблон сервиса templates/grafana-service.yaml с типом LoadBalancer и внешним IP 10.0.2.15.
	• Выполнена проверка чарта (helm lint), упаковка в архив promgra-0.0.1.tgz (helm package) и установка релиза в кластер (helm install promgra).
	• Подгружены образы grafana/grafana и prom/prometheus в Minikube, запущен сетевой туннель (minikube tunnel --bind-address 10.0.2.15) и проверена доступность веб-интерфейса Grafana по адресу http://127.0.0.1:3000.
	• Продемонстрированы обновление параметров релиза на лету (helm upgrade promgra ./promgra --set EXTERNAL_PORT=3456), просмотр значений (helm get values) и демонтаж релиза (helm uninstall promgra).
3. Управление окружениями dev и prod с помощью Kustomize
	• Приложение Flask + Redis доработано до версии flask:v2 с поддержкой переменных окружения REDIS_HOST и ENV для разделения хранилищ и идентификации контуров.
	• Создана базовая конфигурация base/ (Deployment и Service для web и redis, базовый kustomization.yaml) и два оверлея в каталоге overlays/:
		• dev: префикс ресурсов dev-, 1 реплика веб-сервера, порт NodePort: 30081, подключение к dev-redis (ENV=dev).
		• prod: префикс ресурсов prod-, 2 реплики веб-сервера, порт NodePort: 30082, подключение к prod-redis (ENV=prod).
	• Выполнено развёртывание обоих окружений (kubectl apply -k overlays/dev и kubectl apply -k overlays/prod) и проверена независимая работа счётчиков посещений и балансировка между репликами с помощью curl.
