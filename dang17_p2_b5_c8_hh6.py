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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang17_p2_b5_c8_hh6(self):
    # Real-world 2: Goc sut bong da (H.8.42 SGK tr.58)
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 6)
    pA, pB, pC, pM, pN, pP = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (1.5,2.6);\n'
        '\\coordinate (C) at (4.5,2.6);\n'
        '\\coordinate (A) at (2.2,0);\n'
        '\\draw[line width=1pt] (B)--(C);\n'
        '\\draw[line width=1pt] (0.5,2.6)--(5.5,2.6);\n'
        '\\draw[line width=1pt, dashed, ->] (A)--(1.24,3.64);\n'
        '\\draw[line width=1pt, dashed, ->] (A)--(5.36,3.56);\n'
        '\\fill (A) circle (1.3pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1.3pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1.3pt) node[below right] {$%s$};\n'
        '\\fill (2.9,2.6) circle (1.3pt) node[above] {$%s$};\n'
        '\\fill (3.1,1.6) circle (1.3pt) node[right] {$%s$};\n'
        '\\fill (0.8,1.5) circle (1.3pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pM, pN, pP)
    noidungcauhoi = ('Trong một trận bóng đá, cầu thủ ở vị trí $%s$ chuẩn bị sút bóng vào khung thành có hai cột dọc tại $%s$ và $%s$. Thủ môn đứng tại điểm $%s$ nằm giữa $%s$ và $%s$, hậu vệ đội bạn đứng tại $%s$ và tiền đạo đội nhà đứng tại $%s$ như sơ đồ góc sút $\\widehat{%s%s%s}$ dưới đây:\\\\\n%s' % (pA, pB, pC, pM, pB, pC, pN, pP, pB, pA, pC, tikz))
    pair1 = (
        ('\\True Đỉnh của góc sút là vị trí cầu thủ $%s$ và hai cạnh của góc sút là hai tia $%s%s, %s%s$' % (pA, pA, pB, pA, pC),
         'Đúng. Hai tia kẻ từ vị trí sút $%s$ đi qua hai cột dọc $%s, %s$ tạo thành góc sút $\\widehat{%s%s%s}$.' % (pA, pB, pC, pB, pA, pC)),
        ('Hai cạnh của góc sút là đoạn thẳng $%s%s$ và hai cột dọc $%s, %s$' % (pB, pC, pB, pC),
         'Sai. Hai cạnh của góc sút là hai tia $%s%s$ và $%s%s$.' % (pA, pB, pA, pC)),
    )
    pair2 = (
        ('\\True Thủ môn $%s$ và hậu vệ $%s$ đều nằm trong góc sút $\\widehat{%s%s%s}$' % (pM, pN, pB, pA, pC),
         'Đúng. $%s$ nằm giữa hai cột dọc $%s, %s$ nên nằm trong góc sút; $%s$ cũng nằm trong phần giới hạn bởi hai tia $%s%s, %s%s$.' % (pM, pB, pC, pN, pA, pB, pA, pC)),
        ('Thủ môn $%s$ nằm trên đường thẳng $%s%s$ nên không nằm trong góc sút $\\widehat{%s%s%s}$' % (pM, pB, pC, pB, pA, pC),
         'Sai. $%s$ nằm giữa hai điểm $%s, %s$ thuộc hai cạnh góc nên $%s$ nằm trong góc sút $\\widehat{%s%s%s}$.' % (pM, pB, pC, pM, pB, pA, pC)),
    )
    pair3 = (
        ('\\True Tiền đạo $%s$ đứng ngoài góc sút $\\widehat{%s%s%s}$' % (pP, pB, pA, pC),
         'Đúng. Vị trí $%s$ nằm bên trái tia $%s%s$ nên nằm bên ngoài góc sút $\\widehat{%s%s%s}$.' % (pP, pA, pB, pB, pA, pC)),
        ('Cả ba cầu thủ $%s, %s, %s$ đều nằm trong góc sút $\\widehat{%s%s%s}$' % (pM, pN, pP, pB, pA, pC),
         'Sai. Tiền đạo $%s$ đứng bên ngoài góc sút $\\widehat{%s%s%s}$.' % (pP, pB, pA, pC)),
    )
    pair4 = (
        ('\\True Nếu một hậu vệ khác đứng ngay tại chân cột dọc $%s$ thì vị trí đó không phải điểm trong của góc sút $\\widehat{%s%s%s}$' % (pB, pB, pA, pC),
         'Đúng. Điểm $%s$ nằm trên cạnh $%s%s$ của góc nên không phải là điểm trong của góc $\\widehat{%s%s%s}$.' % (pB, pA, pB, pB, pA, pC)),
        ('Nếu cầu thủ $%s$ di chuyển đến đứng giữa hai cột dọc $%s, %s$ thì vẫn sút được vào góc bẹt tạo bởi $%s%s$ và $%s%s$' % (pA, pB, pC, pA, pB, pA, pC),
         'Sai. Khi $%s$ đứng giữa $%s, %s$ thì hai tia $%s%s, %s%s$ đối nhau tạo góc bẹt $\\widehat{%s%s%s}$, không còn là trường hợp góc sút hướng từ ngoài vào cầu môn nữa.' % (pA, pB, pC, pA, pB, pA, pC, pB, pA, pC)),
    )
    # Wait: the false distractor above says "vẫn sút được vào góc bẹt", let's replace with a cleaner geometric statement!
    pair4 = (
        ('\\True Nếu hậu vệ đứng ngay tại chân cột dọc $%s$ thì vị trí đó không phải là điểm trong của góc sút $\\widehat{%s%s%s}$' % (pB, pB, pA, pC),
         'Đúng. Điểm $%s$ nằm trên cạnh $%s%s$ của góc nên không phải là điểm trong của góc $\\widehat{%s%s%s}$.' % (pB, pA, pB, pB, pA, pC)),
        ('Nếu đặt một quả bóng khác tại đúng điểm $%s$ và nối hai tia $%s%s, %s%s$ thì ta thu được hai góc bằng nhau là tia đối' % (pA, pA, pB, pA, pC),
         'Sai. Từ $%s$ nối tới $%s, %s$ không thẳng hàng nên $%s%s, %s%s$ không phải hai tia đối nhau.' % (pA, pB, pC, pA, pB, pA, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
