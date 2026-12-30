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


def bt_dang20_p2_b5_c8_hh6(self):
    # Real-world 5: Vung chieu sang cua camera an ninh dat tai goc san O
    pts = random.sample(['A', 'B', 'C', 'D', 'E'], 5)
    pA, pB, pC, pD, pE = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.6,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.4,3.1) node[above right] {$y$};\n'
        '\\fill (O) circle (1.3pt) node[below left] {$O$};\n'
        '\\fill (2.6,1.2) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (3.5,2.0) circle (1.2pt) node[right] {$%s$};\n'
        '\\fill (2.2,0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (1.4,1.81) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (0.6,2.2) circle (1.2pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE)
    noidungcauhoi = ('Một camera an ninh đặt tại góc sân $O$ có vùng quét giới hạn bởi góc $\\widehat{xOy}$ (không phải góc bẹt). Người ta đánh dấu năm vị trí $%s, %s, %s, %s, %s$ trên sân như sơ đồ dưới đây:\\\\\n%s' % (pA, pB, pC, pD, pE, tikz))
    pair1 = (
        ('\\True Hai vị trí $%s$ và $%s$ đều nằm hoàn toàn bên trong góc quét $\\widehat{xOy}$ của camera' % (pA, pB),
         'Đúng. Trên sơ đồ, cả $%s$ và $%s$ đều là điểm trong của góc $xOy$.' % (pA, pB)),
        ('Chỉ có vị trí $%s$ nằm trong góc quét $\\widehat{xOy}$, còn vị trí $%s$ nằm ngoài góc' % (pA, pB),
         'Sai. Cả $%s$ và $%s$ đều nằm bên trong hai tia biên $Ox, Oy$.' % (pA, pB)),
    )
    pair2 = (
        ('\\True Hai vị trí $%s$ và $%s$ nằm đúng trên hai tia biên (hai cạnh) của góc quét nên không phải điểm trong của góc $xOy$' % (pC, pD),
         'Đúng. $%s \\in Ox$ và $%s \\in Oy$ nên chúng nằm trên hai cạnh của góc $xOy$, không là điểm trong.' % (pC, pD)),
        ('Vị trí $%s$ là một điểm trong của góc $xOy$' % pC,
         'Sai. Điểm $%s$ nằm trên cạnh $Ox$ của góc $xOy$ nên không là điểm trong.' % pC),
    )
    pair3 = (
        ('\\True Vị trí $%s$ nằm ở điểm mù bên ngoài góc quét $\\widehat{xOy}$' % pE,
         'Đúng. Điểm $%s$ nằm phía trên ngoài tia biên $Oy$ nên không nằm trong góc $xOy$.' % pE),
        ('Nếu nối $%s$ với $%s$ thì mọi điểm nằm giữa $%s$ và $%s$ đều nằm trong góc quét $\\widehat{xOy}$' % (pC, pE, pC, pE),
         'Sai. Vì $%s$ nằm ngoài góc $xOy$ nên phần đoạn thẳng $%s%s$ ở phía gần $%s$ cũng nằm ngoài góc $xOy$.' % (pE, pC, pE, pE)),
    )
    pair4 = (
        ('\\True Mọi điểm nằm giữa hai vị trí $%s$ và $%s$ trên đoạn thẳng $%s%s$ đều nằm trong góc quét $\\widehat{xOy}$' % (pC, pD, pC, pD),
         'Đúng. Vì $%s \\in Ox$ ($%s \\neq O$) và $%s \\in Oy$ ($%s \\neq O$) nên mọi điểm nằm giữa $%s$ và $%s$ đều là điểm trong của góc $xOy$.' % (pC, pC, pD, pD, pC, pD)),
        ('Nếu nâng góc quét rộng thêm bằng cách xoay tia $Oy$ thành tia đối của tia $Ox$ thì ta được một góc nhọn tại $O$' % (),
         'Sai. Khi hai tia $Ox, Oy$ đối nhau, góc tạo thành tại $O$ là góc bẹt.' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
