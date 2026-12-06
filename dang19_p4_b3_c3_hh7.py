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

def bt_dang19_p4_b3_c3_hh7(self):
    # Dạng 19: Ứng dụng thực tế - Lắp đặt đường ống qua hai bức tường song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_tuong1 = randint(48, 68)
        goc_tu_tuong2 = 180 - goc_tuong1
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (T1A) at (1.5,0);\n'
            '\\coordinate (T1B) at (1.5,4);\n'
            '\\coordinate (T2A) at (4.5,0);\n'
            '\\coordinate (T2B) at (4.5,4);\n'
            '\\coordinate (P) at (1.5,1.4);\n'
            '\\coordinate (Q) at (4.5,2.8);\n'
            '\\coordinate (O1) at (0.3,0.84);\n'
            '\\coordinate (O2) at (5.7,3.36);\n'
            '\\draw[line width=1pt] (T1A)--(T1B) (T2A)--(T2B) (O1)--(O2);\n'
            '\\fill (P) circle (1pt) node[above left] {$P$};\n'
            '\\fill (Q) circle (1pt) node[below right] {$Q$};\n'
            '\\node[below] at (T1A) {Tường 1 ($a$)};\n'
            '\\node[below] at (T2A) {Tường 2 ($b$)};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Một kỹ sư cấp nước cần lắp đặt một đường ống thẳng đi xuyên qua hai bức tường song song $a$ và $b$ của một hành lang kỹ thuật lần lượt tại $P$ và $Q$ (như hình vẽ). Đường ống tạo với mặt bức tường thứ nhất ($a$) một góc nhọn phía trên bằng $%s^\\circ$.\\\\
'
            'a) Tính số đo góc nhọn và góc tù tạo bởi đường ống với mặt bức tường thứ hai ($b$) tại điểm $Q$.\\\\
'
            'b) Nếu kỹ sư muốn đặt một thanh đỡ vuông góc với bức tường thứ nhất ($a$) thì thanh đỡ đó có vuông góc với bức tường thứ hai ($b$) không? Vì sao?
%s'''
            % (goc_tuong1, tikz_hinh)
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
'
            '\\item Vì hai bức tường $a$ và $b$ song song với nhau nên góc nhọn phía dưới tạo bởi đường ống $PQ$ và bức tường $b$ tại $Q$ bằng với góc nhọn phía trên tại $P$ (hai góc so le trong), do đó góc nhọn tại $Q$ bằng $%s^\\circ$.\\\\
'
            'Góc tù tạo bởi đường ống và bức tường $b$ tại $Q$ kề bù với góc nhọn vừa tính nên có số đo bằng:\\\\
'
            '$180^\\circ - %s^\\circ = %s^\\circ$.
'
            '\\item Thanh đỡ vuông góc với bức tường thứ nhất ($a$) thì cũng vuông góc với bức tường thứ hai ($b$). Vì theo tính chất của hai đường thẳng song song: một đường thẳng vuông góc với một trong hai đường thẳng song song thì nó cũng vuông góc với đường thẳng kia.
'
            '\\end{enumEX}'''
            % (goc_tuong1, goc_tuong1, goc_tu_tuong2)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
