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

def bt_dang5_p4_b3_c3_hh7(self):
    # Dạng 5: Chứng minh vuông góc qua tia phân giác của cặp góc trong cùng phía
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_a = random.choice([64, 72, 84, 96, 108, 116])
        goc_b = 180 - goc_a
        nua_a = goc_a // 2
        nua_b = goc_b // 2
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D1L) at (0,3);\n'
            '\\coordinate (D1R) at (6,3);\n'
            '\\coordinate (D2L) at (0,0);\n'
            '\\coordinate (D2R) at (6,0);\n'
            '\\coordinate (P) at (2,3);\n'
            '\\coordinate (Q) at (3.5,0);\n'
            '\\coordinate (DL) at (1.3,4.2);\n'
            '\\coordinate (DR) at (4.2,-1.2);\n'
            '\\coordinate (H) at (4.6,1.8);\n'
            '\\draw[line width=1pt] (D1L)--(D1R) (D2L)--(D2R) (DL)--(DR) (P)--(H)--(Q);\n'
            '\\fill (P) circle (1pt) node[above right] {$P$};\n'
            '\\fill (Q) circle (1pt) node[below right] {$Q$};\n'
            '\\fill (H) circle (1pt) node[right] {$H$};\n'
            '\\node[left] at (D1L) {$d_1$};\n'
            '\\node[left] at (D2L) {$d_2$};\n'
            '\\node[above] at (DL) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hai đường thẳng song song $d_1$ và $d_2$. Một đường thẳng $d$ cắt $d_1$ tại $P$ và cắt $d_2$ tại $Q$, tạo thành góc nhọn $\\widehat{d_1PQ} = %s^\\circ$ (ở phía bên phải đường thẳng $d$). Gọi $PH$ và $QH$ lần lượt là hai tia phân giác của cặp góc trong cùng phía nằm bên phải đường thẳng $d$. Chứng minh rằng $PH \\perp QH$.
%s'''
            % (goc_a, tikz_hinh)
        )
        
        loigiai = (
            '''Gọi $Px, Qy$ lần lượt là hai tia của $d_1, d_2$ nằm về phía bên phải đường thẳng $d$.\\\\
'
            'Ta có $\\widehat{xPQ} = %s^\\circ$. Vì $d_1 // d_2$ nên hai góc so le trong bằng nhau, suy ra góc so le trong với $\\widehat{xPQ}$ (nằm bên trái đường thẳng $d$ tại đỉnh $Q$) cũng bằng $%s^\\circ$.\\\\
'
            'Do tính chất hai góc kề bù tại đỉnh $Q$, ta có:\\\\
'
            '$\\widehat{yQP} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Vì $PH$ là tia phân giác của $\\widehat{xPQ}$ nên $\\widehat{HPQ} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\
'
            'Vì $QH$ là tia phân giác của $\\widehat{yQP}$ nên $\\widehat{HQP} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\
'
            'Trong $\\triangle PHQ$, ta có:\\\\
'
            '$\\widehat{PHQ} = 180^\\circ - (\\widehat{HPQ} + \\widehat{HQP}) = 180^\\circ - (%s^\\circ + %s^\\circ) = 90^\\circ$.\\\\
'
            'Vậy $PH \\perp QH$ (điều phải chứng minh).'''
            % (goc_a, goc_a, goc_a, goc_b, goc_a, nua_a, goc_b, nua_b, nua_a, nua_b)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
