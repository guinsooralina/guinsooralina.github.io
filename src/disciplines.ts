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
];
