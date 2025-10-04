import matplotlib.pyplot as plt
from datetime import datetime


def draw_line_chart():
    months = []
    python = []
    javascript = []
    java = []
    csharp = []
    php = []
    flutter = []
    react = []
    swift = []
    typescript = []
    matlab = []

    
    with open('data.csv', 'r') as file:
        lines = file.readlines()
        
        for line in lines[1:]:
            row = line.strip().split(',')
            months.append(datetime.strptime(row[0], '%Y-%m'))
            python.append(int(row[1]))
            javascript.append(int(row[2]))
            java.append(int(row[3]))
            csharp.append(int(row[4]))
            php.append(int(row[5]))
            flutter.append(int(row[6]))
            react.append(int(row[7]))
            swift.append(int(row[8]))
            typescript.append(int(row[9]))
            matlab.append(int(row[10]))


    plt.figure(figsize=(14, 7))
    plt.plot(months, python, color='blue', label='Python')
    plt.plot(months, javascript, color='green', label='JavaScript')
    plt.plot(months, java, color='red', label='Java')
    plt.plot(months, csharp, color='purple', label='C#')
    plt.plot(months, php, color='orange', label='PhP')
    plt.plot(months, flutter, color='cyan', label='Flutter')
    plt.plot(months, react, color='magenta', label='React')
    plt.plot(months, swift, color='black', label='Swift')
    plt.plot(months, typescript, color='brown', label='TypeScript')
    plt.plot(months, matlab, color='gray', label='Matlab')

    
    plt.title('Популярность языков программирования по годам')
    plt.xlabel('Год')
    plt.ylabel('% глобального использования в мире')
    plt.legend(loc='lower center', ncol=3)
    plt.grid(True)
    plt.show()