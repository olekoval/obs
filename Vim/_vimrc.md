---
tags:
  - vim
  - Linux
---
## Шлях на DELL: 
```bash
Oleh.Koval@00-NB-Koval MINGW64 ~
$ pwd
/c/Users/oleh.koval
```
Подивитись через командний рядок на windows:
```bash
C:\Users\oleh.koval>vim _vimrc
```
## Поточний  \_vimrc
```vim
set redrawtime=10000
syntax on
language messages C
set termguicolors
set background=dark
colorscheme desert

" Налаштування підсвітки курсора
set cursorline
set cursorcolumn
set ruler
highlight CursorLine cterm=NONE ctermbg=236 guibg=#3a3a3a
highlight CursorColumn cterm=NONE ctermbg=236 guibg=#3a3a3a

" Налаштування нумерації рядків
set number
set relativenumber

" Автоналаштування для Python-файлів кількість пробілів при табуляції та
" відступу
augroup PythonSettings
    autocmd!
    autocmd FileType python setlocal shiftwidth=4
    autocmd FileType python setlocal softtabstop=4
    autocmd FileType python setlocal expandtab
augroup END
```
