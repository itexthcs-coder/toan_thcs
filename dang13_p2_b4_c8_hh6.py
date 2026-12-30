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


def bt_dang13_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pM, pC, pN, pB = pts
    k = random.choice([2, 3, 4])
    cb = random.choice([2, 4])
    ac = k * cb
    ab = ac + cb
    mc = ac // 2
    cn = cb // 2
    mn = mc + cn
    an = ac + cn
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %d\\text{ cm}$. Lấy điểm $%s$ nằm giữa $%s$ và $%s$ sao cho $%s%s = %d \\cdot %s%s$. Gọi $%s, %s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$.' % (pA, pB, ab, pC, pA, pB, pA, pC, k, pC, pB, pM, pN, pA, pC, pC, pB))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$' % (pC, pB, cb, pA, pC, ac),
         'Đúng. Vì $%s$ nằm giữa $%s, %s$ nên $%s%s + %s%s = %s%s = %d\\text{ cm}$. Thay $%s%s = %d \\cdot %s%s$ được $(%d + 1)%s%s = %d$, suy ra $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$.' % (pC, pA, pB, pA, pC, pC, pB, pA, pB, ab, pA, pC, k, pC, pB, k, pC, pB, ab, pC, pB, cb, pA, pC, ac)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pC, pB, ab // k),
         'Sai. $%s%s$ bằng $\\dfrac{1}{%d}$ độ dài $%s%s$, không phải $\\dfrac{1}{%d}$ của $%s%s$; ta có $%s%s = %d\\text{ cm}$.' % (pC, pB, k + 1, pA, pB, k, pA, pB, pC, pB, cb)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pN, mn),
         'Đúng. Ta có $%s%s = \\dfrac{%s%s}{2} = %d\\text{ cm}$ và $%s%s = \\dfrac{%s%s}{2} = %d\\text{ cm}$, nên $%s%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pC, pA, pC, mc, pC, pN, pC, pB, cn, pM, pN, mc, cn, mn)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pN, mn + 2),
         'Sai. Ta có $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (pM, pN, pA, pB, ab, mn)),
    )
    pair3 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pN, an),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pC, pA, pN, pA, pN, pA, pC, pC, pN, ac, cn, an)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pB, mc + cb + 2),
         'Sai. Ta có $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pB, pM, pC, pC, pB, mc, cb, mc + cb)),
    )
    pair4 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ gấp $%d$ lần độ dài đoạn thẳng $%s%s$' % (pA, pM, k, pC, pN),
         'Đúng. Vì $%s%s = %d \\cdot %s%s$ nên nửa của $%s%s$ là $%s%s$ cũng gấp $%d$ lần nửa của $%s%s$ là $%s%s$ ($%d = %d \\cdot %d$).' % (pA, pC, k, pC, pB, pA, pC, pA, pM, k, pC, pB, pC, pN, mc, k, cn)),
        ('Độ dài đoạn thẳng $%s%s$ bằng độ dài đoạn thẳng $%s%s$' % (pA, pM, pC, pN),
         'Sai. Ta có $%s%s = %d\\text{ cm}$ còn $%s%s = %d\\text{ cm}$ ($%d \\neq %d$).' % (pA, pM, mc, pC, pN, cn, mc, cn)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
