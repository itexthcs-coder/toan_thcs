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


def bt_dang2_p2_b6_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P'], 4)
    p1_n, p2_n, p3_n, p4_n = pts
    a = random.choice([25, 42, 63, 78, 89])
    b = random.choice([91, 112, 135, 164, 179])
    c = 90
    d = 180
    vals = [(p1_n, a), (p2_n, b), (p3_n, c), (p4_n, d)]
    random.shuffle(vals)
    desc = ', '.join(['$\\widehat{%s} = %d^\\circ$' % (nm, deg) for nm, deg in vals])
    noidungcauhoi = ('Cho bốn góc có số đo lần lượt là %s. Xét tính đúng sai của các khẳng định sau:' % desc)
    pair1 = (
        ('\\True Góc $\\widehat{%s}$ là góc nhọn và góc $\\widehat{%s}$ là góc tù' % (p1_n, p2_n),
         'Đúng. Vì $0^\\circ < %d^\\circ < 90^\\circ$ nên $\\widehat{%s}$ là góc nhọn; vì $90^\\circ < %d^\\circ < 180^\\circ$ nên $\\widehat{%s}$ là góc tù.' % (a, p1_n, b, p2_n)),
        ('Cả hai góc $\\widehat{%s}$ và $\\widehat{%s}$ đều là góc tù' % (p1_n, p2_n),
         'Sai. $\\widehat{%s} = %d^\\circ < 90^\\circ$ là góc nhọn, chỉ có $\\widehat{%s} = %d^\\circ$ là góc tù.' % (p1_n, a, p2_n, b)),
    )
    pair2 = (
        ('\\True Góc $\\widehat{%s}$ là góc vuông và góc $\\widehat{%s}$ là góc bẹt' % (p3_n, p4_n),
         'Đúng. $\\widehat{%s} = 90^\\circ$ là góc vuông và $\\widehat{%s} = 180^\\circ$ là góc bẹt.' % (p3_n, p4_n)),
        ('Góc $\\widehat{%s}$ là góc tù và góc $\\widehat{%s}$ có số đo vượt quá góc bẹt' % (p3_n, p4_n),
         'Sai. $\\widehat{%s} = 90^\\circ$ là góc vuông, còn $\\widehat{%s} = 180^\\circ$ chính là góc bẹt.' % (p3_n, p4_n)),
    )
    pair3 = (
        ('\\True Trong bốn góc đã cho, có đúng $1$ góc nhỏ hơn góc vuông' % (),
         'Đúng. Chỉ có duy nhất $\\widehat{%s} = %d^\\circ < 90^\\circ$ nhỏ hơn góc vuông.' % (p1_n, a)),
        ('Trong bốn góc đã cho, có đúng $2$ góc nhỏ hơn góc vuông' % (),
         'Sai. Chỉ có $1$ góc nhỏ hơn góc vuông là $\\widehat{%s} = %d^\\circ$ (góc $90^\\circ$ bằng góc vuông).' % (p1_n, a)),
    )
    pair4 = (
        ('\\True Sắp xếp theo thứ tự tăng dần số đo ta được $\\widehat{%s} < \\widehat{%s} < \\widehat{%s} < \\widehat{%s}$' % (p1_n, p3_n, p2_n, p4_n),
         'Đúng. Vì $%d^\\circ < 90^\\circ < %d^\\circ < 180^\\circ$ nên $\\widehat{%s} < \\widehat{%s} < \\widehat{%s} < \\widehat{%s}$.' % (a, b, p1_n, p3_n, p2_n, p4_n)),
        ('Góc $\\widehat{%s}$ nhỏ hơn góc $\\widehat{%s}$' % (p2_n, p3_n),
         'Sai. Vì $%d^\\circ > 90^\\circ$ nên $\\widehat{%s} > \\widehat{%s}$.' % (b, p2_n, p3_n)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
