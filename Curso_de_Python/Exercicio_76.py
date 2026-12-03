tupla = (
    'Python',
    'JavaScript',
    'Java',
    'C++',
    'Ruby',
    'Go',
    'VS Code',
    'Vim',
    'Notepad++',
    'Sublime Text',
    'Atom',
    'Emacs',
)

for i in tupla:
    print(f'\nNa palavra {i.upper()} temos', end=' ')
    for letras in i:
        if letras.lower() in 'aeiou':
            print(letras, end=' ')
