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

def bt_dang11_p4_b3_c3_hh7(self):
    # Dạng 11: Quan hệ vuông góc - song song và tính góc trong hình thang vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_c = randint(50, 75)
        goc_b = 180 - goc_c
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (3.5,3);\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (5.5,0);\n'
            '\\coordinate (N) at (0,1.5);\n'
            '\\coordinate (M) at (4.5,1.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (N)--(M);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (N) circle (1pt) node[left] {$N$};\n'
            '\\fill (M) circle (1pt) node[right] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hình thang $ABCD$ có hai đáy $AB // CD$, $\\widehat{DAB} = 90^\\circ$ và $\\widehat{BCD} = %s^\\circ$. Trên cạnh $BC$ lấy điểm $M$, qua $M$ kẻ đường thẳng song song với $AB$ cắt $AD$ tại $N$.\\\\
'
            'a) Chứng minh $MN \\perp AD$.\\\\
'
            'b) Tính số đo $\\widehat{NMC}$ và $\\widehat{ABC}$.
%s'''
            % (goc_c, tikz_hinh)
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
'
            '\\item Vì $\\widehat{DAB} = 90^\\circ$ nên $AD \\perp AB$.\\\\
'
            'Mặt khác, theo giả thiết $MN // AB$.\\\\
'
            'Theo tính chất: một đường thẳng vuông góc với một trong hai đường thẳng song song thì nó cũng vuông góc với đường thẳng kia, suy ra $MN \\perp AD$.
'
            '\\item Ta có $MN // AB$ và $AB // CD$ nên $MN // CD$ (hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba).\\\\
'
            'Vì $MN // CD$ nên $\\widehat{NMC} + \\widehat{BCD} = 180^\\circ$ (hai góc ở vị trí bù nhau do đồng vị với góc kề bù), suy ra:\\\\
'
            '$\\widehat{NMC} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
'
            'Tương tự, vì $AB // CD$ nên $\\widehat{ABC} = \\widehat{NMC} = %s^\\circ$ (hai góc đồng vị).
'
            '\\end{enumEX}'''
            % (goc_c, goc_b, goc_b)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
