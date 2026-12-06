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

def bt_dang16_p4_b3_c3_hh7(self):
    # Dạng 16: Ứng dụng thực tế - Thiết kế cầu thang và lan can
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_nghieng = randint(30, 44)
        goc_nhon = 90 - goc_nghieng
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (6,0);\n'
            '\\coordinate (C) at (0,3.2);\n'
            '\\coordinate (D) at (6,3.2);\n'
            '\\coordinate (E) at (1,0);\n'
            '\\coordinate (F) at (5,3.2);\n'
            '\\coordinate (H) at (3,0);\n'
            '\\coordinate (K) at (3,1.6);\n'
            '\\draw[line width=1pt] (A)--(B) (C)--(D) (E)--(F) (H)--(K);\n'
            '\\fill (E) circle (1pt) node[below] {$E$};\n'
            '\\fill (F) circle (1pt) node[above] {$F$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[above left] {$K$};\n'
            '\\node[left] at (A) {Sàn 1};\n'
            '\\node[left] at (C) {Sàn 2};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Một người thợ cơ khí lắp đặt một cầu thang thẳng nối từ mặt sàn tầng 1 lên mặt sàn tầng 2 (hai mặt sàn song song với nhau). Góc nghiêng của thanh tay vịn lan can $EF$ so với phương ngang của mặt sàn tầng 1 là $\\widehat{FEH} = %s^\\circ$. Để đảm bảo an toàn, các thanh song chắn thẳng đứng $HK$ được hàn vuông góc với mặt sàn tầng 1 (như hình vẽ).\\\\
'
            'a) Thanh song chắn $HK$ có vuông góc với mặt sàn tầng 2 không? Vì sao?\\\\
'
            'b) Tính số đo góc nhọn $\\widehat{EKH}$ tạo bởi thanh song chắn thẳng đứng $HK$ và thanh tay vịn lan can $EF$.
%s'''
            % (goc_nghieng, tikz_hinh)
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
'
            '\\item Vì hai mặt sàn tầng 1 và tầng 2 song song với nhau, mà thanh song chắn $HK$ vuông góc với mặt sàn tầng 1 nên đường thẳng chứa thanh $HK$ cũng vuông góc với mặt sàn tầng 2 (tính chất một đường thẳng vuông góc với một trong hai đường thẳng song song thì cũng vuông góc với đường thẳng kia).
'
            '\\item Xét $\\triangle EHK$ có $HK$ vuông góc với mặt sàn tầng 1 nên $\\widehat{EHK} = 90^\\circ$.\\\\
'
            'Tổng ba góc trong $\\triangle EHK$ bằng $180^\\circ$, do đó:\\\\
'
            '$\\widehat{EKH} = 180^\\circ - (\\widehat{EHK} + \\widehat{KEH}) = 180^\\circ - (90^\\circ + %s^\\circ) = %s^\\circ$.\\\\
'
            'Vậy góc nhọn tạo bởi thanh song chắn thẳng đứng và thanh tay vịn lan can bằng $%s^\\circ$.
'
            '\\end{enumEX}'''
            % (goc_nghieng, goc_nhon, goc_nhon)
        )

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage} \n\n')
    return content
