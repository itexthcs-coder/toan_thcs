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

def bt_dang12_p4_b3_c3_hh7(self):
    # Dạng 12: Chứng minh ba điểm thẳng hàng qua Tiên đề Euclid
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_oba = randint(40, 75)
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (1,0);\n'
            '\\coordinate (B) at (5,0);\n'
            '\\coordinate (O) at (3.2,2.5);\n'
            '\\coordinate (X) at (0.5,2.5);\n'
            '\\coordinate (Y) at (5.8,2.5);\n'
            '\\draw[line width=1pt] (A)--(B) (O)--(B) (X)--(O)--(Y);\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (O) circle (1pt) node[above] {$O$};\n'
            '\\node[left] at (X) {$x$};\n'
            '\\node[right] at (Y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho đoạn thẳng $AB$ và điểm $O$ nằm ngoài đường thẳng $AB$ sao cho $\\widehat{OBA} = %s^\\circ$. Trên hai nửa mặt phẳng đối nhau bờ $OB$, vẽ tia $Ox$ sao cho $\\widehat{xOB} = %s^\\circ$ (tia $Ox$ và điểm $A$ nằm cùng phía đối với $OB$) và vẽ tia $Oy // AB$. Chứng minh rằng ba điểm $x, O, y$ thẳng hàng.\\\\
%s'''
            % (goc_oba, goc_oba, tikz_hinh)
        )
        
        loigiai = (
            '''Ta có $\\widehat{xOB} = \\widehat{OBA} = %s^\\circ$.\\\\
'
            'Mà hai góc này nằm ở vị trí so le trong đối với hai đường thẳng $Ox, AB$ và cát tuyến $OB$.\\\\
'
            'Suy ra đường thẳng $Ox$ song song với đường thẳng $AB$ (1).\\\\
'
            'Mặt khác, theo giả thiết đường thẳng $Oy$ cũng song song với đường thẳng $AB$ (2).\\\\
'
            'Từ (1) và (2), qua điểm $O$ nằm ngoài đường thẳng $AB$ có hai đường thẳng $Ox$ và $Oy$ cùng song song với $AB$.\\\\
'
            'Theo Tiên đề Euclid, qua điểm $O$ chỉ có duy nhất một đường thẳng song song với $AB$, nên đường thẳng $Ox$ và đường thẳng $Oy$ trùng nhau.\\\\
'
            'Vì hai tia $Ox, Oy$ nằm trên hai nửa mặt phẳng đối nhau bờ $OB$ nên $Ox$ và $Oy$ là hai tia đối nhau, hay ba điểm $x, O, y$ thẳng hàng.'''
            % (goc_oba)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
