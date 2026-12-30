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
def bt_dang9_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    a = random.choice([4, 5, 6])
    b = random.choice([5, 7, 8])
    collinear = random.choice([True, False])
    if collinear:
        c = a + b
        noidungcauhoi = ('Cho ba điểm $%s, %s, %s$ thỏa mãn $%s%s = %d\\text{ cm}$, $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$.' % (pA, pB, pC, pA, pB, a, pB, pC, b, pA, pC, c))
        pair1 = (
            ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pB, pA, pC),
             'Đúng. Vì $%s%s + %s%s = %d + %d = %d = %s%s$ nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.' % (pA, pB, pB, pC, a, b, c, pA, pC, pB, pA, pC)),
            ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pA, pB, pC),
             'Sai. Độ dài lớn nhất là $%s%s = %d\\text{ cm}$ nên $%s$ là điểm nằm giữa $%s$ và $%s$.' % (pA, pC, c, pB, pA, pC)),
        )
        pair2 = (
            ('\\True Ba điểm $%s, %s, %s$ thẳng hàng' % (pA, pB, pC),
             'Đúng. Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên ba điểm $%s, %s, %s$ cùng nằm trên một đường thẳng (thẳng hàng).' % (pB, pA, pC, pA, pB, pC)),
            ('Ba điểm $%s, %s, %s$ không thẳng hàng' % (pA, pB, pC),
             'Sai. Vì $%s%s + %s%s = %s%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra ba điểm thẳng hàng.' % (pA, pB, pB, pC, pA, pC, pB, pA, pC)),
        )
        pair3 = (
            ('\\True Khoảng cách giữa hai điểm $%s$ và $%s$ bằng $%d\\text{ cm}$' % (pA, pC, c),
             'Đúng. Khoảng cách giữa $%s$ và $%s$ chính là độ dài đoạn thẳng $%s%s = %d\\text{ cm}$.' % (pA, pC, pA, pC, c)),
            ('Điểm $%s$ không thuộc đoạn thẳng $%s%s$' % (pB, pA, pC),
             'Sai. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ thuộc đoạn thẳng $%s%s$.' % (pB, pA, pC, pB, pA, pC)),
        )
        pair4 = (
            ('\\True Đoạn thẳng $%s%s$ dài hơn đoạn thẳng $%s%s$ là $%d\\text{ cm}$' % (pA, pC, pA, pB, b),
             'Đúng. Ta có $%s%s - %s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pC, pA, pB, c, a, b)),
            ('Hai đoạn thẳng $%s%s$ và $%s%s$ có tổng độ dài bằng độ dài đoạn thẳng $%s%s$' % (pA, pC, pB, pC, pA, pB),
             'Sai. Ta có $%s%s + %s%s = %d + %d = %d\\text{ cm} \\ne %d\\text{ cm} = %s%s$.' % (pA, pC, pB, pC, c, b, c + b, a, pA, pB)),
        )
    else:
        c = a + b - 2
        noidungcauhoi = ('Cho ba điểm $%s, %s, %s$ thỏa mãn $%s%s = %d\\text{ cm}$, $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$.' % (pA, pB, pC, pA, pB, a, pB, pC, b, pA, pC, c))
        pair1 = (
            ('\\True Điểm $%s$ không nằm giữa hai điểm $%s$ và $%s$' % (pB, pA, pC),
             'Đúng. Nếu $%s$ nằm giữa $%s$ và $%s$ thì phải có $%s%s = %s%s + %s%s = %d\\text{ cm}$, nhưng thực tế $%s%s = %d\\text{ cm} < %d\\text{ cm}$.' % (pB, pA, pC, pA, pC, pA, pB, pB, pC, a + b, pA, pC, c, a + b)),
            ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pB, pA, pC),
             'Sai. Ta có $%s%s + %s%s = %d + %d = %d \\ne %d = %s%s$, nên $%s$ không nằm giữa $%s$ và $%s$.' % (pA, pB, pB, pC, a, b, a + b, c, pA, pC, pB, pA, pC)),
        )
        pair2 = (
            ('\\True Trong ba điểm $%s, %s, %s$ không có điểm nào nằm giữa hai điểm còn lại' % (pA, pB, pC),
             'Đúng. Kiểm tra cả ba tổng: $%d + %d \\ne %d$, $%d + %d \\ne %d$, $%d + %d \\ne %d$, nên không có điểm nào nằm giữa hai điểm còn lại.' % (a, b, c, a, c, b, b, c, a)),
            ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pC, pA, pB),
             'Sai. Vì $%s%s + %s%s = %d + %d = %d \\ne %d = %s%s$ nên $%s$ không nằm giữa $%s$ và $%s$.' % (pA, pC, pC, pB, c, b, c + b, a, pA, pB, pC, pA, pB)),
        )
        pair3 = (
            ('\\True Ba điểm $%s, %s, %s$ không thẳng hàng' % (pA, pB, pC),
             'Đúng. Nếu ba điểm thẳng hàng thì phải có một điểm nằm giữa hai điểm còn lại, nhưng điều này không xảy ra (vì tổng hai đoạn bất kì luôn lớn hơn đoạn còn lại).' % ()),
            ('Ba điểm $%s, %s, %s$ thẳng hàng' % (pA, pB, pC),
             'Sai. Ba điểm không có điểm nào nằm giữa hai điểm còn lại nên ba điểm $%s, %s, %s$ không thẳng hàng.' % (pA, pB, pC)),
        )
        pair4 = (
            ('\\True $%s%s + %s%s > %s%s$' % (pA, pB, pB, pC, pA, pC),
             'Đúng. Ta có $%d + %d = %d > %d$.' % (a, b, a + b, c)),
            ('$%s%s$ là đoạn thẳng ngắn nhất trong ba đoạn thẳng $%s%s, %s%s, %s%s$' % (pA, pC, pA, pB, pB, pC, pA, pC),
             'Sai. Trong ba số $%d, %d, %d$, số nhỏ nhất là $%d < %d$, tức là $%s%s$ ngắn hơn $%s%s$.' % (a, b, c, a, c, pA, pB, pA, pC)),
        )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
