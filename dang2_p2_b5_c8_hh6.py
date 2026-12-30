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


def bt_dang2_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 3)
    pA, pB, pC = pts
    r1, r2 = random.choice([('x', 'y'), ('m', 'n')])
    noidungcauhoi = ('Cho đường thẳng $%s%s$. Lấy hai điểm phân biệt $%s, %s$ nằm trên đường thẳng $%s%s$ và điểm $%s$ nằm ngoài đường thẳng $%s%s$.' % (r1, r2, pA, pB, r1, r2, pC, r1, r2))
    pair1 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau nên góc $%s%s%s$ là góc bẹt' % (pA, r1, pA, r2, r1, pA, r2),
         'Đúng. Vì điểm $%s$ thuộc đường thẳng $%s%s$ nên hai tia $%s%s$ và $%s%s$ đối nhau, tạo thành góc bẹt $\\widehat{%s%s%s}$.' % (pA, r1, r2, pA, r1, pA, r2, r1, pA, r2)),
        ('Góc $%s%s%s$ là một góc bẹt' % (r1, pA, pC),
         'Sai. Vì $%s \\notin %s%s$ nên hai tia $%s%s$ và $%s%s$ không đối nhau, do đó $\\widehat{%s%s%s}$ không phải góc bẹt.' % (pC, r1, r2, pA, r1, pA, pC, r1, pA, pC)),
    )
    pair2 = (
        ('\\True Góc $%s%s%s$ là một góc bẹt đỉnh $%s$' % (r1, pB, r2, pB),
         'Đúng. Vì điểm $%s$ nằm trên đường thẳng $%s%s$ nên hai tia $%s%s, %s%s$ đối nhau, tạo thành góc bẹt đỉnh $%s$.' % (pB, r1, r2, pB, r1, pB, r2, pB)),
        ('Chỉ có duy nhất một góc bẹt được tạo thành từ các điểm $%s, %s$ trên đường thẳng $%s%s$' % (pA, pB, r1, r2),
         'Sai. Có $2$ góc bẹt là góc bẹt đỉnh $%s$ ($\\widehat{%s%s%s}$) và góc bẹt đỉnh $%s$ ($\\widehat{%s%s%s}$).' % (pA, r1, pA, r2, pB, r1, pB, r2)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ tạo thành một góc đỉnh $%s$ không phải là góc bẹt' % (pA, r2, pA, pC, pA),
         'Đúng. Điểm $%s$ nằm ngoài đường thẳng $%s%s$ nên $%s%s$ và $%s%s$ không đối nhau (cũng không trùng nhau), tạo thành góc không bẹt đỉnh $%s$.' % (pC, r1, r2, pA, r2, pA, pC, pA)),
        ('Hai tia trùng nhau luôn tạo thành một góc bẹt' % (),
         'Sai. Góc bẹt chỉ được tạo thành bởi hai tia đối nhau.' % ()),
    )
    pair4 = (
        ('\\True Tại đỉnh $%s$, khi nối $%s$ với $%s$ có tất cả $3$ góc đỉnh $%s$ (kể cả góc bẹt)' % (pA, pA, pC, pA),
         'Đúng. Ba tia chung gốc $%s$ là $%s%s, %s%s, %s%s$ tạo thành $3$ góc là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và góc bẹt $\\widehat{%s%s%s}$.' % (pA, pA, r1, pA, pC, pA, r2, r1, pA, pC, pC, pA, r2, r1, pA, r2)),
        ('Tại đỉnh $%s$, hai tia $%s%s$ và $%s%s$ đối nhau nên có góc bẹt $\\widehat{%s%s%s}$' % (pC, pC, pA, pC, pB, pA, pC, pB),
         'Sai. Ba điểm $%s, %s, %s$ không thẳng hàng nên hai tia $%s%s, %s%s$ không đối nhau.' % (pA, pB, pC, pC, pA, pC, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
