type Assignment = {
  title: string;
  url: string;
};

type Discipline = {
  name: string;
  folderUrl: string;
  assignments: Assignment[];
};

export const disciplines: Discipline[] = [
  {
    name: 'prog-3',
    folderUrl: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-3',
    assignments: [
      {
        title: 'Лабораторная работа 1. Сумма двух',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-3/lab-01',
      },
      {
        title: 'Лабораторная работа 2. Построение бинарного дерева',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-3/lab-02',
      },
      {
        title: 'Лабораторная работа 3. Построение бинарного дерева (без рекурсии)',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-3/lab-03',
      },
      {
        title: 'Лабораторная работа 4. Мемоизация',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-3/lab-04',
      },
      {
        title: 'Лабораторная работа 5. Курсы валют по API и логирование',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-3/lab-05',
      },
    ],
  },
  {
    name: 'prog-4',
    folderUrl: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-4',
    assignments: [
      {
        title: 'Лабораторная работа 1. Итераторы, генераторы, сопрограммы',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-4/lab-01',
      },
      {
        title: 'Лабораторная работа 2. Паттерны проектирования. Декоратор',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-4/lab-02',
      },
      {
        title: 'Лабораторная работа 3. REST API для отслеживания курсов валют',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-4/lab-03',
      },
      {
        title: 'Основные концепции ООП на Python. Инкапсуляция',
        url: 'https://github.com/nzhukov/lr5-oop-concepts/blob/feature-guinsooralina/guinsooralina/CONCEPTS-encapsulation.md',
      },
      {
        title: 'SOLID. Принцип открытости и закрытости',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-4/solid',
      },
      {
        title: 'Архивная лабораторная работа 1. Построение бинарного дерева',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/prog-4/binary-tree',
      },
    ],
  },
  {
    name: 'Серверные веб-технологии',
    folderUrl: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt',
    assignments: [
      {
        title: 'Чекинатор ключей',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/decypher',
      },
      {
        title: 'Яндекс QUERYSTRING',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/greeting56',
      },
      {
        title: 'Задание 1. HTTPS-ресурс в Яндекс Облаке',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/task-01',
      },
      {
        title: 'Задание 2. Контекст вызова функции',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/task-02',
      },
      {
        title: 'Задание 3. Promise и Fetch',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/task-03',
      },
      {
        title: 'Чекинатор «Маршрутизация»',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/routes47',
      },
      {
        title: 'Задание 4. Заголовки и тело запроса',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/task-04',
      },
      {
        title: 'Проверятор размеров изображения',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/size2json',
      },
      {
        title: 'Проверятор сжатия',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/zipper57',
      },
      {
        title: 'Тест 23-04-2026',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/quiz',
      },
      {
        title: 'Запись в БД — проверятор',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/insert7',
      },
      {
        title: 'Экзаменационное. Генерация цветного PNG',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/svt/makecolor',
      },
    ],
  },
  {
    name: 'Компьютерный практикум',
    folderUrl: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp',
    assignments: [
      {
        title: 'Лабораторная работа 2. Портфолио на Vite, Sass и Bulma',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/lab-02',
      },
      {
        title: 'Лабораторная работа 3. HTTP, netcat, cURL и HTTPie',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/lab-03',
      },
      {
        title: 'Лабораторная работа 4. Размеры PNG на FastAPI и Express',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/lab-04',
      },
      {
        title: 'Лабораторная работа 5. GET и POST в FastAPI',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/lab-05',
      },
      {
        title: 'SoapUI. SOAP-сервисы Банка России',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/soap',
      },
      {
        title: 'SoapUI. REST-сервисы и проверка комментариев',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/rest',
      },
      {
        title: 'WebAssembly. Планировщик расходов',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/budget',
      },
      {
        title: 'Нагрузочное тестирование FastAPI, Flask и Tornado',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/kp/load',
      },
    ],
  },
  {
    name: 'Базы данных',
    folderUrl: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/db',
    assignments: [
      {
        title: '№0. Подключение к MySQL Workbench',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/db/lab-00',
      },
      {
        title: '№1. Пользователи и резюме',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/db/lab-01',
      },
      {
        title: '№2. Модели счетов и интернет-магазина',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/db/lab-02',
      },
      {
        title: '№3. Реляционная алгебра. Доставка, игры и сотрудники',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/db/lab-03',
      },
      {
        title: '№4. Реляционная алгебра. Состав заказов',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/db/lab-04',
      },
      {
        title: '№5. Учёт жёстких дисков. Нормальная форма Бойса — Кодда',
        url: 'https://github.com/guinsooralina/guinsooralina.github.io/tree/main/db/lab-05',
      },
    ],
  },
];
