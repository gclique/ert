class Matrix:
    def __init__(self,data,column = None):
        if isinstance(data,int) and isinstance(column,int):
            self.row = data
            self.column = column
            self.data = [[0 for _ in range(column)]for _ in range(data)]

        elif isinstance(data,list):
            self.data = data
            self.row = len(data)
            self.column = len(data[0])

    def __getitem__(self, i):
        return self.data[i]

    def __str__(self):
        return "\n".join(["\t".join(map(str,row)) for row in self.data])
    def __add__(self, other):
        if self.row != other.row or self.column != other.column:
            raise ValueError("a")
        res = [[self.data[i][j]+other.data[i][j] for j in range(self.column) ]for i in range(self.row)]
        return Matrix(res)
    def __mul__(self, a):
        if isinstance(a,(int,float)):
            return Matrix([[self.data[i][j]*a for j in range(self.column) ]for i in range(self.row)])
        if self.column != a.row:
            raise ValueError("a")
        res = [[sum(self.data[i][k]*a.data[k][j] for k in range(self.column))for j in range(a.column)]for i in range(self.row)]
        return Matrix(res)
    def minor(self,rowr,colr):
        minor = []
        for i in range(self.row):
            if i != rowr:
                new_row= []

                for j in range(self.row):
                    if j != colr:
                        new_row.append(self.data[i][j])
                minor.append(new_row)
        return Matrix(minor)
    def det(self):
        if self.row != self.column:
            raise ValueError('a')
        if self.row == 1:
            return self.data[0][0]
        if self.row == 2:
            return self.data[0][0]*self.data[1][1]-self.data[0][1]*self.data[1][0]
        det = 0

        for j in range(self.column):
            if self.data[0][j] == 0:
                continue
            sign = (-1)**j
            det += sign*self.data[0][j]*self.minor(0,j).det()
        return det