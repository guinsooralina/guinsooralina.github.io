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
];
