# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang6_p4_b1_c6_ds7(self):
    # Dạng 6: Lập tất cả các tỉ lệ thức từ đẳng thức tích
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a = random.choice([i for i in range(-15, 16) if i not in [0, 1, -1]])
            d = random.choice([i for i in range(-15, 16) if i not in [0, 1, -1, a, -a]])
            tich = a * d
            uoc = [i for i in range(-30, 31) if i not in [0, 1, -1, a, d, -a, -d] and tich % i == 0]
            if len(uoc) > 0:
                b = random.choice(uoc)
                c = tich // b
                if len({a, b, c, d}) == 4:
                    break
                    
        str_d = '(%s)' % d if d < 0 else str(d)
        str_b = '(%s)' % b if b < 0 else str(b)
        str_c = '(%s)' % c if c < 0 else str(c)

        noidungcauhoi = ('''Cho đẳng thức tích $%s \\cdot %s = %s \\cdot %s$. Hãy lập tất cả các tỉ lệ thức có thể được từ đẳng thức đã cho và lập bảng phân loại vị trí ngoại tỉ, trung tỉ tương ứng.'''
                         % (a, str_d, str_b, str_c))

        loigiai = ('''Vì $%s \\cdot %s = %s \\cdot %s$ (cùng bằng $%s$) và các số đều khác $0$, áp dụng tính chất của tỉ lệ thức, ta lập được $4$ tỉ lệ thức sau:\\*
$\\frac{%s}{%s} = \\frac{%s}{%s}$; $\\quad \\frac{%s}{%s} = \\frac{%s}{%s}$; $\\quad \\frac{%s}{%s} = \\frac{%s}{%s}$; $\\quad \\frac{%s}{%s} = \\frac{%s}{%s}$.\\*
Bảng xác định các thành phần ngoại tỉ và trung tỉ của từng tỉ lệ thức:\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
\\textbf{STT} & \\textbf{Tỉ lệ thức lập được} & \\textbf{Ngoại tỉ} & \\textbf{Trung tỉ} \\\\
\\hline
$1$ & $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ & $%s$ và $%s$ & $%s$ và $%s$ \\\\
\\hline
$2$ & $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ & $%s$ và $%s$ & $%s$ và $%s$ \\\\
\\hline
$3$ & $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ & $%s$ và $%s$ & $%s$ và $%s$ \\\\
\\hline
$4$ & $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ & $%s$ và $%s$ & $%s$ và $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}'''
                   % (a, str_d, str_b, str_c, tich,
                      a, b, c, d,
                      a, c, b, d,
                      d, b, c, a,
                      d, c, b, a,
                      a, b, c, d, a, d, b, c,
                      a, c, b, d, a, d, c, b,
                      d, b, c, a, d, a, b, c,
                      d, c, b, a, d, a, c, b))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
