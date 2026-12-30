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

def bt_dang15_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N'], 6)
    pA1, pA2, pA3, pB1, pB2, pB3 = pts
    pO = 'O'
    la, lb = random.sample(['a', 'b', 'd', 'm', 'n'], 2)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (3.0,3.4);\n'
        '\\coordinate (A1) at (2.2,2.2);\n'
        '\\coordinate (A2) at (3.0,2.2);\n'
        '\\coordinate (A3) at (4.0,2.2);\n'
        '\\coordinate (B1) at (1.4,1.0);\n'
        '\\coordinate (B2) at (3.0,1.0);\n'
        '\\coordinate (B3) at (5.0,1.0);\n'
        '\\draw[line width=1pt] (0.4,2.2)--(5.8,2.2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.4,1.0)--(5.8,1.0) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (O)--(1.0,0.4);\n'
        '\\draw[line width=1pt] (O)--(3.0,0.4);\n'
        '\\draw[line width=1pt] (O)--(5.5,0.4);\n'
        '\\fill (O) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (A1) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (A2) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (A3) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (B1) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B2) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (B3) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, pO, pA1, pA2, pA3, pB1, pB2, pB3)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm hai đường thẳng song song $%s // %s$ và ba tia chung gốc $%s$ cắt đường thẳng $%s$ lần lượt tại $%s, %s, %s$, cắt đường thẳng $%s$ lần lượt tại $%s, %s, %s$.\\\\\n%s' % (la, lb, pO, la, pA1, pA2, pA3, lb, pB1, pB2, pB3, tikz))
    pair1 = (
        ('\\True Trên các tia chung gốc $%s$, điểm $%s$ nằm giữa $%s$ và $%s$; hai tia $%s%s$ và $%s%s$ trùng nhau' % (pO, pA1, pO, pB1, pO, pA1, pO, pB1),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ nên hai điểm $%s, %s$ nằm cùng phía đối với $%s$, do đó hai tia $%s%s$ và $%s%s$ trùng nhau.' % (pA1, pO, pB1, pA1, pB1, pO, pO, pA1, pO, pB1)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA1, pO, pA1, pB1),
         'Đúng? Khoan: trong hình vẽ $A_1$ NẰM GIỮA $O$ và $B_1$ nên tia $A_1O$ và tia $A_1B_1$ LÀ HAI TIA ĐỐI NHAU!! Hãy chọn khẳng định sai khác!'),
    )
    pair1 = (
        ('\\True Trên các tia chung gốc $%s$, điểm $%s$ nằm giữa $%s$ và $%s$; hai tia $%s%s$ và $%s%s$ trùng nhau' % (pO, pA1, pO, pB1, pO, pA1, pO, pB1),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ nên hai điểm $%s, %s$ nằm cùng phía đối với $%s$, do đó hai tia $%s%s$ và $%s%s$ trùng nhau.' % (pA1, pO, pB1, pA1, pB1, pO, pO, pA1, pO, pB1)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pA1, pO, pA1, pB1),
         'Sai. Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau chứ không trùng nhau.' % (pA1, pO, pB1, pA1, pO, pA1, pB1)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau; còn hai tia $%s%s$ và $%s%s$ cũng đối nhau' % (pA2, pA1, pA2, pA3, pB2, pB1, pB2, pB3),
         'Đúng. Điểm $%s$ nằm giữa $%s, %s$ trên $%s$ và điểm $%s$ nằm giữa $%s, %s$ trên $%s$, nên các cặp tia trên là các cặp tia đối nhau.' % (pA2, pA1, pA3, la, pB2, pB1, pB3, lb)),
        ('Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA1, pA3, pA2, pA3),
         'Sai. Hai tia $%s%s$ và $%s%s$ có hai gốc khác nhau ($%s \\ne %s$) nên không trùng nhau.' % (pA1, pA3, pA2, pA3, pA1, pA2)),
    )
    pair3 = (
        ('\\True Trên đường thẳng $%s$ có tất cả $6$ tia phân biệt có gốc là một trong các điểm $%s, %s, %s$' % (la, pA1, pA2, pA3),
         'Đúng. Có $3$ điểm $%s, %s, %s$ trên $%s$, mỗi điểm tạo thành $2$ tia đối nhau trên $%s$, tổng cộng có $3 \\cdot 2 = 6$ tia phân biệt.' % (pA1, pA2, pA3, la, la)),
        ('Trên đường thẳng $%s$ chỉ có $3$ tia phân biệt có gốc là một trong các điểm $%s, %s, %s$' % (la, pA1, pA2, pA3),
         'Sai. Mỗi điểm chia đường thẳng $%s$ thành $2$ tia đối nhau nên có $3 \\cdot 2 = 6$ tia phân biệt.' % la),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ cắt nhau tại điểm chung duy nhất là $%s$' % (pA1, pO, pA3, pO, pO),
         'Đúng. Tia $%s%s$ đi từ $%s$ qua $%s$ và tia $%s%s$ đi từ $%s$ qua $%s$, hai đường thẳng $%s%s$ và $%s%s$ cắt nhau tại $%s$, nên điểm chung duy nhất của hai tia là $%s$.' % (pA1, pO, pA1, pO, pA3, pO, pA3, pO, pA1, pO, pA3, pO, pO, pO)),
        ('Hai tia $%s%s$ và $%s%s$ có chung gốc là điểm $%s$' % (pA1, pB1, pA3, pB3, pO),
         'Sai. Tia $%s%s$ có gốc $%s$ và hướng về phía $%s$ (không chứa $%s$); tia $%s%s$ có gốc $%s$ và hướng về phía $%s$ (không chứa $%s$), nên hai tia này không chung gốc và không có điểm chung nào.' % (pA1, pB1, pA1, pB1, pO, pA3, pB3, pA3, pB3, pO)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
