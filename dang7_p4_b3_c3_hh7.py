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

def bt_dang7_p4_b3_c3_hh7(self):
    # Dạng 7: Lập luận phản chứng từ Tiên đề Euclid
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ten_diem = random.choice(['I', 'K', 'E', 'H'])
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (0,3);\n'
            '\\coordinate (A2) at (5.5,3);\n'
            '\\coordinate (B1) at (0,1);\n'
            '\\coordinate (B2) at (5.5,1);\n'
            '\\coordinate (I) at (2.8,1);\n'
            '\\coordinate (C1) at (1.8,0);\n'
            '\\coordinate (C2) at (4.5,3.8);\n'
            '\\draw[line width=1pt] (A1)--(A2) (B1)--(B2) (C1)--(C2);\n'
            '\\fill (I) circle (1pt) node[below right] {$%s$};\n'
            '\\node[left] at (A1) {$a$};\n'
            '\\node[left] at (B1) {$b$};\n'
            '\\node[right] at (C2) {$c$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % ten_diem
        
        noidungcauhoi = (
            '''Cho ba đường thẳng phân biệt $a, b, c$ sao cho $a // b$ và đường thẳng $c$ cắt đường thẳng $b$ tại điểm $%s$. Sử dụng Tiên đề Euclid, hãy lập luận chặt chẽ để chứng minh rằng đường thẳng $c$ không thể song song với đường thẳng $a$ (tức $c$ cắt $a$).\\\\
%s'''
            % (ten_diem, tikz_hinh)
        )
        
        loigiai = (
            '''Vì đường thẳng $c$ cắt đường thẳng $b$ tại điểm $%s$ nên điểm $%s$ thuộc đường thẳng $b$.\\\\
'
            'Mặt khác, $a // b$ nên hai đường thẳng $a$ và $b$ không có điểm chung. Suy ra điểm $%s$ nằm ngoài đường thẳng $a$.\\\\
'
            'Theo Tiên đề Euclid, qua điểm $%s$ nằm ngoài đường thẳng $a$ chỉ có một đường thẳng duy nhất song song với đường thẳng $a$, đó chính là đường thẳng $b$.\\\\
'
            'Giả sử đường thẳng $c$ cũng song song với đường thẳng $a$. Khi đó qua điểm $%s$ có hai đường thẳng phân biệt $b$ và $c$ cùng song song với đường thẳng $a$ (mâu thuẫn với Tiên đề Euclid).\\\\
'
            'Vậy đường thẳng $c$ không thể song song với đường thẳng $a$, tức là đường thẳng $c$ phải cắt đường thẳng $a$.'''
            % (ten_diem, ten_diem, ten_diem, ten_diem, ten_diem)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
