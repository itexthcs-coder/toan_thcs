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


def bt_dang6_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'I', 'K', 'N'], 4)
    pA, pB, pM, pN = pts
    ab = random.choice([8, 10, 12, 14])
    h = ab // 2
    ma_diff = h - 1
    mb_diff = ab - ma_diff
    na_big = h + 1
    nb_big = h + 1
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %d\\text{ cm}$ và hai điểm $%s, %s$. Biết $%s%s = %d\\text{ cm}, %s%s = %d\\text{ cm}$ và $%s%s = %s%s = %d\\text{ cm}$.' % (pA, pB, ab, pM, pN, pM, pA, ma_diff, pM, pB, mb_diff, pN, pA, pN, pB, na_big))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pM, pA, pB),
         'Đúng. Vì $%s%s + %s%s = %d + %d = %d\\text{ cm} = %s%s$ nên điểm $%s$ nằm giữa $%s$ và $%s$.' % (pM, pA, pM, pB, ma_diff, mb_diff, ab, pA, pB, pM, pA, pB)),
        ('Điểm $%s$ không thuộc đoạn thẳng $%s%s$' % (pM, pA, pB),
         'Sai. Vì $%s%s + %s%s = %s%s$ nên $%s$ nằm giữa $%s$ và $%s$, tức là $%s$ thuộc đoạn thẳng $%s%s$.' % (pM, pA, pM, pB, pA, pB, pM, pA, pB, pM, pA, pB)),
    )
    pair2 = (
        ('\\True Điểm $%s$ không phải là trung điểm của đoạn thẳng $%s%s$' % (pM, pA, pB),
         'Đúng. Tuy $%s$ nằm giữa $%s$ và $%s$ nhưng $%s%s = %d\\text{ cm} \\neq %d\\text{ cm} = %s%s$ nên $%s$ không là trung điểm của $%s%s$.' % (pM, pA, pB, pM, pA, ma_diff, mb_diff, pM, pB, pM, pA, pB)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pM, pA, pB),
         'Sai. Vì $%s%s \\neq %s%s$ ($%d \\neq %d$) nên $%s$ không là trung điểm của $%s%s$.' % (pM, pA, pM, pB, ma_diff, mb_diff, pM, pA, pB)),
    )
    pair3 = (
        ('\\True Điểm $%s$ không nằm giữa hai điểm $%s$ và $%s$' % (pN, pA, pB),
         'Đúng. Vì $%s%s + %s%s = %d + %d = %d\\text{ cm} > %d\\text{ cm} = %s%s$ nên $%s$ không nằm giữa $%s$ và $%s$.' % (pN, pA, pN, pB, na_big, nb_big, na_big + nb_big, ab, pA, pB, pN, pA, pB)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pN, pA, pB),
         'Sai. Mặc dù $%s%s = %s%s = %d\\text{ cm}$ nhưng $%s%s + %s%s = %d\\text{ cm} \\neq %s%s$, tức $%s$ không nằm giữa $%s$ và $%s$, nên $%s$ không là trung điểm.' % (pN, pA, pN, pB, na_big, pN, pA, pN, pB, na_big + nb_big, pA, pB, pN, pA, pB, pN)),
    )
    pair4 = (
        ('\\True Khoảng cách từ điểm $%s$ tới trung điểm $I$ của đoạn thẳng $%s%s$ bằng $1\\text{ cm}$' % (pM, pA, pB),
         'Đúng. Trung điểm $I$ của $%s%s$ nằm giữa $%s, %s$ và có $I%s = %d\\text{ cm}$. Trên đoạn $%s%s$, vì $%s%s = %d\\text{ cm} < %d\\text{ cm} = I%s$ nên $%s$ nằm giữa $%s$ và $I$, suy ra $%sI = I%s - %s%s = %d - %d = 1\\text{ (cm)}$.' % (pA, pB, pA, pB, pA, h, pA, pB, pM, pA, ma_diff, h, pA, pM, pA, pM, pA, pM, pA, h, ma_diff)),
        ('Khoảng cách từ điểm $%s$ tới trung điểm $I$ của đoạn thẳng $%s%s$ bằng $2\\text{ cm}$' % (pM, pA, pB),
         'Sai. Trung điểm $I$ cách $%s$ một khoảng $%d\\text{ cm}$, còn $%s$ cách $%s$ một khoảng $%d\\text{ cm}$ trên đoạn $%s%s$ nên $%sI = %d - %d = 1\\text{ cm}$.' % (pA, h, pM, pA, ma_diff, pA, pB, pM, h, ma_diff)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
