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
def bt_dang7_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    oa = random.choice([2, 3, 4])
    ab = random.choice([3, 4, 5])
    bc = random.choice([2, 3, 5])
    ob = oa + ab
    oc = ob + bc
    ac = ab + bc
    noidungcauhoi = ('Trên tia $Ox$, lấy ba điểm $%s, %s, %s$ sao cho $O%s = %d\\text{ cm}$, $O%s = %d\\text{ cm}$ và $O%s = %d\\text{ cm}$.' % (pA, pB, pC, pA, oa, pB, ob, pC, oc))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $O$ và $%s$' % (pA, pB),
         'Đúng. Trên tia $Ox$, vì $O%s < O%s$ ($%d < %d$) nên điểm $%s$ nằm giữa hai điểm $O$ và $%s$.' % (pA, pB, oa, ob, pA, pB)),
        ('Điểm $%s$ nằm giữa hai điểm $O$ và $%s$' % (pB, pA),
         'Sai. Vì $O%s < O%s$ trên tia $Ox$ nên điểm $%s$ nằm giữa $O$ và $%s$.' % (pA, pB, pA, pB)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, ab),
         'Đúng. Vì $%s$ nằm giữa $O$ và $%s$ nên $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pB, pA, pB, pB, pA, ob, oa, ab)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, oa + ob),
         'Sai. Vì $%s$ nằm giữa $O$ và $%s$ nên $%s%s = O%s - O%s = %d\\text{ (cm)}$, không phải cộng lại.' % (pA, pB, pA, pB, pB, pA, ab)),
    )
    pair3 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, đồng thời $%s%s = %d\\text{ cm}$' % (pB, pA, pC, pB, pC, bc),
         'Đúng. Trên tia $Ox$ có $O%s < O%s < O%s$ ($%d < %d < %d$) nên $%s$ nằm giữa $%s$ và $%s$, và $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pB, pC, oa, ob, oc, pB, pA, pC, pB, pC, pC, pB, oc, ob, bc)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pC, ac + oa),
         'Sai. Vì $%s$ nằm giữa $O$ và $%s$ nên $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pC, pA, pC, pC, pA, oc, oa, ac)),
    )
    pair4 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pA, pC, ac),
         'Đúng. Ta có $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$ (hoặc $%s%s + %s%s = %d + %d = %d\\text{ cm}$).' % (pA, pC, pC, pA, oc, oa, ac, pA, pB, pB, pC, ab, bc, ac)),
        ('Điểm $%s$ nằm trên đoạn thẳng $%s%s$' % (pC, pA, pB),
         'Sai. Vì $O%s < O%s < O%s$ nên thứ tự trên tia $Ox$ là $O, %s, %s, %s$, điểm $%s$ không nằm giữa $%s$ và $%s$.' % (pA, pB, pC, pA, pB, pC, pC, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
