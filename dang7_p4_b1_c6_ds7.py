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

def bt_dang7_p4_b1_c6_ds7(self):
    # Dạng 7: Tìm x để cùng ba số cho trước lập thành một tỉ lệ thức
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a = random.choice([i for i in range(-12, 13) if i not in [0, 1, -1]])
            b = random.choice([i for i in range(-12, 13) if i not in [0, 1, -1, a, -a]])
            c = random.choice([i for i in range(-12, 13) if i not in [0, 1, -1, a, -a, b, -b]])
            if len({abs(a), abs(b), abs(c)}) == 3:
                break
                
        x1 = frac(b * c, a)
        x2 = frac(a * c, b)
        x3 = frac(a * b, c)
        
        def to_tex(fr):
            if fr.denominator == 1:
                return str(fr.numerator)
            elif fr.numerator < 0:
                return '-\\frac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
            return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

        str_a = '(%s)' % a if a < 0 else str(a)
        str_b = '(%s)' % b if b < 0 else str(b)
        str_c = '(%s)' % c if c < 0 else str(c)

        noidungcauhoi = ('''Cho ba số $%s$; $%s$; $%s$. Hãy tìm tất cả các số hữu tỉ $x$ sao cho $x$ cùng với ba số đã cho lập thành một tỉ lệ thức.'''
                         % (a, b, c))

        loigiai = ('''Để số hữu tỉ $x$ cùng với ba số $%s$; $%s$; $%s$ lập thành một tỉ lệ thức thì tích của $x$ với một trong ba số đã cho phải bằng tích của hai số còn lại. Ta xét $3$ trường hợp sau:\\*
\\begin{enumEX}[a)]{1}
\\item Trường hợp 1: $x \\cdot %s = %s \\cdot %s \\Rightarrow x = \\frac{%s \\cdot %s}{%s} = %s$.
\\item Trường hợp 2: $x \\cdot %s = %s \\cdot %s \\Rightarrow x = \\frac{%s \\cdot %s}{%s} = %s$.
\\item Trường hợp 3: $x \\cdot %s = %s \\cdot %s \\Rightarrow x = \\frac{%s \\cdot %s}{%s} = %s$.
\\end{enumEX}
Vậy các giá trị của $x$ cần tìm là: $x \\in \\left\\{%s; %s; %s\\right\\}$.'''
                   % (a, b, c,
                      str_a, str_b, str_c, str_b, str_c, str_a, to_tex(x1),
                      str_b, str_a, str_c, str_a, str_c, str_b, to_tex(x2),
                      str_c, str_a, str_b, str_a, str_b, str_c, to_tex(x3),
                      to_tex(x1), to_tex(x2), to_tex(x3)))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
