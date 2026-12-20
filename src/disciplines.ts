type Assignment = {
  title: string;
  url: string;
};

type Discipline = {
  name: string;
  assignments: Assignment[];
};

export const disciplines: Discipline[] = [];
