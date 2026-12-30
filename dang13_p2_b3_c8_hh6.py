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
def bt_dang13_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    ab = random.choice([7, 8, 9, 10])
    bc = random.choice([3, 4, 5])
    sum_ac = ab + bc
    diff_ac = ab - bc
    noidungcauhoi = ('Cho ba điểm $%s, %s, %s$ cùng nằm trên một đường thẳng, biết $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$.' % (pA, pB, pC, pA, pB, ab, pB, pC, bc))
    pair1 = (
        ('\\True Nếu điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ thì $%s%s = %d\\text{ cm}$' % (pB, pA, pC, pA, pC, sum_ac),
         'Đúng. Khi $%s$ nằm giữa $%s$ và $%s$ thì $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pB, pA, pC, pA, pC, pA, pB, pB, pC, ab, bc, sum_ac)),
        ('Độ dài đoạn thẳng $%s%s$ luôn bằng $%d\\text{ cm}$ trong mọi trường hợp' % (pA, pC, sum_ac),
         'Sai. Chưa biết điểm nào nằm giữa nên có hai trường hợp xảy ra: $%s%s = %d\\text{ cm}$ (khi $%s$ nằm giữa) hoặc $%s%s = %d\\text{ cm}$ (khi $%s$ nằm giữa).' % (pA, pC, sum_ac, pB, pA, pC, diff_ac, pC)),
    )
    pair2 = (
        ('\\True Nếu điểm $%s$ nằm trên tia $%s%s$ thì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, và $%s%s = %d\\text{ cm}$' % (pC, pB, pA, pC, pA, pB, pA, pC, diff_ac),
         'Đúng. Vì $%s$ thuộc tia $%s%s$ và $%s%s = %d\\text{ cm} < %d\\text{ cm} = %s%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pC, pB, pA, pB, pC, bc, ab, pB, pA, pC, pB, pA, pA, pC, ab, bc, diff_ac)),
        ('Điểm $%s$ có thể nằm giữa hai điểm $%s$ và $%s$' % (pA, pB, pC),
         'Sai. Nếu $%s$ nằm giữa $%s$ và $%s$ thì phải có $%s%s > %s%s$, vô lí vì $%d < %d$.' % (pA, pB, pC, pB, pC, pB, pA, bc, ab)),
    )
    pair3 = (
        ('\\True Nếu điểm $%s$ nằm trên tia đối của tia $%s%s$ thì $%s%s = %d\\text{ cm}$' % (pC, pB, pA, pA, pC, sum_ac),
         'Đúng. Khi $%s$ nằm trên tia đối của tia $%s%s$ thì $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %d + %d = %d\\text{ (cm)}$.' % (pC, pB, pA, pB, pA, pC, pA, pC, ab, bc, sum_ac)),
        ('Nếu điểm $%s$ nằm giữa $%s$ và $%s$ thì $%s%s > %s%s$' % (pC, pA, pB, pA, pC, pA, pB),
         'Sai. Khi $%s$ nằm giữa $%s$ và $%s$ thì $%s$ thuộc đoạn thẳng $%s%s$, nên $%s%s = %d\\text{ cm} < %d\\text{ cm} = %s%s$.' % (pC, pA, pB, pC, pA, pB, pA, pC, diff_ac, ab, pA, pB)),
    )
    pair4 = (
        ('\\True Giá trị có thể của $%s%s$ là $%d\\text{ cm}$ hoặc $%d\\text{ cm}$' % (pA, pC, sum_ac, diff_ac),
         'Đúng. Do $%s%s > %s%s$ nên chỉ có $%s$ hoặc $%s$ nằm giữa, cho hai giá trị tương ứng là $%d + %d = %d\\text{ cm}$ và $%d - %d = %d\\text{ cm}$.' % (pA, pB, pB, pC, pB, pC, ab, bc, sum_ac, ab, bc, diff_ac)),
        ('Khoảng cách giữa $%s$ và $%s$ có thể bằng $%d\\text{ cm}$' % (pA, pC, bc),
         'Sai. Chỉ khi $%d = %d$ mới bằng $%d\\text{ cm}$, nhưng các giá trị khả dĩ của $%s%s$ là $%d\\text{ cm}$ hoặc $%d\\text{ cm}$.' % (diff_ac, bc, bc, pA, pC, sum_ac, diff_ac) if diff_ac != bc else 'Sai. Khoảng cách $%s%s$ chỉ nhận giá trị $%d\\text{ cm}$ hoặc $%d\\text{ cm}$, không thể bằng $%d\\text{ cm}$.' % (pA, pC, sum_ac, diff_ac, diff_ac + 1)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
