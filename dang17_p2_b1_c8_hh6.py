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

def bt_dang17_p2_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'H', 'K', 'M', 'N'], 6)
    pA, pB, pC, pD, pE, pF = pts[0], pts[1], pts[2], pts[3], pts[4], pts[5]
    pO = 'O'
    tree_type = random.choice(['cây phượng', 'cây bàng', 'cây hoa ban', 'cây cau cảnh'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0.8,0.8);\n'
        '\\coordinate (C) at (5.2,0.8);\n'
        '\\coordinate (A) at (3.0,3.8);\n'
        '\\coordinate (D) at (1.9,2.3);\n'
        '\\coordinate (E) at (3.0,0.8);\n'
        '\\coordinate (F) at (4.1,2.3);\n'
        '\\coordinate (O) at (3.0,1.8);\n'
        '\\draw[line width=1pt] (B)--(C)--(A)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(E);\n'
        '\\draw[line width=1pt, dashed] (B)--(F);\n'
        '\\draw[line width=1pt, dashed] (C)--(D);\n'
        '\\fill (A) circle (1.3pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1.3pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1.3pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1.3pt) node[above left] {$%s$};\n'
        '\\fill (E) circle (1.3pt) node[below] {$%s$};\n'
        '\\fill (F) circle (1.3pt) node[above right] {$%s$};\n'
        '\\fill (O) circle (1.3pt);\n'
        '\\node at (3.20,2.14) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE, pF, pO)
    noidungcauhoi = ('Trong một công viên, người ta thiết kế trồng $7$ %s tại các vị trí $%s, %s, %s, %s, %s, %s, %s$ theo các lối đi thẳng như sơ đồ dưới đây.\\\\\n%s' % (tree_type, pA, pB, pC, pD, pE, pF, pO, tikz))
    pair1 = (
        ('\\True Trên sơ đồ có $6$ hàng cây thẳng hàng, mỗi hàng gồm đúng $3$ cây' % (),
         'Đúng. Có $3$ hàng theo ba cạnh ngoài là $(%s, %s, %s)$, $(%s, %s, %s)$, $(%s, %s, %s)$ và $3$ hàng theo ba đường thẳng đi qua tâm là $(%s, %s, %s)$, $(%s, %s, %s)$, $(%s, %s, %s)$. Tổng cộng có đúng $6$ hàng gồm $3$ cây thẳng hàng.' % (pA, pD, pB, pA, pF, pC, pB, pE, pC, pA, pO, pE, pB, pO, pF, pC, pO, pD)),
        ('Trên sơ đồ chỉ có $3$ hàng cây thẳng hàng gồm $3$ cây' % (),
         'Sai. Ngoài $3$ hàng dọc theo ba cạnh ngoài còn có $3$ hàng đường nét đứt đi qua $%s$, tổng cộng có $6$ hàng gồm $3$ cây.' % pO),
    )
    pair2 = (
        ('\\True Cây ở vị trí $%s$ là giao điểm chung của ba đường thẳng lối đi $%s%s$, $%s%s$ và $%s%s$' % (pO, pA, pE, pB, pF, pC, pD),
         'Đúng. Ba đường thẳng $%s%s$, $%s%s$ và $%s%s$ cùng cắt nhau tại điểm chung duy nhất là $%s$.' % (pA, pE, pB, pF, pC, pD, pO)),
        ('Hai lối đi thẳng $%s%s$ và $%s%s$ song song với nhau' % (pB, pF, pC, pD),
         'Sai. Hai đường thẳng $%s%s$ và $%s%s$ cắt nhau tại cây ở vị trí $%s$.' % (pB, pF, pC, pD, pO)),
    )
    pair3 = (
        ('\\True Ba cây tại $%s, %s, %s$ thẳng hàng và ba cây tại $%s, %s, %s$ cũng thẳng hàng' % (pB, pO, pF, pC, pO, pD),
         'Đúng. Quan sát các đường thẳng trên sơ đồ, $(%s, %s, %s)$ và $(%s, %s, %s)$ đều nằm trên một đường thẳng.' % (pB, pO, pF, pC, pO, pD)),
        ('Ba cây tại $%s, %s, %s$ thẳng hàng' % (pD, pE, pF),
         'Sai. Ba cây $%s, %s, %s$ nằm trên ba cạnh khác nhau của sơ đồ nên không thẳng hàng.' % (pD, pE, pF)),
    )
    pair4 = (
        ('\\True Nếu kéo dài các lối đi thành đường thẳng thì hai đường thẳng $%s%s$ và $%s%s$ trùng nhau' % (pA, pO, pO, pE),
         'Đúng. Vì ba vị trí $%s, %s, %s$ thẳng hàng nên đường thẳng $%s%s$ và đường thẳng $%s%s$ trùng nhau.' % (pA, pO, pE, pA, pO, pO, pE)),
        ('Nếu nối thêm lối đi thẳng từ $%s$ đến $%s$ thì đường thẳng $%s%s$ đi qua cây ở vị trí $%s$' % (pD, pF, pD, pF, pO),
         'Sai. Vị trí $%s$ nằm dưới đoạn thẳng $%s%s$ (là giao điểm của $%s%s, %s%s, %s%s$), không nằm trên đường thẳng $%s%s$.' % (pO, pD, pF, pA, pE, pB, pF, pC, pD, pD, pF)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
