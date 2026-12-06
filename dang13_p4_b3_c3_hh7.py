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

def bt_dang13_p4_b3_c3_hh7(self):
    # Dạng 13: Tính góc và chứng minh góc bằng nhau trong tam giác có đường song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_b = randint(55, 75)
        goc_c = randint(45, 65)
        goc_a = 180 - goc_b - goc_c
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (6,0);\n'
            '\\coordinate (A) at (2.2,3.6);\n'
            '\\coordinate (D) at ($(A)!0.45!(B)$);\n'
            '\\coordinate (E) at ($(A)!0.45!(C)$);\n'
            '\\coordinate (F) at ($(B)!0.55!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E)--(F);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\fill (F) circle (1pt) node[below] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho $\\triangle ABC$ có $\\widehat{B} = %s^\\circ$ và $\\widehat{C} = %s^\\circ$. Từ điểm $D$ trên cạnh $AB$, kẻ $DE // BC$ ($E \\in AC$). Từ điểm $E$, kẻ $EF // AB$ ($F \\in BC$).\\\\
'
            'a) Tính số đo các góc $\\widehat{ADE}$, $\\widehat{AED}$ và $\\widehat{EFC}$.\\\\
'
            'b) Chứng minh rằng $\\widehat{ADE} = \\widehat{EFC}$.
%s'''
            % (goc_b, goc_c, tikz_hinh)
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
'
            '\\item Vì $DE // BC$ nên $\\widehat{ADE} = \\widehat{ABC} = %s^\\circ$ (hai góc đồng vị).\\\\
'
            'Tương tự, vì $DE // BC$ nên $\\widehat{AED} = \\widehat{ACB} = %s^\\circ$ (hai góc đồng vị).\\\\
'
            'Vì $EF // AB$ nên $\\widehat{EFC} = \\widehat{ABC} = %s^\\circ$ (hai góc đồng vị).
'
            '\\item Từ kết quả câu a, ta có $\\widehat{ADE} = %s^\\circ$ và $\\widehat{EFC} = %s^\\circ$.\\\\
'
            'Vậy $\\widehat{ADE} = \\widehat{EFC}$ (cùng bằng $\\widehat{ABC}$).
'
            '\\end{enumEX}'''
            % (goc_b, goc_c, goc_b, goc_b, goc_b)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
