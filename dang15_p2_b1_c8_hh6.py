import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang15_p2_b1_c8_hh6(self):
    pool = random.choice([
        ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'K'],
        ['M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U', 'V'],
    ])
    pA, pB, pC, pD, pE, pF, pG, pH, pK = pool
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1.2cm, dotted, line width=0.5pt] (0,0) grid (2.4,2.4);\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (1.2,2.4);\n'
        '\\coordinate (C) at (2.4,2.4);\n'
        '\\coordinate (D) at (0,1.2);\n'
        '\\coordinate (E) at (1.2,1.2);\n'
        '\\coordinate (F) at (2.4,1.2);\n'
        '\\coordinate (G) at (0,0);\n'
        '\\coordinate (H) at (1.2,0);\n'
        '\\coordinate (K) at (2.4,0);\n'
        '\\fill (A) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1.2pt) node[left] {$%s$};\n'
        '\\fill (E) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (F) circle (1.2pt) node[right] {$%s$};\n'
        '\\fill (G) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (H) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (K) circle (1.2pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE, pF, pG, pH, pK)
    # Verify exact line count on 3x3 integer grid
    grid_pts = [(ix, iy) for iy in [2, 1, 0] for ix in [0, 1, 2]]
    line_set = set()
    collinear3_count = 0
    for i in range(9):
        for j in range(i + 1, 9):
            x1, y1 = grid_pts[i]
            x2, y2 = grid_pts[j]
            a_coef = y1 - y2
            b_coef = x2 - x1
            c_coef = x1 * y2 - x2 * y1
            g_val = math.gcd(math.gcd(abs(a_coef), abs(b_coef)), abs(c_coef))
            a_coef //= g_val
            b_coef //= g_val
            c_coef //= g_val
            if (a_coef < 0) or (a_coef == 0 and b_coef < 0):
                a_coef, b_coef, c_coef = -a_coef, -b_coef, -c_coef
            line_set.add((a_coef, b_coef, c_coef))
    for ln in line_set:
        on_ln = sum(1 for (px, py) in grid_pts if ln[0] * px + ln[1] * py + ln[2] == 0)
        if on_ln == 3:
            collinear3_count += 1
    total_lines = len(line_set)
    noidungcauhoi = ('Cho $9$ điểm được bố trí trên các đỉnh của lưới $4$ ô vuông kích thước $1\\times 1$ như hình vẽ dưới đây.\\\\\n%s' % tikz)
    pair1 = (
        ('\\True Các bộ ba điểm $(%s, %s, %s)$ và $(%s, %s, %s)$ thẳng hàng' % (pA, pE, pK, pB, pE, pH),
         'Đúng. Ba điểm $%s, %s, %s$ cùng nằm trên một đường chéo của lưới vuông và ba điểm $%s, %s, %s$ cùng nằm trên đường thẳng đứng ở giữa nên chúng thẳng hàng.' % (pA, pE, pK, pB, pE, pH)),
        ('Ba điểm $%s, %s, %s$ thẳng hàng' % (pA, pE, pF),
         'Sai. Đường thẳng đi qua $%s$ và $%s$ đi qua điểm $%s$, không đi qua điểm $%s$.' % (pA, pE, pK, pF)),
    )
    pair2 = (
        ('\\True Có tất cả $%d$ đường thẳng phân biệt đi qua đúng $3$ điểm trong $9$ điểm đã cho' % collinear3_count,
         'Đúng. Có $3$ hàng ngang, $3$ cột dọc và $2$ đường chéo chính, mỗi đường đi qua đúng $3$ điểm nên có $3 + 3 + 2 = %d$ đường thẳng.' % collinear3_count),
        ('Chỉ có $6$ đường thẳng phân biệt đi qua đúng $3$ điểm trong $9$ điểm đã cho' % (),
         'Sai. Ngoài $3$ hàng ngang và $3$ cột dọc còn có $2$ đường chéo $(%s, %s, %s)$ và $(%s, %s, %s)$, tổng cộng là $%d$ đường thẳng.' % (pA, pE, pK, pC, pE, pG, collinear3_count)),
    )
    pair3 = (
        ('\\True Đường thẳng $%s%s$ song song với đường thẳng $%s%s$' % (pA, pH, pB, pK),
         'Đúng. Trên lưới ô vuông, đường thẳng $%s%s$ đi từ $(0, 2)$ xuống $(1, 0)$ (sang phải $1$ ô, xuống $2$ ô) và đường thẳng $%s%s$ đi từ $(1, 2)$ xuống $(2, 0)$ (sang phải $1$ ô, xuống $2$ ô) nên $%s%s // %s%s$.' % (pA, pH, pB, pK, pA, pH, pB, pK)),
        ('Đường thẳng $%s%s$ song song với đường thẳng $%s%s$' % (pA, pF, pB, pK),
         'Sai. Đường thẳng $%s%s$ (sang phải $2$ ô, xuống $1$ ô) cắt đường thẳng $%s%s$ (sang phải $1$ ô, xuống $2$ ô).' % (pA, pF, pB, pK)),
    )
    pair4 = (
        ('\\True Tổng số đường thẳng phân biệt đi qua ít nhất $2$ điểm trong $9$ điểm đã cho là $%d$' % total_lines,
         'Đúng. Với $9$ điểm nếu không có $3$ điểm nào thẳng hàng ta có $\\dfrac{9 \\cdot 8}{2} = 36$ đường thẳng. Có $%d$ bộ ba điểm thẳng hàng, mỗi bộ làm giảm $3 - 1 = 2$ đường thẳng, nên còn $36 - %d \\cdot 2 = %d$ đường thẳng.' % (collinear3_count, collinear3_count, total_lines)),
        ('Tổng số đường thẳng phân biệt đi qua ít nhất $2$ điểm trong $9$ điểm đã cho là $36$' % (),
         'Sai. Do có $%d$ bộ ba điểm thẳng hàng nên số đường thẳng phân biệt giảm đi $%d \\cdot 2 = 16$, còn lại $%d$ đường thẳng.' % (collinear3_count, collinear3_count, total_lines)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
