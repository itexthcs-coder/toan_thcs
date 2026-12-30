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


def bt_dang15_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pM, pB, pN, pC = pts
    ab = random.choice([4, 6, 8])
    bc = random.choice([6, 8, 10])
    while bc == ab:
        bc = random.choice([6, 8, 10])
    ac = ab + bc
    mb = ab // 2
    bn = bc // 2
    mn = mb + bn
    an = ab + bn
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %d\\text{ cm}$. Trên tia đối của tia $%s%s$, lấy điểm $%s$ sao cho $%s%s = %d\\text{ cm}$. Gọi $%s, %s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$.' % (pA, pB, ab, pB, pA, pC, pB, pC, bc, pM, pN, pA, pB, pB, pC))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s, %s$ và độ dài $%s%s = %d\\text{ cm}$' % (pB, pA, pC, pA, pC, ac),
         'Đúng. Vì $%s$ thuộc tia đối của tia $%s%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pC, pB, pA, pB, pA, pC, pA, pC, pA, pB, pB, pC, ab, bc, ac)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pC, abs(ab - bc)),
         'Sai. $%s$ nằm trên tia đối của tia $%s%s$ nên $%s$ nằm giữa $%s, %s$, do đó $%s%s = %d + %d = %d\\text{ (cm)}$.' % (pC, pB, pA, pB, pA, pC, pA, pC, ab, bc, ac)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pN, mn),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pB, pM, pN, pM, pN, pM, pB, pB, pN, mb, bn, mn)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pN, abs(mb - bn)),
         'Sai. Hai điểm $%s, %s$ nằm khác phía đối với $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pN, pB, pM, pN, pM, pB, pB, pN, mb, bn, mn)),
    )
    pair3 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pN, an),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pB, pA, pN, pA, pN, pA, pB, pB, pN, ab, bn, an)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pC, mb + bc + 2),
         'Sai. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pB, pM, pC, pM, pC, pM, pB, pB, pC, mb, bc, mb + bc)),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pB, pM, pB, pN),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ chung gốc $%s$ và ngược hướng nhau.' % (pB, pM, pN, pB, pM, pB, pN, pB)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pB, pM, pN),
         'Sai. Tuy $%s$ nằm giữa $%s$ và $%s$ nhưng $%s%s = %d\\text{ cm} \\neq %d\\text{ cm} = %s%s$ nên $%s$ không là trung điểm của $%s%s$.' % (pB, pM, pN, pM, pB, mb, bn, pB, pN, pB, pM, pN)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
