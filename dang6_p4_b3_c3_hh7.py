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

def bt_dang6_p4_b3_c3_hh7(self):
    # Dạng 6: Ứng dụng Tiên đề Euclid chứng minh hai đường thẳng trùng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_n = randint(45, 65)
        goc_p = randint(45, 70)
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (N) at (0,0);\n'
            '\\coordinate (P) at (5,0);\n'
            '\\coordinate (M) at (2.2,2.8);\n'
            '\\coordinate (A) at (0.2,2.8);\n'
            '\\coordinate (B) at (4.5,2.8);\n'
            '\\draw[line width=1pt] (M)--(N)--(P)--cycle;\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (N) circle (1pt) node[below left] {$N$};\n'
            '\\fill (P) circle (1pt) node[below right] {$P$};\n'
            '\\node[left] at (A) {$a$};\n'
            '\\node[right] at (B) {$b$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho $\\triangle MNP$ có $\\widehat{MNP} = %s^\\circ$ và $\\widehat{MPN} = %s^\\circ$. Qua đỉnh $M$ vẽ tia $Ma$ (nằm trên nửa mặt phẳng bờ $MN$ không chứa điểm $P$) sao cho $\\widehat{aMN} = %s^\\circ$. Cũng qua $M$ vẽ tia $Mb$ (nằm trên nửa mặt phẳng bờ $MP$ không chứa điểm $N$) sao cho $\\widehat{bMP} = %s^\\circ$. Sử dụng Tiên đề Euclid, hãy chứng minh rằng hai đường thẳng $Ma$ và $Mb$ trùng nhau (tức ba điểm $a, M, b$ thẳng hàng).\\\\
%s'''
            % (goc_n, goc_p, goc_n, goc_p, tikz_hinh)
        )
        
        loigiai = (
            '''Ta có $\\widehat{aMN} = \\widehat{MNP} = %s^\\circ$.\\\\
'
            'Mà hai góc này nằm ở vị trí so le trong đối với hai đường thẳng $Ma, NP$ và cát tuyến $MN$, nên $Ma // NP$ (1).\\\\
'
            'Tương tự, ta có $\\widehat{bMP} = \\widehat{MPN} = %s^\\circ$.\\\\
'
            'Hai góc này cũng nằm ở vị trí so le trong đối với hai đường thẳng $Mb, NP$ và cát tuyến $MP$, nên $Mb // NP$ (2).\\\\
'
            'Từ (1) và (2) suy ra qua điểm $M$ nằm ngoài đường thẳng $NP$ có hai đường thẳng $Ma$ và $Mb$ cùng song song với đường thẳng $NP$.\\\\
'
            'Theo Tiên đề Euclid, qua một điểm ở ngoài một đường thẳng chỉ có một đường thẳng song song với đường thẳng đó.\\\\
'
            'Do vậy, hai đường thẳng $Ma$ và $Mb$ phải trùng nhau, hay ba điểm $a, M, b$ thẳng hàng.'''
            % (goc_n, goc_p)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
