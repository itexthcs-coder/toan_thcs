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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang12_p3_b6_c8_hh6(self):
    v = random.choice(['O', 'I'])
    a = random.choice([25, 30, 35, 40])
    # Hinh gom 2 duong thang vuong goc xx', yy' tai O, them tia Ot nam trong goc xOy' (thu 4) hoac x'Oy (goc phan tu thu 1)
    # Dat tia Ot trong goc phan tu thu 1 (x'Oy), cach Ox' mot goc a < 45 hoac 25..40:
    # Cac goc ke: x'Ot = a, tOy = 90 - a, yOx = 90, xOy' = 90, y'Ox' = 90
    # Cac goc tao boi Ot voi 4 tia con lai:
    # + voi Ox': a (nhon)
    # + voi Oy : 90 - a (nhon)
    # + voi Ox : 180 - a (tu)
    # + voi Oy': 90 + a (tu)
    # Ngoai ra giua 4 tia cua 2 duong thang vuong goc co: 4 goc vuong (90) va 2 goc bet (180).
    # Hoi so goc tu (2) hoac so đo góc lớn nhất trong 2 góc tù (180 - a) hoac hiệu hai góc tù tạo với Ot!
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(-2.4,0) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.4,0) node[right] {$x\'$};\n'
        '\\draw[line width=1pt, ->] (O)--(0,-2.2) node[below] {$y\'$};\n'
        '\\draw[line width=1pt, ->] (O)--(0,2.2) node[above] {$y$};\n'
        '\\draw[line width=1pt, ->] (O)--(1.9,1.3) node[above right] {$t$};\n'
        '\\draw[line width=1pt] (-0.28,0)--(-0.28,0.28)--(0,0.28);\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    ask = random.choice(['max_tu', 'sum_tu', 'min_tu'])
    tu1 = 180 - a
    tu2 = 90 + a
    if ask == 'max_tu':
        ans = max(tu1, tu2)
        ask_txt = 'góc tù có số đo lớn hơn trong các góc tù đỉnh $%s$ trên hình có số đo bằng bao nhiêu độ' % v
        lg_end = 'Trong hai góc tù là $\\widehat{x%st} = 180^\\circ - %d^\\circ = %d^\\circ$ và $\\widehat{t%sy\'} = 90^\\circ + %d^\\circ = %d^\\circ$, góc lớn hơn là $%d^\\circ$.\\\\\nVậy đáp án là $%d$.' % (v, a, tu1, v, a, tu2, ans, ans)
    elif ask == 'min_tu':
        ans = min(tu1, tu2)
        ask_txt = 'góc tù có số đo nhỏ hơn trong các góc tù đỉnh $%s$ trên hình có số đo bằng bao nhiêu độ' % v
        lg_end = 'Trong hai góc tù là $\\widehat{x%st} = %d^\\circ$ và $\\widehat{t%sy\'} = %d^\\circ$, góc nhỏ hơn là $%d^\\circ$.\\\\\nVậy đáp án là $%d$.' % (v, tu1, v, tu2, ans, ans)
    else:
        ans = tu1 + tu2
        ask_txt = 'tổng số đo của tất cả các góc tù có đỉnh $%s$ trên hình bằng bao nhiêu độ' % v
        lg_end = 'Trên hình chỉ có $2$ góc tù là $\\widehat{x%st} = 180^\\circ - %d^\\circ = %d^\\circ$ và $\\widehat{t%sy\'} = 90^\\circ + %d^\\circ = %d^\\circ$.\\\\\nTổng số đo của chúng là: $%d^\\circ + %d^\\circ = %d^\\circ$. Vậy đáp án là $%d$.' % (v, a, tu1, v, a, tu2, tu1, tu2, ans, ans)
    noidungcauhoi = ('Cho hai đường thẳng $xx\'$ và $yy\'$ vuông góc với nhau tại $%s$, tia $%st$ nằm trong góc $\\widehat{x\'%sy}$ sao cho $\\widehat{x\'%st} = %d^\\circ$ (như hình vẽ). Biết $\\widehat{x%st} = 180^\\circ - %d^\\circ$ và $\\widehat{t%sy\'} = 90^\\circ + %d^\\circ$. Hỏi %s?\\\\\n%s' % (v, v, v, v, a, v, a, v, a, ask_txt, tikz))
    kq_str = str(ans)
    loigiai = ('Hai đường thẳng $xx\'$ và $yy\'$ vuông góc tạo ra $4$ góc vuông và $2$ góc bẹt; tia $%st$ tạo với $%sx\', %sy$ hai góc nhọn ($%d^\\circ$ và $%d^\\circ$) và tạo với $%sx, %sy\'$ hai góc tù.\\\\\n%s' % (v, v, v, a, 90 - a, v, v, lg_end))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
