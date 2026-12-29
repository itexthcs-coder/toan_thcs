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

def bt_dang20_p2_b1_c8_hh6(self):
    sport = random.choice(['sân bóng chuyền', 'sân cầu lông', 'sân bóng rổ'])
    L = random.choice([18, 20, 24, 28])
    W = random.choice([10, 12, 14, 16])
    half_L = L // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.0,3.0);\n'
        '\\coordinate (B) at (5.0,3.0);\n'
        '\\coordinate (C) at (5.0,0.8);\n'
        '\\coordinate (D) at (1.0,0.8);\n'
        '\\coordinate (M) at (1.0,1.9);\n'
        '\\coordinate (N) at (5.0,1.9);\n'
        '\\coordinate (O) at (3.0,1.9);\n'
        '\\draw[line width=1pt] (0.4,3.0)--(5.6,3.0);\n'
        '\\draw[line width=1pt] (0.4,1.9)--(5.6,1.9);\n'
        '\\draw[line width=1pt] (0.4,0.8)--(5.6,0.8);\n'
        '\\draw[line width=1pt] (1.0,0.3)--(1.0,3.5);\n'
        '\\draw[line width=1pt] (5.0,0.3)--(5.0,3.5);\n'
        '\\draw[line width=1pt, dashed] (0.55,3.25)--(5.45,0.55);\n'
        '\\fill (A) circle (1.2pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1.2pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1.2pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1.2pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1.2pt) node[below left] {$M$};\n'
        '\\fill (N) circle (1.2pt) node[above right] {$N$};\n'
        '\\fill (O) circle (1.2pt) node[above right=2pt] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Khi kẻ vạch một %s hình chữ nhật $ABCD$ có chiều dài $AD = BC = %d\\text{ m}$ và chiều rộng $AB = CD = %d\\text{ m}$, người ta kẻ các đường biên $AB, BC, CD, DA$, đường giữa sân $MN$ song song với hai đường biên ngang ($M$ là trung điểm $AD$, $N$ là trung điểm $BC$) và kéo căng dây đường chéo $AC$ cắt $MN$ tại $O$ để kiểm tra đối xứng (như hình vẽ).\\\\\n%s' % (sport, L, W, tikz))
    pair1 = (
        ('\\True Ba đường thẳng $AB, MN, CD$ đôi một song song với nhau ($AB // MN // CD$)' % (),
         'Đúng. Trong hình chữ nhật $ABCD$, $AB // CD$, lại có đường giữa sân $MN$ song song với hai cạnh biên ngang nên $AB // MN // CD$.'),
        ('Hai đường thẳng $AD$ và $BC$ cắt nhau tại một điểm nằm ngoài sân' % (),
         'Sai. Hai đường biên dọc $AD$ và $BC$ của hình chữ nhật song song với nhau ($AD // BC$) nên không cắt nhau.'),
    )
    pair2 = (
        ('\\True Ba điểm $A, O, C$ thẳng hàng và $O$ là giao điểm của đường thẳng $AC$ với đường thẳng $MN$' % (),
         'Đúng. Dây căng thẳng $AC$ đi qua $O$ và cắt $MN$ tại $O$, nên $A, O, C$ thẳng hàng và $O$ là giao điểm của $AC$ với $MN$.'),
        ('Hai đường thẳng $AC$ và $MN$ song song với nhau' % (),
         'Sai. Đường thẳng $AC$ và đường thẳng $MN$ có điểm chung duy nhất là $O$, nên chúng cắt nhau tại $O$.'),
    )
    pair3 = (
        ('\\True Khoảng cách dọc theo biên từ góc sân $A$ đến điểm giữa biên $M$ bằng $%d\\text{ m}$ và ba điểm $A, M, D$ thẳng hàng' % half_L,
         'Đúng. Vì $A, M, D$ cùng nằm trên đường biên dọc $AD$ và $M$ chia đôi $AD = %d\\text{ m}$ nên $AM = \\dfrac{%d}{2} = %d\\text{ m}$.' % (L, L, half_L)),
        ('Ba điểm $M, O, B$ thẳng hàng' % (),
         'Sai. Đường thẳng $MN$ đi qua $M$ và $O$, còn điểm $B$ nằm trên đường biên $AB$ song song với $MN$ nên $B \\notin MN$, do đó $M, O, B$ không thẳng hàng.'),
    )
    pair4 = (
        ('\\True Đường thẳng $MN$ cắt đường thẳng $AD$ tại $M$ và cắt đường thẳng $BC$ tại $N$' % (),
         'Đúng. Theo hình vẽ, điểm $M$ là giao điểm của $MN$ và $AD$, điểm $N$ là giao điểm của $MN$ và $BC$.'),
        ('Trong các điểm $A, B, C, D, M, N, O$, đường thẳng $AC$ đi qua đúng $4$ điểm' % (),
         'Sai. Đường thẳng $AC$ chỉ đi qua đúng $3$ điểm là $A, O, C$.'),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
