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
def bt_dang8_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    oa = random.choice([2, 3, 4])
    ab = random.choice([3, 4, 5])
    ob = oa + ab
    oc = random.choice([4, 5, 6, 7])
    ac = oa + oc
    bc = ob + oc
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy điểm $O$. Trên tia $Ox$ lấy hai điểm $%s$ và $%s$ sao cho $O%s = %d\\text{ cm}$, $O%s = %d\\text{ cm}$; trên tia $Oy$ lấy điểm $%s$ sao cho $O%s = %d\\text{ cm}$.' % (pA, pB, pA, oa, pB, ob, pC, pC, oc))
    pair1 = (
        ('\\True Điểm $O$ nằm giữa hai điểm $%s$ và $%s$, suy ra $%s%s = %d\\text{ cm}$' % (pA, pC, pA, pC, ac),
         'Đúng. Vì $%s \\in Ox$ ($%s \\ne O$) và $%s \\in Oy$ ($%s \\ne O$) với $Ox, Oy$ đối nhau nên $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pA, pA, pC, pC, pA, pC, pA, pC, pA, pC, oa, oc, ac)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pC, abs(oc - oa)),
         'Sai. Hai điểm $%s$ và $%s$ nằm trên hai tia đối nhau nên phải cộng độ dài: $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pA, pC, pA, pC, pA, pC, oa, oc, ac)),
    )
    pair2 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $O$ và $%s$, suy ra $%s%s = %d\\text{ cm}$' % (pA, pB, pA, pB, ab),
         'Đúng. Trên tia $Ox$ có $O%s < O%s$ ($%d < %d$) nên $%s$ nằm giữa $O$ và $%s$, do đó $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pB, oa, ob, pA, pB, pA, pB, ob, oa, ab)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, oa + ob),
         'Sai. Vì $%s$ và $%s$ cùng nằm trên tia $Ox$ với $O%s < O%s$ nên $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pB, pA, pB, pA, pB, ob, oa, ab)),
    )
    pair3 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pB, pC, bc),
         'Đúng. Vì $O$ nằm giữa $%s$ và $%s$ nên $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pB, pC, pB, pC, pB, pC, ob, oc, bc)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pB, pA, pC),
         'Sai. Theo thứ tự từ phía $y$ sang phía $x$ là $%s, O, %s, %s$, nên điểm nằm giữa $%s$ và $%s$ là $O$, không phải $%s$.' % (pC, pA, pB, pA, pC, pB)),
    )
    pair4 = (
        ('\\True Đoạn thẳng $%s%s$ chứa hai điểm $O$ và $%s$' % (pB, pC, pA),
         'Đúng. Thứ tự các điểm trên đường thẳng $xy$ là $%s, O, %s, %s$, nên cả hai điểm $O$ và $%s$ đều nằm giữa $%s$ và $%s$ (tức thuộc đoạn thẳng $%s%s$).' % (pC, pA, pB, pA, pC, pB, pB, pC)),
        ('Hai đoạn thẳng $%s%s$ và $%s%s$ không có điểm chung nào' % (pA, pB, pA, pC),
         'Sai. Hai đoạn thẳng $%s%s$ và $%s%s$ có chung đầu mút $%s$.' % (pA, pB, pA, pC, pA)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
